"""CAA1 complete trade-anatomy dataset (v23.52). DESCRIPTIVE ONLY: CAA1 stays frozen; nothing here is adopted as a filter.
Pre-declared feature families (written before computing; Holm across ALL features for reporting):
 LEVEL: side (high/low), prior-day range / ATR20, today's RTH range before signal / prior range, distance to the opposite prior extreme / prior range,
        earlier same-day touches of the level (within tolerance) before the signal, level touched overnight (ETH within tolerance)
 APPROACH: directional move into the level over the prior 5 and 15 min (pts, signed toward the level), consecutive same-direction bars before signal,
        approach speed = |5-min move| / ATR-minute
 VOLUME: signal-bar vol_ratio, signal vol / mean of prior 5 bars (spike), heavy-bar count in prior 5 bars (persistence), entry-minute raw volume
 CANDLE: signal-bar close location (toward the trade direction), body/range, signal-bar range / median 1-min range of prior 60 bars
 OVERNIGHT: overnight-range ratio (filter variable), overnight volume vs prior 20-day mean, overnight trend (09:29 vs prior RTH close, signed with trade), overnight
        extreme distance to the level / prior range
 TIME/STATE: minutes since 09:30, weekday, prior-day VIX, FOMC day
 CROSS-MARKET: S&P CFD 5-min return before signal (signed with trade), BTC 5-min return before signal (signed), MNQ-vs-S&P relative 5-min move
Outcome = CAA1 limit-entry net (v23.50 spec NOT used here; v22.532 at-price limit spec, to stay comparable with the frozen record) plus MAE/MFE (1-15 min).
Analysis per feature: Spearman with net, tercile means, sign consistency 2020-22 vs 2023-25. Output: reports/caa1_anatomy_dataset.csv + report."""
import glob, pickle, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from engine.corpus import load_continuous_front_month
NY = 'America/New_York'
full = load_continuous_front_month(roll_adjust=True); full = full[full.index < pd.Timestamp('2026-01-01', tz='UTC')]
full.index = full.index.tz_convert(NY)
rth = full.between_time('09:30', '15:59'); rth = rth[rth.index.dayofweek < 5]
days = sorted(set(rth.index.date)); dpos = {d: i for i, d in enumerate(days)}
dh = rth.groupby(rth.index.date).high.max(); dl = rth.groupby(rth.index.date).low.min(); dc = rth.groupby(rth.index.date).close.last()
drng = dh - dl; atr20 = drng.rolling(20).mean().shift(1)
vr = rth.volume / rth.volume.rolling(20 * 390, min_periods=390).mean().shift(1)
vthr = vr.rolling(40 * 390, min_periods=40 * 390).quantile(2 / 3).shift(1)
P = {pd.Timestamp(p['ts']): p for p in pickle.load(open('reports/_intraday_cache/caa1_paths.pkl', 'rb'))}
L = pd.read_csv('reports/mnq_caa1_filtered_trade_log_2020_2025.csv'); L['ts'] = pd.to_datetime(L.entry_ts, utc=True).dt.tz_convert(NY)
V = pd.read_csv('data/external_macro/fred_vixcls.csv', parse_dates=['observation_date']); V['VIXCLS'] = pd.to_numeric(V.VIXCLS, errors='coerce'); V = V.dropna().set_index('observation_date').VIXCLS
F = set(pd.to_datetime(pd.read_csv('data/external_macro/fomc_meeting_dates.csv').fomc_statement_date).dt.date)
def load_cfd(sym):
    rows = []
    for f in sorted(glob.glob(f'data/dukascopy_index/{sym}/*.pkl')):
        if '2020-01-01' <= f[-14:-4] < '2026-01-01': rows += pickle.load(open(f, 'rb'))
    X = pd.DataFrame(rows, columns=['ts', 'o', 'h', 'l', 'c', 'v']).set_index('ts').sort_index(); X.index = pd.to_datetime(X.index, utc=True).tz_convert(NY)
    return X[~X.index.duplicated()].c
