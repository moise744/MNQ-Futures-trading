"""MNQ_CAA1 (filtered) all-angles study (v22.532). The frozen SIGNAL is not changed. Pre-registered before any result:
A. Anatomy: MAE/MFE over the 15-bar hold, by hour bucket and by ATR tercile (descriptive).
B. Risk rules on the frozen trades (unit P&L = net pts x size), adoption only if in BOTH DEV 2020-22 and VAL 2023-25:
   daily-P&L Sharpe not lower, max drawdown shallower, total not lower by more than 10%:
   B1 inverse-ATR20 sizing (size = median ATR / ATR, causal, capped 0.5-2)   B2 max 1 trade/day (first)
   B3 max 2 trades/day   B4 stop for the day after a losing trade   B5 halve size while equity is > $300 below its peak (1-contract units)
C. Execution: limit at the signal-bar close, filled only if the next minute trades through by 1 tick; exit 15 bars after fill;
   cost 1.10 (commission/fees 0.85 + exit slippage 0.25) vs market 1.5.
D. Scaling: MNQ volume in the entry minute and the 15 minutes after; slippage model extra = 0.25pt * sqrt(N / (0.02*median minute vol))
   per side beyond the base cost (assumption, disclosed); net per trade and $/yr for N = 1, 5, 10, 20, 50 MNQ.
E. Monte Carlo: 10,000 bootstrap years (resampling whole weeks of trades), 1 contract: P(losing month), P(losing year),
   12-month drawdown distribution; capital needed so that the 99th-percentile drawdown stays below 20% of the account."""
import pickle, numpy as np, pandas as pd
from scipy import stats
C = pd.read_csv('reports/mnq_caa1_filtered_trade_log_2020_2025.csv', parse_dates=['trade_date'])
C['ts'] = pd.to_datetime(C.entry_ts, utc=True).dt.tz_convert('America/New_York'); C = C.sort_values('ts').reset_index(drop=True)
C['blk'] = np.where(C.trade_date.dt.year <= 2022, 'DEV', 'VAL'); C['pts'] = C.net_pnl_pts
D = pickle.load(open('reports/_intraday_cache/rth_days.pkl', 'rb')); ds = sorted(D)
rng = {pd.Timestamp(d): D[d].high.max() - D[d].low.min() for d in ds}; rs = pd.Series(rng).sort_index()
atr = rs.rolling(20).mean().shift(1); C['atr'] = C.trade_date.map(atr)
P = {pd.Timestamp(p['ts']): p for p in pickle.load(open('reports/_intraday_cache/caa1_paths.pkl', 'rb'))}
# ---------- A. anatomy
mae, mfe = [], []
for r in C.itertuples():
    p = P.get(r.ts)
    if p is None: mae.append(np.nan); mfe.append(np.nan); continue
    s = 1 if r.direction == 'LONG' else -1; hi, lo = p['hi'][:15], p['lo'][:15]
    fav = (hi - p['entry']) if s > 0 else (p['entry'] - lo); adv = (lo - p['entry']) if s > 0 else (p['entry'] - hi)
    mfe.append(fav.max()); mae.append(adv.min())
C['mae'], C['mfe'] = mae, mfe
print('== A. anatomy (pts)'); print(f'  MAE median {C.mae.median():.1f}, p90 {C.mae.quantile(.1):.1f} | MFE median {C.mfe.median():.1f}, p90 {C.mfe.quantile(.9):.1f} | net mean {C.pts.mean():+.2f}')
C['hour'] = C.ts.dt.hour; print('  by hour:', {h: f'{g.pts.mean():+.1f} (n{len(g)})' for h, g in C.groupby('hour')})
C['atrq'] = pd.qcut(C.atr, 3, labels=['lowATR', 'midATR', 'highATR']); print('  by ATR tercile:', {q: f'{g.pts.mean():+.1f} (n{len(g)})' for q, g in C.groupby('atrq', observed=True)})
# ---------- B. risk rules
def metrics(pnl):
    d = pnl.groupby(C.trade_date).sum(); cs = d.cumsum(); return d.sum(), d.mean() / d.std() * np.sqrt(252), (cs - cs.cummax()).min()
