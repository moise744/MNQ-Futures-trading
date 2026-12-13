"""Causal, scale-free features at a decision bar (RESEARCH_RULES.md §36.6). One function for research and live.

Decision at the CLOSE of bar i (0 = 09:30). Only bars 0..i of today and prior sessions are used;
daily CBOE layers come from closes dated strictly before today. Returns are in bp, then divided by
ADR20 (mean prior-20-session high-low range in bp) so both eras share one scale. `side` mirrors
directional features so that +ve always means "in the trade's direction".
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.ml.data import prior_daily

PRICE_ONLY = ['tod', 'r1', 'r5', 'r15', 'r30', 'r60', 'r_open', 'gap', 'rv30', 'rv_ratio', 'loc_day',
              'd_phigh', 'd_plow', 'open5', 'open5_rank', 'p_ret', 'p_range', 'p_loc', 'adr_bp',
              'adr_chg', 'r5d', 'dow']
DAILY = ['vxn_z', 'vxn_chg', 'vix_term', 'cor_z']
ALL = PRICE_ONLY + DAILY


class DayContext:
    """Per-session quantities that depend only on prior sessions (computed once per day)."""

    def __init__(self, S: dict):
        self.days = sorted(S)
        rng, ret, loc, hi, lo, cl, op5 = [], [], [], [], [], [], []
        for d in self.days:
            o, h, l, c = S[d]
            H, L = h.max(), l.min()
            rng.append((H - L) / o[0] * 1e4); ret.append((c[-1] / o[0] - 1) * 1e4)
            loc.append((c[-1] - L) / (H - L) if H > L else 0.5); hi.append(H); lo.append(L); cl.append(c[-1])
            op5.append(abs(c[4] / o[0] - 1) * 1e4)
        r = pd.Series(rng)
        self.adr = r.shift(1).rolling(20, min_periods=20).mean().values
        self.adr60 = r.shift(1).rolling(60, min_periods=60).mean().values
        self.p_ret, self.p_rng, self.p_loc = pd.Series(ret).shift(1).values, r.shift(1).values, pd.Series(loc).shift(1).values
        self.p_hi, self.p_lo, self.p_cl = pd.Series(hi).shift(1).values, pd.Series(lo).shift(1).values, pd.Series(cl).shift(1).values
        cum = pd.Series(ret).shift(1).rolling(5, min_periods=5).sum().values
        self.r5d = cum
        o5 = pd.Series(op5).shift(1)
        self.op5_hist = [o5.iloc[max(0, j - 250):j].dropna().values for j in range(len(self.days))]
        self.idx = {d: j for j, d in enumerate(self.days)}
        D = None
        self.daily = {}
        for d in self.days:
            self.daily[d] = prior_daily(d)
        vx = pd.Series({d: (v['vxn'] if v is not None else np.nan) for d, v in self.daily.items()})
        self.vxn = vx
        self.vxn_z = ((vx - vx.rolling(250, min_periods=120).mean()) / vx.rolling(250, min_periods=120).std()).to_dict()
        self.vxn_chg = np.log(vx).diff().to_dict()
        co = pd.Series({d: (v['cor3m'] if v is not None else np.nan) for d, v in self.daily.items()})
        self.cor_z = ((co - co.rolling(250, min_periods=120).mean()) / co.rolling(250, min_periods=120).std()).to_dict()


def features_at(S: dict, ctx: DayContext, d, i: int, side: float) -> np.ndarray:
    o, h, l, c = S[d]
    j = ctx.idx[d]; adr = ctx.adr[j]
    if not np.isfinite(adr) or i < 4:
        return np.full(len(ALL), np.nan)
    bp = lambda a, b: (a / b - 1) * 1e4
    s = side
    ret = lambda n: s * bp(c[i], c[max(i - n, 0)]) / adr
    r1m = np.diff(c[max(i - 30, 0):i + 1]) / c[max(i - 30, 0):i] * 1e4
    r1d = np.diff(c[:i + 1]) / c[:i] * 1e4
    rv30 = r1m.std() if len(r1m) > 2 else np.nan
    hi, lo = h[:i + 1].max(), l[:i + 1].min()
    loc = (c[i] - lo) / (hi - lo) if hi > lo else 0.5
    loc = loc if s > 0 else 1 - loc
    o5 = bp(c[4], o[0]); hist = ctx.op5_hist[j]
    o5r = (hist < abs(o5)).mean() if len(hist) >= 120 else np.nan
    dl = ctx.daily[d]
    vix_term = (dl['vix'] / dl['vix3m']) if dl is not None and dl['vix3m'] > 0 else np.nan
    pl = ctx.p_loc[j]
    f = [i / 389.0, ret(1), ret(5), ret(15), ret(30), ret(60), s * bp(c[i], o[0]) / adr,
         s * bp(o[0], ctx.p_cl[j]) / adr, rv30 / adr * np.sqrt(390), (rv30 / r1d.std()) if r1d.std() > 0 else np.nan, loc,
         s * bp(c[i], ctx.p_hi[j]) / adr, s * bp(c[i], ctx.p_lo[j]) / adr, s * o5 / adr, o5r,
         s * ctx.p_ret[j] / adr, ctx.p_rng[j] / adr, (pl if s > 0 else 1 - pl), adr, adr / ctx.adr60[j] if np.isfinite(ctx.adr60[j]) else np.nan,
         s * ctx.r5d[j] / adr, d.dayofweek,
         ctx.vxn_z.get(d, np.nan), ctx.vxn_chg.get(d, np.nan), vix_term, ctx.cor_z.get(d, np.nan)]
    return np.asarray(f, float)