SPX = load_cfd('USA500IDXUSD'); BTC = pd.concat(pickle.load(open('data/btc_binance/btcusdt_1m_rth_2020_2025.pkl', 'rb')).values()).sort_index()
BTC = BTC[~BTC.index.duplicated()]
def ret5(s, t):
    a, b = s.asof(t - pd.Timedelta(minutes=5)), s.asof(t)
    return np.nan if (pd.isna(a) or pd.isna(b)) else (b / a - 1) * 1e4
rows = []
for r in L.itertuples():
    t = r.ts; d = t.date(); i = dpos.get(d)
    if i is None or i == 0 or t not in rth.index: continue
    s = 1 if r.direction == 'LONG' else -1; pd_ = days[i - 1]; ph, pl = dh[pd_], dl[pd_]; prng = ph - pl; tol = .10 * prng
    lvl = ph if s > 0 else pl
    today = rth[(rth.index.date == d) & (rth.index <= t)]; before = today.iloc[:-1]; sig = today.iloc[-1]
    c = today.close.to_numpy()
    p = P.get(t); filled = net = mae = mfe = np.nan
    if p is not None:
        L0 = p['entry']; f = p['lo'][0] <= L0 - .25 if s > 0 else p['hi'][0] >= L0 + .25
        filled = float(f)
        if f:
            net = s * (p['cl'][15] - L0) - 1.10
            fav = s * (np.where(s > 0, p['hi'], p['lo'])[1:16] - L0); adv = s * (np.where(s > 0, p['lo'], p['hi'])[1:16] - L0)
            mae, mfe = adv.min(), fav.max()
    ov = full[(full.index > pd.Timestamp(f'{pd_} 16:00', tz=NY)) & (full.index < pd.Timestamp(f'{d} 09:30', tz=NY))]
    touches = ((before.high >= lvl - tol) & (before.low <= lvl + tol)).sum() if len(before) else 0
    ov_touch = float(len(ov) and ((ov.high >= lvl - tol) & (ov.low <= lvl + tol)).any())
    diffs = np.sign(np.diff(c)); cons = 0
    for x in diffs[::-1]:
        if x == s: cons += 1
        else: break
    rng1 = (before.high - before.low).tail(60).median() if len(before) >= 5 else np.nan
    bar_rng = sig.high - sig.low
    clv = ((sig.close - sig.low) / bar_rng if bar_rng > 0 else .5); clv = clv if s > 0 else 1 - clv
    pv = before.volume.tail(5)
    o_rng = (ov.high.max() - ov.low.min()) if len(ov) else np.nan
    spx, btc = ret5(SPX, t), ret5(BTC, t); mnq5 = (c[-1] / c[-6] - 1) * 1e4 if len(c) > 5 else np.nan
    rows.append(dict(ts=t, year=t.year, side='high' if s > 0 else 'low', net=net, filled=filled, mae=mae, mfe=mfe,
        prior_range_atr=prng / atr20.get(d, np.nan), today_range_frac=((today.high.max() - today.low.min()) / prng),
        opp_dist_frac=(abs(sig.close - (pl if s > 0 else ph)) / prng), touches_before=touches, overnight_touch=ov_touch,
        approach5=s * (c[-1] - c[-6]) if len(c) > 5 else np.nan, approach15=s * (c[-1] - c[-16]) if len(c) > 15 else np.nan,
        consec_bars=cons, approach_speed=(abs(c[-1] - c[-6]) / rng1 if len(c) > 5 and rng1 else np.nan),
        sig_vol_ratio=vr.get(t, np.nan), vol_spike=sig.volume / pv.mean() if len(pv) else np.nan,
        heavy_prior5=int((vr.reindex(pv.index) >= vthr.reindex(pv.index)).sum()) if len(pv) else 0, entry_raw_vol=sig.volume,
        sig_clv_dir=clv, body_frac=(abs(sig.close - sig.open) / bar_rng if bar_rng > 0 else 0), bar_range_rel=bar_rng / rng1 if rng1 else np.nan,
        on_range_ratio=o_rng / drng.shift(0).rolling(20).mean().get(pd_, np.nan) if not np.isnan(o_rng) else np.nan,
        on_vol_rel=ov.volume.sum() if len(ov) else np.nan, on_trend=s * (ov.close.iloc[-1] - dc[pd_]) if len(ov) else np.nan,
        on_ext_dist=(abs((ov.high.max() if s > 0 else ov.low.min()) - lvl) / prng) if len(ov) else np.nan,
        min_since_open=(t - pd.Timestamp(f'{d} 09:30', tz=NY)).total_seconds() / 60, weekday=t.weekday(),
        vix=V[V.index < pd.Timestamp(d)].iloc[-1], fomc_day=float(d in F),
        spx5_signed=s * spx if not np.isnan(spx) else np.nan, btc5_signed=s * btc if not np.isnan(btc) else np.nan,
        mnq_minus_spx5=s * (mnq5 - spx) if not (np.isnan(spx) or np.isnan(mnq5)) else np.nan))
