"""v23.96 per reports/PREREG_EDGE_STACK_V23_96.md: stack of 5 weak two-era signals, equal units, 1-min entry delay, net."""
import sys
import numpy as np, pandas as pd
sys.path.insert(0, 'scripts')
from two_era_rule_library import load

A, B = load()
C = pd.read_csv('data/cboe_corr/COR3M.csv'); C['DATE'] = pd.to_datetime(C.DATE); C = C.set_index('DATE').CLOSE.astype(float)
Z = (C - C.shift(1).rolling(250, min_periods=200).mean()) / C.shift(1).rolling(250, min_periods=200).std()


def comps(S, era):
    days = sorted(S); rows = []
    rec = [];                                                # per-day info for causal thresholds
    for d in days:
        o, h, l, c = S[d]
        cost = 0.942 if era == 'A' else None
        def net(ep, xp, dr):
            cb = cost if cost is not None else 1.5 / ep * 1e4
            return dr * (xp / ep - 1) * 1e4 - cb, ep
        out = {'day': d}
        s = np.sign(c[29] - o[0])                            # K1
        if s: out['K1'], out['ep1'] = net(o[30], c[389], s)
        hi, lo = h[120:240].max(), l[120:240].min()          # K2
        for i in range(240, 331):
            if c[i] > hi or c[i] < lo:
                out['K2'], out['ep2'] = net(o[i + 1], c[389], 1 if c[i] > hi else -1); break
        m = c[330] / o[0] - 1                                 # K3 (15:00 close = index 330)
        rec.append(dict(day=d, absm=abs(m), m=m, rth=c[389] / o[0] - 1, o=o[0], c=c, oo=o))
        out['_k3'] = (o[331], c[389], np.sign(m))
        out['_k45'] = (o[1], c[389])
        rows.append(out)
    R = pd.DataFrame(rows); I = pd.DataFrame(rec)
    sc = I.absm / I.absm.rolling(20).mean().shift(1)
    ev = sc > sc.shift(1).rolling(250, min_periods=120).quantile(.9)
    prev = I.rth.shift(1)
    top = prev > prev.shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    bot = prev < prev.shift(1).rolling(250, min_periods=120).quantile(1 / 3)
    z = [Z[Z.index < d].iloc[-1] if (Z.index < d).any() else np.nan for d in R.day]   # COR3M of a PRIOR date (first known 16:15)
    zs = pd.Series(z)
    zhi = zs > zs.shift(1).rolling(250, min_periods=120).quantile(2 / 3)
    for k in range(len(R)):
        cst = (lambda ep: 0.942) if era == 'A' else (lambda ep: 1.5 / ep * 1e4)
        ep, xp, dr = R.at[k, '_k3']
        if ev.iloc[k] and dr: R.at[k, 'K3'] = dr * (xp / ep - 1) * 1e4 - cst(ep); R.at[k, 'ep3'] = ep
        ep, xp = R.at[k, '_k45']
        if zhi.iloc[k]: R.at[k, 'K4'] = (xp / ep - 1) * 1e4 - cst(ep); R.at[k, 'ep4'] = ep
        if top.iloc[k] or bot.iloc[k]:
            dr = -1 if top.iloc[k] else 1
            R.at[k, 'K5'] = dr * (xp / ep - 1) * 1e4 - cst(ep); R.at[k, 'ep5'] = ep
    R['era'] = era
    return R.drop(columns=['_k3', '_k45'])


R = pd.concat([comps(A, 'A'), comps(B, 'B')], ignore_index=True)
R = R[R.day >= '2013-01-01'].reset_index(drop=True)          # allow warm-up (250-day windows) in era A
R['sub'] = pd.cut(R.day.dt.year, [2012, 2015, 2019, 2022, 2025], labels=['13-15', '16-19', '20-22', '23-25'])
K = ['K1', 'K2', 'K3', 'K4', 'K5']
D = R[K].fillna(0.0); R['stack'] = D.sum(axis=1)
print(f"days: {len(R)} (era A from 2013 after warm-up; era B {int((R.era == 'B').sum())})\n")
print('Per component: mean net bp per trade, trades/yr, daily Sharpe (0 on idle days), by sub-period')
for k in K + ['stack']:
    x = R[k]
    line = []
    for s, g in R.groupby('sub', observed=True):
        v = g[k]
        d = v.fillna(0.0)
        line.append(f"{s}: {v.dropna().mean():+.2f}bp n{v.notna().sum()} SR{d.mean() / d.std():+.3f}")
    d = x.fillna(0.0)
    print(f"{k:5s} pooled {x.dropna().mean():+.2f}bp SR {d.mean() / d.std():+.3f} | " + ' | '.join(line))
print('\nCorrelation of daily P&L between components:')
print(D.corr().round(2).to_string())
B_ = R[R.era == 'B'].copy()
usd = pd.Series(0.0, index=B_.index)
for i, k in enumerate(K, 1):
    usd += (B_[k].fillna(0) / 1e4 * B_[f'ep{i}'].fillna(0) * 2)
B_['usd'] = usd
mon = B_.groupby(B_.day.dt.to_period('M')).usd.sum(); eq = B_.usd.cumsum()
print(f"\nMNQ 2020-25, 1 micro per component: ${B_.usd.mean():.2f} per trading day, positive days {(B_.usd > 0).mean():.0%} "
      f"(active {(B_.usd != 0).mean():.0%}), positive months {(mon > 0).mean():.0%} of {len(mon)}, worst month ${mon.min():.0f}, "
      f"max drawdown ${(eq - eq.cummax()).min():.0f}, total ${B_.usd.sum():.0f}")
print('by year $:', B_.groupby(B_.day.dt.year).usd.sum().round(0).to_dict())
R.to_csv('reports/edge_stack_daily.csv', index=False)
