"""ML-001 baselines and ML-002 meta-labeling, per reports/ml/PREREG_ML001_ML002.md (RESEARCH_RULES.md §36)."""
import json, os, sys, time, warnings
warnings.filterwarnings("ignore", message="X does not have valid feature names")
sys.path.insert(0, '.')
import numpy as np, pandas as pd
import lightgbm as lgb
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from engine.ml import data
from engine.ml.cv import purged_kfold
from engine.ml.features import ALL, DayContext, features_at
from engine.ml.labels import label_events
from engine.features.deflated_sharpe import deflated_sharpe_ratio

RISKS = [10, 15, 25, 60, 120]; K = 2.0
OUT = 'reports/ml/out'; os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(2024)
t_start = time.time()


def build_events(S, era):
    """Return DataFrame of events for all primaries with features (cached)."""
    path = f'{OUT}/events_{era}.parquet'
    if os.path.exists(path):
        return pd.read_parquet(path)
    ctx = DayContext(S); rows = []
    for si, d in enumerate(ctx.days):
        o, h, l, c = S[d]
        m = np.sign(c[4] - o[0])
        if m != 0:
            rows.append(dict(prim='P1', day=d, si=si, dec=4, e=5, end=389, side=m, o5=abs(c[4] / o[0] - 1) * 1e4))
        for dec in range(29, 330, 30):
            ref = c[dec - 30] if dec >= 30 else o[0]          # 09:59 window starts at the 09:30 open (a c[-1] wrap was a lookahead bug, ARTIFACT logged)
            r = np.sign(c[dec] - ref)
            if r == 0: continue
            for prim, sd in (('P2', r), ('P3', -r)):
                rows.append(dict(prim=prim, day=d, si=si, dec=dec, e=dec + 1, end=min(dec + 91, 389), side=sd, o5=np.nan))
    E = pd.DataFrame(rows)
    F = np.vstack([features_at(S, ctx, r.day, r.dec, r.side) for r in E.itertuples()])
    E = pd.concat([E, pd.DataFrame(F, columns=ALL)], axis=1)
    # ODM1 subset flag: |open5| above causal 2/3 quantile of prior 250 sessions
    o5 = E[E.prim == 'P1'].set_index('si').o5
    q = o5.reindex(range(len(ctx.days))).shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    E['odm1'] = (E.prim == 'P1') & (E.o5 > E.si.map(q))
    E.to_parquet(path); return E


def uniqueness(E):
    w = np.ones(len(E))
    for _, g in E.groupby('si'):
        if len(g) == 1: continue
        conc = np.zeros(391)
        for e, x in zip(g.e, g.x): conc[e:x + 1] += 1
        for k, (e, x) in zip(g.index, zip(g.e, g.x)): w[k] = np.mean(1 / conc[e:x + 1])
    return w


def take_sequential(E, mask):
    """One position at a time per day: keep a selected event only if it enters after the previous exit."""
    keep = np.zeros(len(E), bool); last = {}
    for k in np.flatnonzero(mask):
        si, e, x = E.si.iat[k], E.e.iat[k], E.x.iat[k]
        if e > last.get(si, -1): keep[k] = True; last[si] = x
    return keep


def stats(E, keep, risk):
    T = E[keep]
    if len(T) == 0: return dict(n=0)
    by_day = T.groupby('si').R.agg(['sum', 'size']); sums, cnt = by_day['sum'].values, by_day['size'].values
    boots = [sums[i].sum() / cnt[i].sum() for i in (rng.integers(len(sums), size=len(sums)) for _ in range(2000))]
    yrs = T.day.dt.year; halves = T.groupby(np.where(yrs <= (2015 if yrs.min() < 2020 else 2022), 1, 2)).R.mean()
    usd = T.R * risk; mon = usd.groupby(T.day.dt.to_period('M')).sum(); cum = usd.cumsum()
    nyears = (E.day.max() - E.day.min()).days / 365.25
    return dict(n=int(len(T)), per_yr=round(len(T) / nyears, 1), R=round(T.R.mean(), 4), win=round((T.R > 0).mean(), 3),
                ci_lo=round(np.percentile(boots, 2.5), 4), ci_hi=round(np.percentile(boots, 97.5), 4),
                h1=round(halves.get(1, np.nan), 4), h2=round(halves.get(2, np.nan), 4),
                usd_trade=round(usd.mean(), 2), usd_yr=round(usd.sum() / nyears, 0),
                mon_win=round((mon > 0).mean(), 3), max_dd=round((cum - cum.cummax()).min(), 0), sr=T.R.mean() / T.R.std())


