"""v23.99 per reports/PREREG_OVERNIGHT_EOD_REVERSAL_V23_99.md. Discovery on MNQ 24h 2020-2025 only (S2 2026 not loaded)."""
import pickle
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests

X = pickle.load(open('reports/_intraday_cache/mnq_1m_24h.pkl', 'rb'))['old']      # 2020-2025 only; 'new' (2026, S2) untouched
X = X[~X.index.duplicated()].sort_index()
COST = 2.0


def at(day, hhmm, col):
    ts = pd.Timestamp(f'{day} {hhmm}', tz='America/New_York')
    try:
        return X.at[ts, col]
    except KeyError:
        return np.nan


rth = X.between_time('09:30', '15:59')
days = sorted(set(rth.index.date))
cnt = rth.groupby(rth.index.date).size()
days = [d for d in days if cnt[d] >= 380]
rows = []
for d0, d1 in zip(days[:-1], days[1:]):
    if d0.year != d1.year or (pd.Timestamp(d1) - pd.Timestamp(d0)).days > 4:
        continue
    o930, c1529, c1559 = at(d0, '09:30', 'open'), at(d0, '15:29', 'close'), at(d0, '15:59', 'close')
    e16 = at(d0, '16:00', 'open'); x930 = at(d1, '09:30', 'open')
    if np.isnan([o930, c1529, c1559, e16, x930]).any():
        continue
    nxt = pd.Timestamp(d0) + pd.Timedelta(days=1)
    c1659 = at(d0, '16:59', 'close')
    # timing checkpoints on the night (the Asia session starts 18:00 on d0, or on Sunday for a Friday night)
    a_end = at(d1, '02:59', 'close'); eu_end = at(d1, '08:29', 'close'); pre_end = at(d1, '09:29', 'close')
    rows.append(dict(day=pd.Timestamp(d0), fri=pd.Timestamp(d0).dayofweek == 4, E=(c1559 / c1529 - 1) * 1e4, D=(c1559 / o930 - 1) * 1e4,
                     ep=e16, xp=x930, on=(x930 / e16 - 1) * 1e4, c1659=c1659, a_end=a_end, eu_end=eu_end, pre_end=pre_end))
T = pd.DataFrame(rows)
T['half'] = np.where(T.day.dt.year <= 2022, '20-22', '23-25')
print(f'nights {len(T)} ({T.day.min().date()}..{T.day.max().date()}); Friday nights {int(T.fri.sum())}')
# boundary check by hand on one night
r = T.iloc[100]; print(f"boundary {r.day.date()}: E {r.E:+.2f} bp, D {r.D:+.2f} bp, entry 16:00 open {r.ep}, exit next 09:30 open {r.xp}, overnight {r.on:+.2f} bp")
assert abs(r.on - (r.xp / r.ep - 1) * 1e4) < 1e-9

res = {}
for s in ('E', 'D'):
    rho, p = stats.spearmanr(T[s], T.on); p1 = p / 2 if rho < 0 else 1 - p / 2
    halves = T.groupby('half').apply(lambda g: stats.spearmanr(g[s], g.on)[0]).round(3).to_dict()
    q = T[s].shift(1)
    hi = T[s] > q.rolling(250, min_periods=120).quantile(2 / 3); lo = T[s] < q.rolling(250, min_periods=120).quantile(1 / 3)
    tr = T[hi | lo].copy(); tr['dir'] = np.where(hi[hi | lo], -1, 1)
    tr['pts'] = tr.dir * (tr.xp - tr.ep) - COST; tr['usd'] = tr.pts * 2
    tt = stats.ttest_1samp(tr.pts, 0)
    res[s] = dict(rho=rho, p1=p1, halves=halves, tr=tr, t=tt.statistic)
    print(f"\n{s}: rho {rho:+.4f} one-sided p {p1:.4f} | by half {halves}")
    print(f"   FADE trade: n {len(tr)} net {tr.pts.mean():+.2f} pt (${tr.usd.mean():+.2f}/night, 1 micro), median {tr.pts.median():+.2f}, win {(tr.pts > 0).mean():.0%}, t {tt.statistic:+.2f} "
          f"| by half {tr.groupby('half').pts.mean().round(2).to_dict()} | by year {tr.groupby(tr.day.dt.year).usd.sum().round(0).to_dict()}")
    T['q5'] = pd.qcut(T[s], 5, labels=False)
    print(f"   dose (overnight bp by {s} quintile, low->high): {T.groupby('q5').on.mean().round(2).tolist()}")
h = multipletests([res['E']['p1'], res['D']['p1']], method='holm')[1]
print(f"\nHolm: E {h[0]:.4f}, D {h[1]:.4f}")
for (s, v), hp in zip(res.items(), h):
    tr = v['tr']; ok = (v['rho'] < 0) and all(x < 0 for x in v['halves'].values()) and hp < .05 and all(tr.groupby('half').pts.mean() > 0)
    print(f"{s} PASS: {ok}")
    # timing and nights
    seg = lambda a, b: (tr.dir * (tr[b] - tr[a])).mean()
    tr['e16'] = tr.ep
    print(f"   timing (pts, fade direction): post-close {seg('e16', 'c1659'):+.2f} | to Asia end {seg('c1659', 'a_end'):+.2f} | Europe {seg('a_end', 'eu_end'):+.2f} | "
          f"pre-open {seg('eu_end', 'pre_end'):+.2f} | last minute {seg('pre_end', 'xp'):+.2f}")
    eq = tr.usd.cumsum(); mon = tr.groupby(tr.day.dt.to_period('M')).usd.sum()
    print(f"   Mon-Thu nights {tr[~tr.fri].pts.mean():+.2f} pt (n {int((~tr.fri).sum())}) | Friday nights {tr[tr.fri].pts.mean():+.2f} (n {int(tr.fri.sum())}) | "
          f"worst night ${tr.usd.min():.0f} | max DD ${(eq - eq.cummax()).min():.0f} | positive months {(mon > 0).mean():.0%} of {len(mon)}")
print(f"\noverlap: corr(E, D) {T[['E', 'D']].corr().iloc[0, 1]:+.2f}")
T.to_csv('reports/overnight_eod_reversal_nights.csv', index=False)
