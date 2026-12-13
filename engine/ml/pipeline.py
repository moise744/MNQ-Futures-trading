"""Shared ML-program pipeline pieces (moved verbatim from scripts/ml/ml001_002.py, with the v24.1 lookahead fix)."""
from __future__ import annotations

import os
import warnings

import lightgbm as lgb
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from engine.ml.cv import purged_kfold
from engine.ml.features import ALL, DayContext, features_at
from engine.ml.labels import label_events

warnings.filterwarnings("ignore", message="X does not have valid feature names")
OUT = 'reports/ml/out'


def build_events(S, era):
    path = f'{OUT}/events_{era}.parquet'
    if os.path.exists(path):
        return pd.read_parquet(path)
    os.makedirs(OUT, exist_ok=True)
    ctx = DayContext(S); rows = []
    for si, d in enumerate(ctx.days):
        o, h, l, c = S[d]
        m = np.sign(c[4] - o[0])
        if m != 0:
            rows.append(dict(prim='P1', day=d, si=si, dec=4, e=5, end=389, side=m, o5=abs(c[4] / o[0] - 1) * 1e4))
        for dec in range(29, 330, 30):
            ref = c[dec - 30] if dec >= 30 else o[0]
            r = np.sign(c[dec] - ref)
            if r == 0: continue
            for prim, sd in (('P2', r), ('P3', -r)):
                rows.append(dict(prim=prim, day=d, si=si, dec=dec, e=dec + 1, end=min(dec + 91, 389), side=sd, o5=np.nan))
    E = pd.DataFrame(rows)
    F = np.vstack([features_at(S, ctx, r.day, r.dec, r.side) for r in E.itertuples()])
    E = pd.concat([E, pd.DataFrame(F, columns=ALL)], axis=1)
    o5 = E[E.prim == 'P1'].set_index('si').o5
    q = o5.reindex(range(len(ctx.days))).shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    E['odm1'] = (E.prim == 'P1') & (E.o5 > E.si.map(q))
    E.to_parquet(path); return E


def label(E, S, stop_bp, k, cost_bp):
    ev = list(zip(E.day, E.e, E.side))
    g = np.empty(len(E)); n = np.empty(len(E)); x = np.empty(len(E), int)
    for end in np.unique(E.end):
        m = (E.end == end).values
        gg, nn, xx, _ = label_events(S, [ev[i] for i in np.flatnonzero(m)], stop_bp, k, cost_bp, end=int(end))
        g[m], n[m], x[m] = gg, nn, xx
    E = E.copy(); E['G'], E['R'], E['x'] = g, n, x
    E['w'] = uniqueness(E)
    return E


def uniqueness(E):
    w = np.ones(len(E))
    for _, g in E.groupby('si'):
        if len(g) == 1: continue
        conc = np.zeros(391)
        for e, x in zip(g.e, g.x): conc[e:x + 1] += 1
        for k, (e, x) in zip(g.index, zip(g.e, g.x)): w[k] = np.mean(1 / conc[e:x + 1])
    return w


def take_sequential(E, mask):
    keep = np.zeros(len(E), bool); last = {}
    for k in np.flatnonzero(mask):
        si, e, x = E.si.iat[k], E.e.iat[k], E.x.iat[k]
        if e > last.get(si, -1): keep[k] = True; last[si] = x
    return keep


def models():
    return {'LIN': lambda: make_pipeline(SimpleImputer(strategy='median'), StandardScaler(), Ridge(alpha=10.0)),
            'GBM': lambda: lgb.LGBMRegressor(objective='huber', n_estimators=200, learning_rate=0.03, num_leaves=15,
                                             min_child_samples=100, subsample=0.8, subsample_freq=1, colsample_bytree=0.8,
                                             verbose=-1, n_jobs=8)}


def fit(mname, mk, X, y, w):
    m = mk()
    m.fit(X, y, **({'sample_weight': w} if mname == 'GBM' else {'ridge__sample_weight': w}))
    return m


def oof_and_threshold(mname, mk, Tr, cols, n_splits=5):
    """Purged OOF predictions on the training era and the ML-002 threshold rule. Returns (oof, threshold or None)."""
    X, y, w = Tr[cols].values, Tr.R.values, Tr.w.values
    t0 = Tr.si.values * 1000 + Tr.e.values; t1 = Tr.si.values * 1000 + Tr.x.values
    oof = np.full(len(Tr), np.nan)
    for tri, tei in purged_kfold(t0, t1, n_splits=n_splits, embargo=1000):
        oof[tei] = fit(mname, mk, X[tri], y[tri], w[tri]).predict(X[tei])
    best = None
    for q in (0.5, 0.7, 0.8, 0.9):
        th = np.quantile(oof, q); sel = oof > th; mu = y[sel].mean()
        if mu > 0 and (best is None or mu * np.sqrt(sel.sum()) > best[0]): best = (mu * np.sqrt(sel.sum()), th)
    return oof, (None if best is None else best[1])
