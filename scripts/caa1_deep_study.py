"""v23.169 per reports/PREREG_CAA1_DEEP_STUDY_V23_169.md: C1 concentration, C2 second-resolution execution, C3 order flow at the touch.
Usage: python scripts/caa1_deep_study.py [C3_2026]   (C3_2026 = the one-shot sealed 2026 check, only after a 2020 discovery PASS)"""
import os, sys
sys.path.insert(0, '.'); sys.path.insert(0, 'scripts')
import numpy as np, pandas as pd
from scipy import stats
from engine.corpus import load_continuous_front_month
from engine.live_signals import find_absorption_tests_causal, mnq_caa1_causal_orange_threshold, mnq_caa1_causal_vol_threshold
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range
NY = 'America/New_York'; PANEL = 'reports/_mbo_cache/sec_panel'
ONE_SHOT = len(sys.argv) > 1 and sys.argv[1] == 'C3_2026'

# ---------- C1 ----------
if not ONE_SHOT:
    L = pd.read_csv('reports/mnq_caa1_filtered_LIMIT_trade_log_2020_2025.csv', parse_dates=['trade_date'])
    x = np.sort(L.net_pnl_pts.values)[::-1]; tot = x.sum(); n = len(x)
    eq = L.net_pnl_pts.cumsum().values; pk = np.maximum.accumulate(eq); under = eq < pk - 1e-9
    best = cur = 0; st = None; bd = 0
    for i, u in enumerate(under):
        if u:
            cur += 1; st = i if st is None else st
            if cur > best: best = cur; bd = (L.trade_date.iloc[i] - L.trade_date.iloc[st]).days
        else: cur = 0; st = None
    w, lo = L.net_pnl_pts[L.net_pnl_pts > 0], L.net_pnl_pts[L.net_pnl_pts <= 0]
    print(f"C1: trades {n}, total {tot:.0f} pt | top 5% = {x[:n // 20].sum() / tot:.0%}, top 10% = {x[:n // 10].sum() / tot:.0%} of total | mean {x.mean():+.2f}, "
          f"without best 5 {x[5:].mean():+.2f}, without best 10 {x[10:].mean():+.2f} | win {len(w) / n:.0%}, avg win {w.mean():+.1f} vs avg loss {lo.mean():+.1f} | "
          f"longest under water {best} trades (~{bd} days)")

# ---------- events (frozen detection; the v22.483 replay pipeline incl. its 2026 roll guard) ----------
full = load_continuous_front_month(roll_adjust=True)
m = pd.read_parquet('reports/_mbo_cache/flow_2026_true_ohlc.parquet'); ts = pd.to_datetime(m['minute'], utc=True)
m26 = pd.DataFrame({'open': m['open'].values, 'high': m['high'].values, 'low': m['low'].values, 'close': m['close'].values,
                    'volume': (m['buy_vol'] + m['sell_vol']).values}, index=ts).sort_index(); m26 = m26[~m26.index.duplicated()]
m26.index.name = full.index.name
for c in full.columns:
    if c not in m26.columns: m26[c] = np.nan
full2 = pd.concat([full, m26[full.columns]]).sort_index(); full2 = full2[~full2.index.duplicated(keep='last')]
rth = to_rth(full2); rth['trade_date'] = rth.index.date
gap = rth.groupby('trade_date')['open'].first() / rth.groupby('trade_date')['close'].last().shift(1) - 1
bad = set(d for d, g in gap.items() if pd.notna(g) and abs(g) > 0.015 and d.year == 2026)
dh, dl = rth.groupby('trade_date')['high'].max(), rth.groupby('trade_date')['low'].min(); ds = sorted(dh.index)
ph = {ds[i]: dh[ds[i - 1]] for i in range(1, len(ds))}; pl = {ds[i]: dl[ds[i - 1]] for i in range(1, len(ds))}
rth['prior_day_high'] = rth.trade_date.map(ph); rth['prior_day_low'] = rth.trade_date.map(pl)
rth['vol_ratio'] = rth.volume / rth.volume.rolling(20 * 390, min_periods=390).mean().shift(1)
ev = find_absorption_tests_causal(rth, mnq_caa1_causal_vol_threshold(rth.vol_ratio))
orange = build_daily_overnight_range(full2, rth); dr = orange.overnight_range / orange.overnight_range.shift(1).rolling(20).mean()
ot = mnq_caa1_causal_orange_threshold(dr)
ev = ev[ev.test_dir != 0].copy(); td = pd.to_datetime(ev.trade_date)
ev['filtered'] = (td.map(dr) <= td.map(ot)).fillna(False).values
ev = ev[~ev.trade_date.isin(bad)]
ev.index = ev.index.tz_convert(NY)
print(f"events: all {len(ev)}, filtered {int(ev.filtered.sum())} | 2020 {int((ev.index.year == 2020).sum())} ({int(ev[ev.index.year == 2020].filtered.sum())} filtered) | "
      f"2026 {int((ev.index.year == 2026).sum())} ({int(ev[ev.index.year == 2026].filtered.sum())} filtered)")


