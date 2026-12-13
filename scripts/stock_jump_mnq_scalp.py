"""Pre-registered v22.522 heavyweight-stock jump test (run v22.531). For stock S (Dukascopy 1-min BID CFD):
idiosyncratic 1-min return u = r_S - beta * r_MNQ (beta, sd from prior 5 RTH sessions); |u/sd| > 4 in 09:45-15:30 ->
MNQ in sign(u) (index under-reacts to heavyweight-specific news), close t -> close t+5, non-overlapping; cost 1.5, net
vs 0; DEV 2020-22 / VAL 2023-25 / 2026; pass = net > 0 and p < .05 in both DEV and VAL. Usage: python ... NVDAUSUSD"""
import sys, glob, pickle
import numpy as np, pandas as pd
from scipy import stats
SYM = sys.argv[1]
rows = []
for f in sorted(glob.glob(f'data/dukascopy_index/{SYM}/*.pkl')): rows += pickle.load(open(f, 'rb'))
S = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); S.index = pd.to_datetime(S.index, utc=True).tz_convert('America/New_York')
S = S[~S.index.duplicated()]; S = S[S.v > 0].c
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); hist = []; prev = None; T = []
END = pd.Timestamp(sys.argv[2]) if len(sys.argv) > 2 else None   # v23: discovery must not compute on sealed data
for d in sorted(D):
    if END is not None and pd.Timestamp(d) >= END: break
    g = D[d]
    if len(g) < 380: continue
    x = pd.DataFrame({'n': g.close}).join(S.rename('s'), how='inner')
    if len(x) < 330: continue
    ln, ls = np.log(x.n.to_numpy()), np.log(x.s.to_numpy()); idx = x.index; n = x.n.to_numpy()
    cont = np.r_[False, np.array([(idx[i] - idx[i - 1]).seconds == 60 for i in range(1, len(idx))])]
    rN, rS = np.r_[np.nan, np.diff(ln)], np.r_[np.nan, np.diff(ls)]
    ok = prev is None or abs(n[0] / prev - 1) <= .015; prev = n[-1]
    if len(hist) >= 5 and ok:
        HN = np.concatenate([h[0] for h in hist[-5:]]); HS = np.concatenate([h[1] for h in hist[-5:]])
        beta = np.polyfit(HN, HS, 1)[0]; sd = (HS - beta * HN).std(); free = -1
        for i in range(1, len(n) - 5):
            if i <= free or not cont[i]: continue
            t = idx[i].time()
            if t < pd.Timestamp('09:45').time() or t > pd.Timestamp('15:30').time() or (idx[i + 5] - idx[i]).seconds != 300: continue
            u = (rS[i] - beta * rN[i]) / sd
            if abs(u) > 4: T.append(dict(day=pd.Timestamp(d), u=u, net=np.sign(u) * (n[i + 5] - n[i]) - 1.5)); free = i + 5
    m = cont.copy(); hist.append((rN[m], rS[m]))
T = pd.DataFrame(T); T['blk'] = T.day.dt.year.map(lambda y: 'DEV' if y <= 2022 else ('VAL' if y <= 2025 else 'F26'))
print(SYM)
for b, g in T.groupby('blk'): print(f'  {b}: n={len(g):4d} net={g.net.mean():+6.2f} gross={g.net.mean() + 1.5:+6.2f} win={(g.net > 0).mean():.2f} p(net)={stats.ttest_1samp(g.net, 0).pvalue:.3f}')
dv, vl = T[T.blk == 'DEV'].net, T[T.blk == 'VAL'].net
print('  PASS' if (dv.mean() > 0 and vl.mean() > 0 and stats.ttest_1samp(dv, 0).pvalue < .05 and stats.ttest_1samp(vl, 0).pvalue < .05) else '  FAIL')
T.to_csv(f'reports/stock_jump_{SYM}_trades.csv', index=False)