X = pd.DataFrame(rows)
X['on_vol_rel'] = X.on_vol_rel / X.on_vol_rel.rolling(60, min_periods=20).median().shift(1)
X.to_csv('reports/caa1_anatomy_dataset.csv', index=False)
Y = X[X.filled == 1].copy(); Y['half'] = np.where(Y.year <= 2022, 'H1', 'H2')
feats = [c for c in X.columns if c not in ('ts', 'year', 'side', 'net', 'filled', 'mae', 'mfe')]
out = []
def Pr(s=''): out.append(s); print(s)
Pr(f'# CAA1 trade anatomy (descriptive; {len(X)} signals, {len(Y)} filled; outcome = net pt, at-price limit, 15 min)\n')
res = []
for f in feats:
    Z = Y.dropna(subset=[f])
    if Z[f].nunique() < 3: continue
    r = stats.spearmanr(Z[f], Z.net); h = {k: stats.spearmanr(g[f], g.net).correlation for k, g in Z.groupby('half')}
    q = pd.qcut(Z[f].rank(method='first'), 3, labels=['T1', 'T2', 'T3']); tm = Z.groupby(q, observed=True).net.mean()
    res.append((f, len(Z), r.correlation, r.pvalue, h['H1'], h['H2'], tm['T1'], tm['T2'], tm['T3']))
R = pd.DataFrame(res, columns=['feature', 'n', 'rho', 'p', 'rho_H1', 'rho_H2', 'low', 'mid', 'high']); R['holm'] = multipletests(R.p, method='holm')[1]
R['same_sign'] = np.sign(R.rho_H1) == np.sign(R.rho_H2)
Pr('| Feature | n | rho | p | Holm | rho 2020-22 | rho 2023-25 | Low tercile | Mid | High | Same sign both halves |'); Pr('|---|---|---|---|---|---|---|---|---|---|---|')
for x in R.sort_values('p').itertuples():
    Pr(f'| {x.feature} | {x.n} | {x.rho:+.3f} | {x.p:.3f} | {x.holm:.2f} | {x.rho_H1:+.3f} | {x.rho_H2:+.3f} | {x.low:+.1f} | {x.mid:+.1f} | {x.high:+.1f} | {"yes" if x.same_sign else "no"} |')
Pr('\nSide: ' + ', '.join(f'{k} {g.net.mean():+.2f} (n{len(g)})' for k, g in Y.groupby('side')))
Pr('Weekday: ' + ', '.join(f'{k} {g.net.mean():+.1f}' for k, g in Y.groupby('weekday')))
M = X[X.filled == 0]; Pr(f'\nMissed (unfilled) signals: n {len(M)} -> they run away; their at-price outcome is reported in v23.50 (+16 pt mean at the signal price).')
open('reports/CAA1_ANATOMY_REPORT.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