def models():
    return {'LIN': lambda: make_pipeline(SimpleImputer(strategy='median'), StandardScaler(), Ridge(alpha=10.0)),
            'GBM': lambda: lgb.LGBMRegressor(objective='huber', n_estimators=200, learning_rate=0.03, num_leaves=15,
                                             min_child_samples=100, subsample=0.8, subsample_freq=1, colsample_bytree=0.8,
                                             verbose=-1, n_jobs=8)}


S = data.sessions(); EV = {era: build_events(S[era], era) for era in 'AB'}
stop = {r: data.risk_to_bp(r) for r in RISKS}; cbp = data.cost_bp()
print(f"reference price {data.reference_price():.2f}; stops bp {[round(stop[r], 2) for r in RISKS]}; cost {cbp:.3f} bp; "
      f"events A {len(EV['A'])}, B {len(EV['B'])}; {time.time()-t_start:.0f}s", flush=True)

results, trial_sr, base_rows = [], [], []
for prim in ('P1', 'P2', 'P3'):
    for risk in RISKS:
        L = {}
        for era in 'AB':
            E = EV[era][EV[era].prim == prim].sort_values(['si', 'e']).reset_index(drop=True)
            ev = list(zip(E.day, E.e, E.side))
            g, n, x, why = label_events(S[era], ev, stop[risk], K, cbp, end=389)
            # P2/P3 time barrier at `end`: relabel with each event's own end
            if prim != 'P1':
                g = np.empty(len(E)); n = np.empty(len(E)); x = np.empty(len(E), int)
                for end in np.unique(E.end):
                    m = (E.end == end).values
                    gg, nn, xx, _ = label_events(S[era], [ev[i] for i in np.flatnonzero(m)], stop[risk], K, cbp, end=int(end))
                    g[m], n[m], x[m] = gg, nn, xx
            E['R'], E['G'], E['x'] = n, g, x
            E['w'] = uniqueness(E)
            L[era] = E
            base = stats(E, take_sequential(E, np.ones(len(E), bool)), risk)
            row = dict(prim=prim, risk=risk, era=era, gross=round(E.G.mean(), 4), **{k: v for k, v in base.items() if k != 'sr'})
            if prim == 'P1':
                od = stats(E, E.odm1.values, risk); row['odm1_R'] = od.get('R'); row['odm1_n'] = od.get('n')
            base_rows.append(row)
        for tr_era, te_era in (('A', 'B'), ('B', 'A')):
            Tr, Te = L[tr_era], L[te_era]
            X, y, w = Tr[ALL].values, Tr.R.values, Tr.w.values
            t0 = Tr.si.values * 1000 + Tr.e.values; t1 = Tr.si.values * 1000 + Tr.x.values
            for mname, mk in models().items():
                oof = np.full(len(Tr), np.nan)
                for tri, tei in purged_kfold(t0, t1, n_splits=5, embargo=1000):
                    m = mk(); m.fit(X[tri], y[tri], **({'sample_weight': w[tri]} if mname == 'GBM' else {'ridge__sample_weight': w[tri]}))
                    oof[tei] = m.predict(X[tei])
                cands = []
                for q in (0.5, 0.7, 0.8, 0.9):
                    th = np.quantile(oof, q); sel = oof > th
                    mu = y[sel].mean(); cands.append((mu * np.sqrt(sel.sum()) if mu > 0 else -np.inf, q, th, mu))
                m = mk(); m.fit(X, y, **({'sample_weight': w} if mname == 'GBM' else {'ridge__sample_weight': w}))
                pred = m.predict(Te[ALL].values)
                for _, q, th, mu in cands:                       # every threshold is a trial (DSR input only)
                    s = Te.R.values[pred > th]
                    if len(s) > 2: trial_sr.append(s.mean() / s.std())
                best = max(cands)
                if best[0] == -np.inf:
                    results.append(dict(prim=prim, risk=risk, model=mname, train=tr_era, verdict='NO-TRADE (OOF mean <= 0 at every threshold)')); continue
                _, q, th, mu_oof = best
                sel = pred > th; keep = take_sequential(Te, sel)
                st = stats(Te, keep, risk)
                base_R = stats(Te, take_sequential(Te, np.ones(len(Te), bool)), risk)['R']
                nsel = int(sel.sum())
                plc = [Te.R.values[rng.choice(len(Te), nsel, replace=False)].mean() for _ in range(1000)] if nsel > 0 else [np.nan]
                res = dict(prim=prim, risk=risk, model=mname, train=tr_era, q=q, oof_R=round(mu_oof, 4), test_unseq_R=round(Te.R.values[sel].mean(), 4) if nsel else None,
                           placebo95=round(np.percentile(plc, 95), 4), base_R=base_R, **st)
                res['returns'] = Te.R.values[keep].tolist()
                results.append(res)
        print(f"{prim} ${risk} done ({time.time()-t_start:.0f}s)", flush=True)

