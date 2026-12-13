"""v23.5 -- pre-registered (before running) T-bond 1-minute shock -> MNQ 5-minute scalp. DISCOVERY layer (RESEARCH_RULES.md v23 §8):
exploratory, 2020-2025 only (S2 = 2026 stays sealed; nothing computed on it).
Data: Dukascopy USTBONDTRUSD 1-min BID CFD (broker quotes; sparse: ~48% flat RTH minutes) -> label DATA-LIMITED risk.
Shock definition does NOT embed MNQ's contemporaneous return (v23.1 artifact lesson):
  r_B,t = bond 1-min log return, only when minutes t-1 and t both have v>0; z = r_B,t / sd(r_B over prior 5 sessions).
  |z| > 4 in 09:45-15:30 -> MNQ direction = sign(beta_prior * r_B,t), beta_prior = OLS slope of MNQ 1-min returns on bond
  1-min returns over the PRIOR 5 sessions (history only). Trade MNQ close t -> close t+5; cost 1.5; non-overlapping.
Execution check (reported): entry one minute later (close t+1 -> close t+6).
Discovery screens: first half 2020-22 vs second half 2023-25 same sign, year-by-year sign, net-of-cost mean.
If interesting -> candidate selection (never confirmation here)."""
import glob, pickle
import numpy as np, pandas as pd
from scipy import stats
rows = []
for f in sorted(glob.glob('data/dukascopy_index/USTBONDTRUSD/*.pkl')):
    if f[-14:-4] < '2026-01-01': rows += pickle.load(open(f, 'rb'))
B = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index()
B.index = pd.to_datetime(B.index, utc=True).tz_convert('America/New_York'); B = B[~B.index.duplicated()]
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); hist = []; prev = None; T = []
for d in sorted(D):
    if pd.Timestamp(d) >= pd.Timestamp('2026-01-01'): break
    g = D[d]
    if len(g) < 380: continue
    x = pd.DataFrame({'n': g.close}).join(B[['c', 'v']], how='inner')
    if len(x) < 330: continue
    idx = x.index; n = x.n.to_numpy(); ln = np.log(n); lb = np.log(x.c.to_numpy()); act = x.v.to_numpy() > 0
    cont = np.r_[False, np.array([(idx[i] - idx[i - 1]).seconds == 60 for i in range(1, len(idx))])]
    rN = np.r_[np.nan, np.diff(ln)]; rB = np.r_[np.nan, np.diff(lb)]
    valid = cont & act & np.r_[False, act[:-1]]
    ok = prev is None or abs(n[0] / prev - 1) <= .015; prev = n[-1]
    if len(hist) >= 5 and ok:
        HN = np.concatenate([h[0] for h in hist[-5:]]); HB = np.concatenate([h[1] for h in hist[-5:]])
        if len(HB) > 200 and HB.std() > 0:
            sd = HB.std(); beta = np.polyfit(HB, HN, 1)[0]; free = -1
            for i in range(1, len(n) - 6):
                if i <= free or not valid[i]: continue
                t = idx[i].time()
                if t < pd.Timestamp('09:45').time() or t > pd.Timestamp('15:30').time() or (idx[i + 6] - idx[i]).seconds != 360: continue
                z = rB[i] / sd
                if abs(z) > 4 and beta != 0:
                    s = np.sign(beta * rB[i])
                    T.append(dict(day=pd.Timestamp(d), z=z, beta=beta, net=s * (n[i + 5] - n[i]) - 1.5, net_delay=s * (n[i + 6] - n[i + 1]) - 1.5))
                    free = i + 5
    hist.append((rN[valid], rB[valid]))
T = pd.DataFrame(T); T.to_csv('reports/tbond_shock_mnq_trades.csv', index=False)
T['half'] = np.where(T.day.dt.year <= 2022, '2020-22', '2023-25')
print(f'events {len(T)} | median beta {T.beta.median():+.3f}')
for h, g in T.groupby('half'):
    print(f'  {h}: n={len(g):4d} net={g.net.mean():+6.2f} gross={g.net.mean() + 1.5:+6.2f} win={(g.net > 0).mean():.2f} p(net)={stats.ttest_1samp(g.net, 0).pvalue:.3f} | 1-min delay net={g.net_delay.mean():+6.2f}')
print('  by year (gross):', {y: round(g.net.mean() + 1.5, 2) for y, g in T.groupby(T.day.dt.year)})