def panel_rows(E):
    rows = []
    for t, r in E.iterrows():
        f = f"{PANEL}/{t.strftime('%Y-%m-%d')}.parquet"
        if not os.path.exists(f): continue
        P = pd.read_parquet(f); lp = P.lp.values; n = P.n.values; bv, sv = P.bv.values, P.sv.values
        k = int((t - pd.Timestamp(f"{t.date()} 09:30", tz=NY)).total_seconds()) + 60           # decision second (end of the signal bar)
        if k < 60 or k + 960 >= len(lp): continue
        d = int(r.test_dir); c0 = lp[k - 1]
        row = dict(ts=t, year=t.year, dir=d, filtered=bool(r.filtered), bar_close=r.close, raw_close=c0,
                   ideal=d * (lp[k - 1 + 900] - c0), F=d * (bv[k - 60:k].sum() - sv[k - 60:k].sum()) / max(bv[k - 60:k].sum() + sv[k - 60:k].sum(), 1))
        for D in (1, 2, 5, 10, 20, 30, 60):
            j = k + D
            while j < len(lp) - 901 and n[j] == 0: j += 1
            row[f'mkt{D}'] = d * (lp[j + 900] - lp[j]) - 1.5
        lim = c0 - 0.25 * d; fill = None
        for j in range(k, k + 60):
            if n[j] > 0 and d * (lim - lp[j]) >= 0.25: fill = j; break
        row['limit'] = d * (lp[fill + 900] - lim) - 1.10 if fill is not None else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


if not ONE_SHOT:
    # ---------- C2 ----------
    E = ev[(ev.filtered) & ((ev.index.year == 2020) | (ev.index.year == 2026))]
    S = panel_rows(E)
    off = (S.bar_close - S.raw_close); dev = (off - off.groupby(S.ts.dt.date).transform('median')).abs()
    print(f"\nC2 boundary: bar close vs panel last trade at the decision second, deviation from the same-day offset: median {dev.median():.2f} pt, 90th pct {dev.quantile(.9):.2f} (alignment OK if ~0)")
    for y, g in S.groupby('year'):
        lim = g.limit
        print(f"C2 {y}: signals {len(g)} | ideal (enter at signal close, no cost) {g.ideal.mean():+.2f} pt | market net by delay: " +
              ', '.join(f"{D}s {g[f'mkt{D}'].mean():+.2f}" for D in (1, 2, 5, 10, 20, 30, 60)) +
              f" | limit 1 tick better: fill {lim.notna().mean():.0%}, net per fill {lim.mean():+.2f}, per signal {lim.fillna(0).mean():+.2f}")
    base = {y: g.mkt1.mean() for y, g in S.groupby('year')}
    keep = [D for D in (1, 2, 5, 10, 20, 30, 60) if all(S[S.year == y][f'mkt{D}'].mean() >= 0.5 * base[y] for y in base) and all(b > 0 for b in base.values())]
    print(f"C2 reading: Δ=1 s net {base} | edge-carrying latency (≥ 50% of the 1 s value in both years): {max(keep) if keep else 'none'} s"
          + (" | FLAG EXECUTION-LIMITED (1 s ≤ 0 in both years)" if all(b <= 0 for b in base.values()) else ""))
    # ---------- C3 discovery (2020, unfiltered events) ----------
    O = panel_rows(ev[ev.index.year == 2020])
    rho, p = stats.spearmanr(O.F, O.ideal)
    O['terc'] = pd.qcut(O.F, 3, labels=['low', 'mid', 'high'])
    O['half'] = np.where(O.ts.dt.month <= 6, 'H1', 'H2')
    tb = O.groupby(['half', 'terc'], observed=True).ideal.mean().unstack()
    diff = (tb['high'] - tb['low'])
    print(f"\nC3 discovery 2020 (unfiltered events n {len(O)}): rho(F, 15-min gross) {rho:+.3f}, two-sided p {p:.4f} | tercile means {O.groupby('terc', observed=True).ideal.mean().round(2).to_dict()}"
          f" | high-minus-low by half {diff.round(2).to_dict()} -> PASS {bool(p < .05 and (np.sign(diff) == np.sign(rho)).all())}")
    print('  tercile cut-offs (frozen for 2026 if PASS):', O.F.quantile([1 / 3, 2 / 3]).round(4).tolist())
    S.to_csv('reports/caa1_seconds_execution_v23_169.csv', index=False); O.to_csv('reports/caa1_orderflow_2020_v23_169.csv', index=False)