def apply(rule):
    size = np.ones(len(C))
    if rule == 'B1': med = C.atr.median(); size = np.clip(med / C.atr, .5, 2).fillna(1).to_numpy()
    keep = np.ones(len(C), bool)
    if rule in ('B2', 'B3'):
        k = 1 if rule == 'B2' else 2; keep = (C.groupby('trade_date').cumcount() < k).to_numpy()
    if rule == 'B4':
        lostday = set()
        for i, r in C.iterrows():
            if r.trade_date in lostday: keep[i] = False; continue
            if r.pts < 0: lostday.add(r.trade_date)
    if rule == 'B5':
        eq = 0; peak = 0
        for i, r in C.iterrows():
            size[i] = .5 if eq < peak - 150 else 1.0   # $300 = 150 pts at $2/pt
            eq += r.pts * size[i]; peak = max(peak, eq)
    return pd.Series(np.where(keep, C.pts * size, 0.0))
print('\n== B. risk rules (pts, 1-contract units): total / annualised daily Sharpe / max DD')
base = {b: metrics(apply('B0')[C.blk == b]) for b in ['DEV', 'VAL']}
for rule in ['B0', 'B1', 'B2', 'B3', 'B4', 'B5']:
    res = {b: metrics(apply(rule)[C.blk == b]) for b in ['DEV', 'VAL']}
    adopt = rule != 'B0' and all(res[b][1] >= base[b][1] and res[b][2] > base[b][2] and res[b][0] >= .9 * base[b][0] for b in ['DEV', 'VAL'])
    print(f'  {rule}: ' + ' | '.join(f'{b} {res[b][0]:7.0f} / {res[b][1]:.2f} / {res[b][2]:6.0f}' for b in ['DEV', 'VAL']) + ('   ADOPT' if adopt else ''))
# ---------- C. limit entry
lim = []
for r in C.itertuples():
    p = P.get(r.ts)
    if p is None: continue
    s = 1 if r.direction == 'LONG' else -1; L = p['entry']
    filled = p['lo'][0] <= L - .25 if s > 0 else p['hi'][0] >= L + .25
    lim.append(dict(blk=r.blk, mkt=s * (p['cl'][14] - L) - 1.5, lim=(s * (p['cl'][15] - L) - 1.10) if filled else np.nan))
Lm = pd.DataFrame(lim); print('\n== C. limit entry')
for b, g in Lm.groupby('blk'): print(f'  {b}: market {g.mkt.mean():+.2f} (n{len(g)}) | limit fill {g.lim.notna().mean():.0%}, net {g.lim.mean():+.2f} (p {stats.ttest_1samp(g.lim.dropna(), 0).pvalue:.3f})')
# ---------- D. scaling
vols = []
for r in C.itertuples():
    g = D.get(r.ts.date())
    if g is None: continue
    w = g.loc[r.ts: r.ts + pd.Timedelta(minutes=15)]; vols.append(w.volume.median())
mv = np.nanmedian(vols); print(f'\n== D. scaling: median MNQ volume per minute around entries {mv:,.0f} contracts (10th pct {np.nanpercentile(vols, 10):,.0f})')
for N in [1, 5, 10, 20, 50]:
    extra = 2 * .25 * np.sqrt(N / (.02 * mv)); net = C.pts.mean() - extra
    print(f'  N={N:2d} MNQ: extra slippage {extra:.2f} pt/trade -> net {net:+.2f} pt/trade, ${net * 2 * N * len(C) / 6:,.0f}/yr')
# ---------- E. Monte Carlo
C['wk'] = C.ts.dt.to_period('W'); W = [g.pts.to_numpy() * 2 for _, g in C.groupby('wk')]; nweeks = 52
rngs = np.random.default_rng(0); lm, ly, dd = [], [], []
allw = C.groupby('wk').size().reindex(pd.period_range(C.wk.min(), C.wk.max(), freq='W'), fill_value=0)
wk_pnl = [C[C.wk == w].pts.sum() * 2 for w in allw.index]  # includes zero-trade weeks
for _ in range(10000):
    s = rngs.choice(wk_pnl, nweeks); m = s.reshape(13, 4).sum(axis=1); c = np.cumsum(s)
    lm.append((m < 0).mean()); ly.append(s.sum() < 0); dd.append((c - np.maximum.accumulate(np.r_[0, c])[1:]).min())
dd = np.array(dd); print(f'\n== E. Monte Carlo (1 contract, 1 year): P(losing 4-week month) {np.mean(lm):.0%}, P(losing year) {np.mean(ly):.1%}, '
                         f'drawdown median ${np.median(dd):,.0f}, p95 ${np.percentile(dd, 5):,.0f}, p99 ${np.percentile(dd, 1):,.0f}')
cap = -np.percentile(dd, 1) / .20; print(f'  capital per MNQ contract so the p99 1-year drawdown <= 20%: ${cap:,.0f} -> expected return {C.pts.sum() * 2 / 6 / cap:.0%}/yr')