B_ = pd.DataFrame(base_rows)
print('\n=== ML-001 baselines (net R per trade, one position at a time) ===')
print(B_[['prim', 'risk', 'era', 'n', 'per_yr', 'gross', 'R', 'win', 'h1', 'h2', 'usd_trade', 'usd_yr', 'mon_win', 'odm1_R', 'odm1_n']].to_string(index=False))
print('\n=== ML-002 meta-labeling (test era) ===')
for r in results:
    if 'verdict' in r:
        print(f"{r['prim']} ${r['risk']:>3} {r['model']} train {r['train']}: {r['verdict']}"); continue
    dsr = deflated_sharpe_ratio(r['returns'], trial_sr) if r['n'] > 10 else None
    dsr_v = getattr(dsr, 'dsr', dsr) if dsr is not None else None
    ok = (r['n'] > 0 and r['ci_lo'] > 0 and r['R'] > r['base_R'] and r['test_unseq_R'] > r['placebo95'] and r['h1'] > 0 and r['h2'] > 0
          and dsr_v is not None and dsr_v > 0.95)
    if r['n'] > 10:                                     # descriptive only: null SR variance 1/T instead of the observed trial spread
        from scipy.stats import norm
        from engine.features.deflated_sharpe import probabilistic_sharpe_ratio
        N = len(trial_sr); g = 0.5772156649
        sr0 = np.sqrt(1 / r['n']) * ((1 - g) * norm.ppf(1 - 1 / N) + g * norm.ppf(1 - 1 / (N * np.e)))
        r['dsr_null'] = round(float(probabilistic_sharpe_ratio(r['returns'], benchmark_sharpe=sr0).psr), 3)
    r['dsr'] = dsr_v; r['pass'] = bool(ok)
    print(f"{r['prim']} ${r['risk']:>3} {r['model']} train {r['train']}: q{r['q']} OOF {r['oof_R']:+.3f} | test n {r['n']} ({r['per_yr']}/yr) R {r['R']:+.3f} "
          f"[{r['ci_lo']:+.3f},{r['ci_hi']:+.3f}] base {r['base_R']:+.3f} placebo95 {r['placebo95']:+.3f} halves {r['h1']:+.3f}/{r['h2']:+.3f} "
          f"${r['usd_trade']:+.2f}/trade ${r['usd_yr']:+.0f}/yr months {r['mon_win']:.0%} DD ${r['max_dd']:+.0f} DSR {dsr_v if dsr_v is None else round(float(dsr_v), 3)} (null-var {r.get('dsr_null')}) -> {'PASS' if ok else 'FAIL'}")
print(f'\ntrials counted for DSR: {len(trial_sr)}; runtime {time.time()-t_start:.0f}s')
B_.to_csv(f'{OUT}/ml001_baselines.csv', index=False)
json.dump([{k: v for k, v in r.items() if k != 'returns'} for r in results], open(f'{OUT}/ml002_results.json', 'w'), default=str, indent=1)
