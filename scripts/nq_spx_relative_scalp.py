"""NQ vs S&P 500 minute-scale relative-value scalp (v22.513). The 'NQ vs ES relative behaviour' family, previously BLOCKED
(no intraday S&P data); now possible with Dukascopy's free USA500IDXUSD 1-minute CFD quotes (broker quotes, BID, derived
from the futures/cash market -- a proxy for ES, disclosed as broker-specific).

Pre-registered before any result:
- Minutes 09:30-15:59 ET, MNQ (Databento 2020-2025, MBO-reconstructed Jan-May 2026) aligned with USA500 on the minute.
- beta_d = OLS slope of MNQ 1-min log returns on USA500 1-min log returns over the PRIOR 5 RTH sessions (causal).
- rel_L(t) = rNQ(t-L..t) - beta_d * rSPX(t-L..t); z = rel_L / sd(rel_L over the prior 5 sessions).
- Signal minutes 09:45-15:30: |z| > 2 -> trade MNQ in the REVERSION direction (-sign z: NQ closes the gap to the S&P) from
  the close of minute t to the close of t+H. Continuation is the mirror (not a separate test). No overlapping trades.
- Tests (L,H): (1,5), (5,5), (5,15), (15,15), (15,30). Cost 1.5 pt. DEV 2020-22 / VAL 2023-25 / fresh 2026.
- Survival: same sign, p<.05 in both blocks, net-positive both (bets = trades, non-overlapping). Holm over the 5.
Sessions with a >1.5% MNQ open gap or <360 aligned minutes are skipped."""
import sys, glob, pickle, os
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, '.')
COST = 1.5
rows = []
for f in sorted(glob.glob('data/dukascopy_index/USA500IDXUSD/*.pkl')):
    rows += pickle.load(open(f, 'rb'))
S = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
S.index = pd.to_datetime(S.index, utc=True).tz_convert('America/New_York'); S = S[~S.index.duplicated()]
S = S[S.v > 0].c
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb'))
days = sorted(D); per = []
for d in days:
    g = D[d]
    if len(g) < 380: continue
    x = pd.DataFrame({'nq': g.close}).join(S.rename('sp'), how='inner')
    if len(x) < 360: continue
    per.append((d, x))
TESTS = [(1, 5), (5, 5), (5, 15), (15, 15), (15, 30)]
trades = []; hist = []   # hist: list of (day, df with 1m log returns)
prev_close = None
for d, x in per:
    lnq, lsp = np.log(x.nq.to_numpy()), np.log(x.sp.to_numpy()); idx = x.index
    gap_ok = prev_close is None or abs(x.nq.iloc[0] / prev_close - 1) <= .015
    prev_close = x.nq.iloc[-1]
    if len(hist) >= 5 and gap_ok:
        H5 = hist[-5:]
        rn = np.concatenate([h[0] for h in H5]); rs = np.concatenate([h[1] for h in H5])
        beta = np.polyfit(rs, rn, 1)[0]
        for L, Hh in TESTS:
            ref = np.concatenate([(h[2][L] - beta * h[3][L]) for h in H5]); sd = ref.std()
            if not np.isfinite(sd) or sd == 0: continue
            free = -1; t = pd.Series(idx.time)
            for i in range(L, len(lnq) - Hh):
                if i <= free: continue
                tt = idx[i].time()
                if tt < pd.Timestamp('09:45').time() or tt > pd.Timestamp('15:30').time(): continue
                if (idx[i] - idx[i - L]).seconds != 60 * L or (idx[i + Hh] - idx[i]).seconds != 60 * Hh: continue
                z = ((lnq[i] - lnq[i - L]) - beta * (lsp[i] - lsp[i - L])) / sd
                if abs(z) > 2:
                    dirn = -np.sign(z); pts = dirn * (x.nq.iloc[i + Hh] - x.nq.iloc[i])
                    trades.append(dict(test=f'L{L}_H{Hh}', day=pd.Timestamp(d), z=z, dir=dirn, rev=pts)); free = i + Hh
    rn1 = np.diff(lnq); rs1 = np.diff(lsp)
    rel = {L: lnq[L:] - lnq[:-L] for L in [1, 5, 15]}; rels = {L: lsp[L:] - lsp[:-L] for L in [1, 5, 15]}
    hist.append((rn1, rs1, rel, rels))
T = pd.DataFrame(trades); T['blk'] = T.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
out = []
for name, g in T.groupby('test', sort=False):
    r = {'test': name}
    for b in ['DEV', 'VAL', 'F26']:
        v = g[g.blk == b].rev; r[f'{b}_n'] = len(v); r[f'{b}_rev'] = v.mean(); r[f'{b}_p'] = stats.ttest_1samp(v, 0).pvalue if len(v) > 2 else np.nan
    pool = g[g.blk != 'F26'].rev; side = np.sign(pool.mean()); r['side'] = 'reversion' if side > 0 else 'continuation'
    r['pool_p'] = stats.ttest_1samp(pool, 0).pvalue
    for b in ['DEV', 'VAL', 'F26']:
        v = side * g[g.blk == b].rev - COST; r[f'{b}_net'] = v.mean(); r[f'{b}_win'] = (v > 0).mean()
    r['SURVIVES'] = bool(np.sign(r['DEV_rev']) == np.sign(r['VAL_rev']) and r['DEV_p'] < .05 and r['VAL_p'] < .05 and r['DEV_net'] > 0 and r['VAL_net'] > 0)
    out.append(r)
O = pd.DataFrame(out); run = 0; O['holm'] = np.nan
for k, i in enumerate(O.pool_p.sort_values().index): run = max(run, min(1, (len(O) - k) * O.pool_p[i])); O.loc[i, 'holm'] = run
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30); print(O.round(3).to_string(index=False))
print('aligned sessions', len(per), 'first', per[0][0], 'last', per[-1][0]); T.to_csv('reports/nq_spx_relative_scalp_trades.csv', index=False)
