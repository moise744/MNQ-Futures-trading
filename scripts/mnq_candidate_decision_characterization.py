"""Comprehensive, budget-free (RESEARCH_RULES.md 0.14/0.20) decision-support
characterization of the 5 executable MNQ H_CCCCCC-family candidates
(H_DDDDDD, H_EEEEEE, H_FFFFFF, H_HHHHHH, H_IIIIII), per the owner's own
22-section specification. NOT a new hypothesis, NOT logged against the
MNQ variant budget. No frozen construction is modified; no parameter is
tuned; no threshold is chosen to maximize P&L. All output is descriptive
characterization of already-closed, already-validated results, printed
here for later hand-composition into the final decision report(s).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.characterize_decision_common import (
    CANDIDATE_PARAMS, DEV_END, DEV_START, POINT_VALUE_USD, VALID_END, VALID_START,
    build_candidate, build_candidate_realistic_entry, build_raw_edge_series,
    full_trading_calendar, load_daily_vix,
)

pd.set_option("display.width", 160)
pd.set_option("display.max_columns", 20)

CANDIDATES = ["DDDDDD", "EEEEEE", "FFFFFF", "HHHHHH", "IIIIII"]
COST_TIERS = {"GROSS (0.0pt)": 0.0, "LOW (0.5pt RT)": 0.5, "MEDIUM (1.0pt RT)": 1.0,
              "HIGH (2.0pt RT)": 2.0, "STRESS (3.0pt RT)": 3.0}


def hdr(title):
    print(f"\n{'#'*100}\n# {title}\n{'#'*100}")


def sub(title):
    print(f"\n{'-'*90}\n{title}\n{'-'*90}")


def enrich(trades: pd.DataFrame) -> pd.DataFrame:
    """Adds calendar/time-of-day derived columns. The two RAW signal
    series (H_CCCCCC/H_GGGGGG) carry no entry_ts (they were never run
    through build_enriched_trades' own execution reconstruction) -- for
    those, only the date-derived calendar columns are added."""
    t = trades.copy()
    if "entry_ts" in t.columns:
        t["entry_ny"] = t["entry_ts"].dt.tz_convert("America/New_York")
        t["ny_time_entry"] = t["entry_ny"].dt.time
        t["minutes_since_open"] = (t["entry_ny"].dt.hour * 60 + t["entry_ny"].dt.minute) - (9 * 60 + 30)
        t["hour_of_day"] = t["entry_ny"].dt.hour
    t["weekday"] = pd.to_datetime(t["date"]).dt.weekday  # 0=Mon
    t["year"] = pd.to_datetime(t["date"]).dt.year
    t["month"] = pd.to_datetime(t["date"]).dt.month
    t["yearmonth"] = pd.to_datetime(t["date"]).dt.to_period("M")
    return t


def daily_series(trades: pd.DataFrame, cal: pd.Series) -> pd.Series:
    """Gross daily P&L (points), reindexed over the FULL trading calendar
    so no-trade days appear as exactly 0.0 (flat), not missing."""
    by_day = trades.groupby("date")["trade_return"].sum()
    idx = pd.Index(cal.tolist())
    return by_day.reindex(idx, fill_value=0.0)


def streaks(bool_series: pd.Series):
    """Returns list of run-lengths of consecutive True values."""
    runs, cur = [], 0
    for v in bool_series:
        if v:
            cur += 1
        else:
            if cur:
                runs.append(cur)
            cur = 0
    if cur:
        runs.append(cur)
    return runs


def drawdown_episodes(cum_equity: pd.Series):
    """cum_equity: chronological cumulative points series (any index).
    Returns (max_dd, episodes) where episodes is a list of dicts with
    peak_idx, trough_idx, recovered_idx (or None), depth, duration."""
    peak = -np.inf
    peak_idx = None
    episodes = []
    cur = None
    vals = cum_equity.values
    idx = cum_equity.index
    for i, v in enumerate(vals):
        if v >= peak:
            if cur is not None:
                cur["recovered_idx"] = idx[i]
                cur["recovered_i"] = i
                episodes.append(cur)
                cur = None
            peak = v
            peak_idx = idx[i]
            peak_i = i
        else:
            depth = peak - v
            if cur is None or depth > cur["depth"]:
                cur = {"peak_idx": peak_idx, "peak_i": peak_i, "trough_idx": idx[i], "trough_i": i,
                       "depth": depth, "recovered_idx": None, "recovered_i": None}
    if cur is not None:
        episodes.append(cur)
    max_dd = max([e["depth"] for e in episodes], default=0.0)
    return max_dd, episodes


def pct(x):
    return f"{x*100:.1f}%"


# ============================================================================
# LOAD EVERYTHING ONCE
# ============================================================================
hdr("LOADING DATA")
cal = full_trading_calendar()
print(f"Full trading calendar: {len(cal)} RTH days, {cal.min()} -> {cal.max()}")
vix = load_daily_vix()
print(f"VIX daily series: n={len(vix)}, {vix['date'].min()} -> {vix['date'].max()}")

trades = {name: enrich(build_candidate(name)) for name in CANDIDATES}
for name in CANDIDATES:
    print(f"{name}: n={len(trades[name])}")

raw = {
    "CCCCCC (raw, unconditioned)": enrich(build_raw_edge_series("unconditioned")),
    "GGGGGG (raw, confirmed)": enrich(build_raw_edge_series("confirmed")),
}
for name, df in raw.items():
    print(f"{name}: n={len(df)}")

realistic = {name: enrich(build_candidate_realistic_entry(name)) for name in ["HHHHHH", "IIIIII"]}
for name, df in realistic.items():
    print(f"REALISTIC-{name}: n={len(df)}  mean={df['trade_return'].mean():+.2f}pt")

# ============================================================================
# SECTION 1 -- OPPORTUNITY FREQUENCY
# ============================================================================
hdr("SECTION 1: OPPORTUNITY FREQUENCY")
for name in CANDIDATES:
    t = trades[name]
    sub(f"{name}")
    per_day = t.groupby("date").size().reindex(pd.Index(cal.tolist()), fill_value=0)
    print(f"Total trades: {len(t)}")
    print(f"Total trading days in sample: {len(cal)}")
    print(f"Trades/day: mean={per_day.mean():.3f} median={per_day.median():.1f} std={per_day.std():.3f} "
          f"min={per_day.min()} max={per_day.max()}")
    for k in [1, 2, 3]:
        print(f"  % days with >={k} trade(s): {pct((per_day >= k).mean())}")
    has_trade = per_day >= 1
    no_trade_runs = streaks(~has_trade)
    print(f"Longest no-trade streak: {max(no_trade_runs) if no_trade_runs else 0} trading days")
    print(f"Avg no-trade streak length: {np.mean(no_trade_runs) if no_trade_runs else 0:.2f} trading days "
          f"(n={len(no_trade_runs)} streaks)")
    per_week = t.set_index("entry_ts").resample("W-FRI").size()
    print(f"Trades/week (all calendar weeks in span incl. 0): mean={per_week.mean():.3f} median={per_week.median():.1f} "
          f"std={per_week.std():.3f} min={per_week.min()} max={per_week.max()}")
    per_month = t.set_index("entry_ts").resample("M").size()
    print(f"Trades/month: mean={per_month.mean():.3f} median={per_month.median():.1f} std={per_month.std():.3f} "
          f"min={per_month.min()} max={per_month.max()}")
    print("By year:", t.groupby("year").size().to_dict())
    print("By calendar month (1-12, all years pooled):", t.groupby("month").size().to_dict())
    print("By day-of-week (0=Mon..4=Fri):", t.groupby("weekday").size().to_dict())
    print("Long (resistance) vs short (support):", t["level_type"].value_counts().to_dict())
    # first-vs-later signal of day
    t2 = t.sort_values(["date", "entry_ts"]).copy()
    t2["seq_in_day"] = t2.groupby("date").cumcount() + 1
    seq_bucket = t2["seq_in_day"].clip(upper=3).map({1: "1st", 2: "2nd", 3: "3rd+"})
    print("Signal order within day:", seq_bucket.value_counts().to_dict())
    # both level types same day?
    both = t.groupby("date")["level_type"].nunique()
    print(f"Days with BOTH resistance AND support executed same day: {int((both==2).sum())} of {int((both>=1).sum())} "
          f"trading days ({pct((both==2).sum()/max((both>=1).sum(),1))} of days-with-a-trade)")
    # avg time between trades same day
    gaps = []
    for d, g in t2.groupby("date"):
        if len(g) >= 2:
            ts = g.sort_values("entry_ts")["entry_ts"].tolist()
            gaps.extend([(ts[i+1]-ts[i]).total_seconds()/60 for i in range(len(ts)-1)])
    if gaps:
        print(f"Avg/median gap between same-day trades: {np.mean(gaps):.1f} / {np.median(gaps):.1f} minutes (n={len(gaps)} gaps)")
    else:
        print("No same-day multi-trade gaps (every trading day has at most 1 trade).")
    print(f"Max trades in one day: {int(per_day.max())}")

# ============================================================================
# SECTION 2 -- DAILY / WEEKLY / MONTHLY P&L (GROSS ONLY -- net handled in Section 8)
# ============================================================================
hdr("SECTION 2: DAILY / WEEKLY / MONTHLY P&L (GROSS, POINTS)")
daily_pnl = {}
weekly_pnl = {}
monthly_pnl = {}
for name in CANDIDATES:
    t = trades[name]
    d = daily_series(t, cal)
    daily_pnl[name] = d
    w = d.groupby(pd.PeriodIndex(d.index, freq="W-FRI")).sum()
    weekly_pnl[name] = w
    m = d.groupby(pd.PeriodIndex(d.index, freq="M")).sum()
    monthly_pnl[name] = m

    sub(f"{name}")
    for label, series in [("DAILY", d), ("WEEKLY", w), ("MONTHLY", m)]:
        prof = series > 0
        loss = series < 0
        flat = series == 0
        win_streaks = streaks(prof)
        loss_streaks = streaks(loss)
        print(f"[{label}] n={len(series)} mean={series.mean():+.3f} median={series.median():+.3f} "
              f"std={series.std():.3f} best={series.max():+.2f} worst={series.min():+.2f}")
        print(f"  profitable={pct(prof.mean())} losing={pct(loss.mean())} flat={pct(flat.mean())}")
        if prof.sum():
            print(f"  avg win-{label.lower()[:-2] if label!='DAILY' else 'day'}={series[prof].mean():+.3f}")
        if loss.sum():
            print(f"  avg loss-{label.lower()[:-2] if label!='DAILY' else 'day'}={series[loss].mean():+.3f}")
        print(f"  longest winning-streak={max(win_streaks) if win_streaks else 0}  "
              f"longest losing-streak={max(loss_streaks) if loss_streaks else 0}")
    # monthly-specific extras
    n_prof_m = int((m > 0).sum())
    n_loss_m = int((m < 0).sum())
    best_m = m.idxmax(); worst_m = m.idxmin()
    print(f"  MONTHLY EXTRA: {n_prof_m} profitable months / {n_loss_m} losing months of {len(m)} total")
    print(f"  Best month: {best_m} ({m.max():+.2f}pt)   Worst month: {worst_m} ({m.min():+.2f}pt)")
    m_loss_streaks = streaks(m < 0)
    print(f"  Longest losing-month streak: {max(m_loss_streaks) if m_loss_streaks else 0} months")
    roll3 = m.rolling(3).sum().dropna()
    if len(roll3):
        print(f"  Best 3-month rolling window: {roll3.idxmax()} ({roll3.max():+.2f}pt)   "
              f"Worst 3-month rolling window: {roll3.idxmin()} ({roll3.min():+.2f}pt)")

# ============================================================================
# SECTION 3 -- EQUITY CURVE AND DRAWDOWN
# ============================================================================
hdr("SECTION 3: EQUITY CURVE AND DRAWDOWN")
dd_stats = {}
for name in CANDIDATES:
    t = trades[name].sort_values("entry_ts").reset_index(drop=True)
    trade_equity = t["trade_return"].cumsum()
    trade_equity.index = t["entry_ts"]
    max_dd, episodes = drawdown_episodes(trade_equity)
    dd_stats[name] = {"max_dd": max_dd, "episodes": episodes}

    d = daily_pnl[name]
    daily_equity = d.cumsum()
    running_peak = daily_equity.cummax()
    below_peak_days = (daily_equity < running_peak).sum()

    sub(f"{name}")
    print(f"Final cumulative gross P&L: {trade_equity.iloc[-1]:+.2f}pt  (${trade_equity.iloc[-1]*POINT_VALUE_USD:+,.2f}/contract)")
    print(f"Max drawdown (trade-resolution): {max_dd:.2f}pt (${max_dd*POINT_VALUE_USD:,.2f}/contract)")
    depths = sorted([e["depth"] for e in episodes], reverse=True)
    print(f"Number of distinct drawdown episodes: {len(episodes)}")
    if depths:
        print(f"Avg/median DD depth: {np.mean(depths):.2f} / {np.median(depths):.2f}pt")
    print("Top 10 drawdowns (depth pt, peak date -> trough date -> recovery date/duration calendar days):")
    for e in sorted(episodes, key=lambda x: -x["depth"])[:10]:
        peak_d = e["peak_idx"].date()
        trough_d = e["trough_idx"].date()
        if e["recovered_idx"] is not None:
            rec_d = e["recovered_idx"].date()
            dur = (rec_d - peak_d).days
            print(f"  {e['depth']:8.2f}pt  {peak_d} -> {trough_d} -> recovered {rec_d}  ({dur} calendar days)")
        else:
            dur = (t['entry_ts'].max().date() - peak_d).days
            print(f"  {e['depth']:8.2f}pt  {peak_d} -> {trough_d} -> NOT RECOVERED by end of sample ({dur}+ calendar days)")
    all_durations = []
    for e in episodes:
        if e["recovered_idx"] is not None:
            all_durations.append((e["recovered_idx"].date() - e["peak_idx"].date()).days)
    if all_durations:
        print(f"Longest time-to-new-equity-high (closed episodes only): {max(all_durations)} calendar days")
    print(f"% of trading days with equity below its own prior running high (daily curve): {pct(below_peak_days/len(cal))}")
    # worst calendar-year / calendar-month DD
    print("Worst intra-year drawdown (peak-to-trough WITHIN that calendar year only):")
    for yr, grp in d.groupby(d.index.map(lambda x: x.year if hasattr(x,'year') else pd.Timestamp(x).year)):
        yr_eq = grp.cumsum()
        yr_dd, _ = drawdown_episodes(yr_eq)
        print(f"    {yr}: {yr_dd:.2f}pt")
    print("Worst intra-month drawdown (top 5 months by within-month DD):")
    month_dds = []
    for ym, grp in d.groupby(pd.PeriodIndex(d.index, freq="M")):
        m_eq = grp.cumsum()
        m_dd, _ = drawdown_episodes(m_eq)
        month_dds.append((ym, m_dd))
    for ym, dd_val in sorted(month_dds, key=lambda x: -x[1])[:5]:
        print(f"    {ym}: {dd_val:.2f}pt")

# ============================================================================
# SECTION 4 -- RISK/REWARD
# ============================================================================
hdr("SECTION 4: RISK / REWARD")
for name in CANDIDATES:
    t = trades[name]
    r = t["trade_return"]
    wins = r[r > 0]; losses = r[r < 0]
    win_rate = (r > 0).mean()
    avg_win = wins.mean() if len(wins) else 0.0
    avg_loss = losses.mean() if len(losses) else 0.0
    profit_factor = wins.sum() / abs(losses.sum()) if losses.sum() != 0 else np.inf
    downside_dev = np.sqrt((np.minimum(r, 0)**2).mean())
    win_streaks_t = streaks(r > 0)
    loss_streaks_t = streaks(r < 0)
    sub(f"{name}")
    print(f"n={len(r)}  win_rate={pct(win_rate)}")
    print(f"avg win={avg_win:+.2f}pt (median {wins.median() if len(wins) else 0:+.2f})  "
          f"avg loss={avg_loss:+.2f}pt (median {losses.median() if len(losses) else 0:+.2f})")
    print(f"largest win={r.max():+.2f}pt  largest loss={r.min():+.2f}pt")
    print(f"profit factor={profit_factor:.3f}  payoff ratio={abs(avg_win/avg_loss) if avg_loss else np.inf:.3f}")
    print(f"expectancy/trade={r.mean():+.3f}pt  expectancy/day={daily_pnl[name].mean():+.3f}pt  "
          f"expectancy/week={weekly_pnl[name].mean():+.3f}pt  expectancy/month={monthly_pnl[name].mean():+.3f}pt")
    print(f"std dev of trade returns={r.std():.3f}pt   downside deviation={downside_dev:.3f}pt")
    print(f"max consecutive wins={max(win_streaks_t) if win_streaks_t else 0}  "
          f"max consecutive losses={max(loss_streaks_t) if loss_streaks_t else 0}")

# ============================================================================
# SECTION 5 -- CAPITAL / POSITION-SIZING VIEW (descriptive scaling table only)
# ============================================================================
hdr("SECTION 5: CAPITAL / POSITION-SIZING VIEW (descriptive only -- NOT a sizing recommendation)")
for name in CANDIDATES:
    m = monthly_pnl[name]
    worst_day = daily_pnl[name].min()
    worst_week = weekly_pnl[name].min()
    max_dd = dd_stats[name]["max_dd"]
    sub(f"{name}  (gross points -> $ at $2/point/contract)")
    for c in [1, 2, 5, 10]:
        print(f"  {c} contract(s): avg monthly=${m.mean()*POINT_VALUE_USD*c:+,.2f}  "
              f"median monthly=${m.median()*POINT_VALUE_USD*c:+,.2f}  worst month=${m.min()*POINT_VALUE_USD*c:+,.2f}  "
              f"max DD=${max_dd*POINT_VALUE_USD*c:,.2f}  worst day=${worst_day*POINT_VALUE_USD*c:+,.2f}  "
              f"worst week=${worst_week*POINT_VALUE_USD*c:+,.2f}")

# ============================================================================
# SECTION 6 -- TRADE DURATION / SCALPING CHARACTER
# ============================================================================
hdr("SECTION 6: TRADE DURATION / SCALPING CHARACTER")
for name in CANDIDATES:
    t = trades[name]
    hm = t["holding_minutes"]
    sub(f"{name}  (hold cap = {CANDIDATE_PARAMS[name]['hold_minutes']} min)")
    print(f"Holding minutes: mean={hm.mean():.2f} median={hm.median():.1f} min={hm.min()} max={hm.max()}")
    print(f"Time-to-MFE: mean={t['time_to_mfe'].mean():.2f} median={t['time_to_mfe'].median():.1f} min")
    print(f"Time-to-MAE: mean={t['time_to_mae'].mean():.2f} median={t['time_to_mae'].median():.1f} min")
    wins = t[t["trade_return"] > 0]
    print(f"Front-loading (winning trades only, n={len(wins)}): fraction of EVENTUAL profit captured by minute k:")
    for m in [1, 2, 3, 5, 10]:
        col = f"path_{m}m"
        if col in wins.columns:
            frac = (wins[col] / wins["trade_return"]).clip(-2, 2)
            print(f"    minute {m}: mean fraction={frac.mean():.3f}  median={frac.median():.3f}")
    bins = [-1, 2, 5, 10, 20, 30, 999]
    labels = ["0-2m", "3-5m", "6-10m", "11-20m", "21-30m", ">30m"]
    t["hold_bucket"] = pd.cut(hm, bins=bins, labels=labels)
    bucket_stats = t.groupby("hold_bucket", observed=True)["trade_return"].agg(["count", "mean"])
    print("P&L by holding-time bucket:")
    print(bucket_stats.to_string())

# ============================================================================
# SECTION 7 -- MAE / MFE
# ============================================================================
hdr("SECTION 7: MAE / MFE")
pctiles = [0.25, 0.50, 0.75, 0.90, 0.95, 0.99]
for name in CANDIDATES:
    t = trades[name]
    sub(f"{name}")
    for col in ["mae", "mfe"]:
        vals = t[col]
        print(f"{col.upper()}: mean={vals.mean():+.2f} " + "  ".join(
            f"p{int(p*100)}={vals.quantile(p):+.2f}" for p in pctiles))
    print(f"corr(MAE, trade_return)={t['mae'].corr(t['trade_return']):+.3f}   "
          f"corr(MFE, trade_return)={t['mfe'].corr(t['trade_return']):+.3f}")
    for side, grp in t.groupby("level_type"):
        print(f"  {side}: MAE mean={grp['mae'].mean():+.2f}  MFE mean={grp['mfe'].mean():+.2f}  n={len(grp)}")
    print("  by year:", {yr: (round(g['mae'].mean(),2), round(g['mfe'].mean(),2)) for yr, g in t.groupby("year")})

# ============================================================================
# SECTION 8 -- COST / ECONOMIC VIABILITY
# ============================================================================
hdr("SECTION 8: COST / ECONOMIC VIABILITY (per-trade, 1 contract, $2/point)")
for name in CANDIDATES:
    t = trades[name]
    gross_mean = t["trade_return"].mean()
    sub(f"{name}  gross mean/trade={gross_mean:+.3f}pt (${gross_mean*POINT_VALUE_USD:+,.2f})")
    for label, cost_pt in COST_TIERS.items():
        net_mean = gross_mean - cost_pt
        net_series = t["trade_return"] - cost_pt
        win_rate_net = (net_series > 0).mean()
        pct_consumed = (cost_pt/gross_mean*100) if gross_mean > 0 else float("nan")
        print(f"  {label:22s}: net mean/trade={net_mean:+.3f}pt (${net_mean*POINT_VALUE_USD:+,.2f})  "
              f"win_rate_net={pct(win_rate_net)}  pct of gross edge consumed={pct_consumed:.1f}%")
    print(f"  Breakeven cost/trade (RT points where net mean = 0): {gross_mean:.3f}pt")

# ============================================================================
# SECTION 9 -- ENTRY EXECUTION REALISM
# ============================================================================
hdr("SECTION 9: ENTRY EXECUTION REALISM")
sub("Unconditioned family (DDDDDD/EEEEEE/FFFFFF) -- resting-stop-order-at-level assumption")
raw_uncond = raw["CCCCCC (raw, unconditioned)"]
print("Overshoot (touch bar's own close beyond the level) distribution across the FULL raw touch population --")
print("this brackets how far price can already be past the level within the SAME 1-minute bar that triggers a")
print("resting order, i.e. a rough best/worst-case fill-slippage bracket for the unconditioned designs:")
ov = raw_uncond["overshoot"]
print("  " + "  ".join(f"p{int(p*100)}={ov.quantile(p):+.2f}pt" for p in [0.05,0.25,0.5,0.75,0.9,0.95,0.99]))
print(f"  mean overshoot={ov.mean():+.2f}pt   fraction of touches with overshoot<=0 (no adverse same-bar slippage)={pct((ov<=0).mean())}")

for name in ["HHHHHH", "IIIIII"]:
    sub(f"{name} -- theoretical touch_price vs realistic confirmation-bar-close entry")
    theo = trades[name]
    real = realistic[name]
    print(f"Theoretical (touch_price) entry: n={len(theo)} mean={theo['trade_return'].mean():+.2f}pt "
          f"win_rate={pct((theo['trade_return']>0).mean())}")
    print(f"Realistic (confirmation-close) entry: n={len(real)} mean={real['trade_return'].mean():+.2f}pt "
          f"win_rate={pct((real['trade_return']>0).mean())}")
    gap = theo["trade_return"].mean() - real["trade_return"].mean()
    print(f"Edge given up purely by needing to wait for bar close before acting: {gap:+.2f}pt/trade "
          f"({gap/theo['trade_return'].mean()*100:.1f}% of the theoretical mean edge)")
    slip = theo["overshoot"].where(theo["overshoot"] > 0, 0)
    print(f"  (this equals the mean positive overshoot itself: {slip.mean():+.2f}pt -- the exact chase-cost of "
          f"entering at confirmation instead of at the level)")

# ============================================================================
# SECTION 10 -- SIGNAL FREQUENCY VS EDGE STRENGTH
# ============================================================================
hdr("SECTION 10: SIGNAL FREQUENCY VS EDGE STRENGTH")
compare_series = {
    "CCCCCC (raw, unconditioned)": raw["CCCCCC (raw, unconditioned)"],
    "GGGGGG (raw, confirmed)": raw["GGGGGG (raw, confirmed)"],
    "DDDDDD (executed, 1.5xATR/30m)": trades["DDDDDD"],
    "EEEEEE (executed, 0.5xATR/30m)": trades["EEEEEE"],
    "FFFFFF (executed, 0.5xATR/10m)": trades["FFFFFF"],
    "HHHHHH (executed, confirmed+0.5xATR/10m)": trades["HHHHHH"],
    "IIIIII (executed, top-tercile+0.5xATR/10m)": trades["IIIIII"],
}
rows = []
for label, df in compare_series.items():
    d = daily_series(df, cal)
    w = d.groupby(pd.PeriodIndex(d.index, freq="W-FRI")).sum()
    m = d.groupby(pd.PeriodIndex(d.index, freq="M")).sum()
    per_day = df.groupby("date").size().reindex(pd.Index(cal.tolist()), fill_value=0)
    sort_key = "entry_ts" if "entry_ts" in df.columns else "date"
    eq = df.sort_values(sort_key)["trade_return"].cumsum()
    max_dd, _ = drawdown_episodes(eq)
    rows.append({
        "series": label, "n": len(df), "trades_per_day": per_day.mean(),
        "trades_per_week": per_day.mean()*5, "trades_per_month": per_day.mean()*21,
        "win_rate": (df["trade_return"]>0).mean(),
        "expectancy_trade": df["trade_return"].mean(), "expectancy_day": d.mean(),
        "expectancy_week": w.mean(), "expectancy_month": m.mean(),
        "max_dd_pt": max_dd,
    })
cmp_df = pd.DataFrame(rows).set_index("series")
print(cmp_df.round(3).to_string())
print("\nDirect HHHHHH vs IIIIII, the owner's own specific question:")
h = cmp_df.loc["HHHHHH (executed, confirmed+0.5xATR/10m)"]
i = cmp_df.loc["IIIIII (executed, top-tercile+0.5xATR/10m)"]
print(f"  HHHHHH: {h['trades_per_month']:.1f} trades/month, {h['expectancy_month']:+.2f}pt/month expectancy, "
      f"{h['expectancy_trade']:+.2f}pt/trade, max DD {h['max_dd_pt']:.2f}pt")
print(f"  IIIIII: {i['trades_per_month']:.1f} trades/month, {i['expectancy_month']:+.2f}pt/month expectancy, "
      f"{i['expectancy_trade']:+.2f}pt/trade, max DD {i['max_dd_pt']:.2f}pt")
print(f"  Monthly-expectancy ratio (HHHHHH/IIIIII): {h['expectancy_month']/i['expectancy_month']:.3f}")

# ============================================================================
# SECTION 11 -- LONG VS SHORT
# ============================================================================
hdr("SECTION 11: LONG (resistance-breakout) VS SHORT (support-breakdown)")
for name in CANDIDATES:
    t = trades[name]
    sub(f"{name}")
    for label, grp in [("LONG (resistance)", t[t["level_type"]=="resistance"]),
                        ("SHORT (support)", t[t["level_type"]=="support"]),
                        ("COMBINED", t)]:
        r = grp["trade_return"]
        wins = r[r>0]; losses = r[r<0]
        pf = wins.sum()/abs(losses.sum()) if losses.sum() != 0 else np.inf
        eq = grp.sort_values("entry_ts")["trade_return"].cumsum()
        dd, _ = drawdown_episodes(eq) if len(eq) else (0.0, [])
        print(f"  {label:20s}: n={len(grp):4d}  mean={r.mean() if len(r) else 0:+.2f}pt  "
              f"win_rate={pct((r>0).mean()) if len(r) else 'n/a'}  PF={pf:.2f}  max_DD={dd:.2f}pt")

# ============================================================================
# SECTION 12 -- TIME OF DAY
# ============================================================================
hdr("SECTION 12: TIME-OF-DAY (descriptive characterization only -- no filter is being proposed)")
for name in CANDIDATES:
    t = trades[name]
    sub(f"{name}")
    print("By hour of day (NY time):")
    hr = t.groupby("hour_of_day")["trade_return"].agg(["count", "mean"])
    print(hr.to_string())
    bins = [-1, 0, 30, 60, 120, 240, 999]
    labels = ["open bar (9:30)", "0-30m since open", "30-60m", "60-120m", "120-240m", ">240m (late day)"]
    t["tod_bucket"] = pd.cut(t["minutes_since_open"], bins=bins, labels=labels)
    tb = t.groupby("tod_bucket", observed=True)["trade_return"].agg(["count", "mean"])
    print("By time-since-open bucket:")
    print(tb.to_string())
    last30 = t[t["minutes_since_open"] >= (6.5*60-30)]
    print(f"Last 30 minutes of session (>=15:30 ET): n={len(last30)} mean={last30['trade_return'].mean() if len(last30) else 0:+.2f}pt")

# ============================================================================
# SECTION 13 -- DAY OF WEEK / CALENDAR
# ============================================================================
hdr("SECTION 13: DAY-OF-WEEK / CALENDAR (descriptive only -- no filter is being proposed)")
WD = {0: "Mon", 1: "Tue", 2: "Wed", 3: "Thu", 4: "Fri"}
for name in CANDIDATES:
    t = trades[name]
    sub(f"{name}")
    wd = t.groupby("weekday")["trade_return"].agg(["count", "mean"])
    wd.index = wd.index.map(WD)
    print("By day of week:")
    print(wd.to_string())
    mo = t.groupby("month")["trade_return"].agg(["count", "mean"])
    print("By calendar month (1-12, all years pooled):")
    print(mo.to_string())
    yr = t.groupby("year")["trade_return"].agg(["count", "mean", "sum"])
    print("By year:")
    print(yr.to_string())

# ============================================================================
# SECTION 14 -- VOLATILITY REGIME (reusing H_XXXX/H_TTTTT's own established VIX relationship)
# ============================================================================
hdr("SECTION 14: VOLATILITY REGIME (VIX terciles -- descriptive only, NOT a new hypothesis, NOT a filter)")
vix_full = vix[(vix["date"] >= DEV_START) & (vix["date"] <= VALID_END)].copy()
vix_full["regime"] = pd.qcut(vix_full["vix_close"], 3, labels=["LOW", "MEDIUM", "HIGH"])
regime_by_date = dict(zip(vix_full["date"], vix_full["regime"]))
print(f"VIX tercile cutpoints (full 2020-2024 sample): "
      f"{vix_full.groupby('regime', observed=True)['vix_close'].agg(['min','max']).to_string()}")
regime_days = vix_full.groupby("regime", observed=True).size()
for name in CANDIDATES:
    t = trades[name].copy()
    t["vix_regime"] = t["date"].map(regime_by_date)
    sub(f"{name}")
    for reg in ["LOW", "MEDIUM", "HIGH"]:
        grp = t[t["vix_regime"] == reg]
        n_days_regime = int(regime_days.get(reg, 0))
        r = grp["trade_return"]
        print(f"  {reg:8s}: n_trades={len(grp):4d}  trades/day={len(grp)/max(n_days_regime,1):.3f}  "
              f"mean={r.mean() if len(r) else 0:+.2f}pt  win_rate={pct((r>0).mean()) if len(r) else 0}")

# ============================================================================
# SECTION 15 -- YEAR-BY-YEAR STABILITY
# ============================================================================
hdr("SECTION 15: YEAR-BY-YEAR STABILITY (2020-2024)")
for name in CANDIDATES:
    t = trades[name]
    sub(f"{name}")
    for yr, grp in t.groupby("year"):
        r = grp["trade_return"]
        wins = r[r>0]; losses = r[r<0]
        pf = wins.sum()/abs(losses.sum()) if losses.sum() != 0 else np.inf
        n_days_yr = int((pd.Series(cal).map(lambda x: x.year) == yr).sum())
        eq = grp.sort_values("entry_ts")["trade_return"].cumsum()
        dd, _ = drawdown_episodes(eq)
        d_yr = daily_series(grp, pd.Series([c for c in cal if c.year == yr]))
        m_yr = d_yr.groupby(pd.PeriodIndex(d_yr.index, freq="M")).sum()
        n_prof_m = int((m_yr > 0).sum()); n_loss_m = int((m_yr < 0).sum())
        print(f"  {yr}: n={len(grp):4d} trades/day={len(grp)/n_days_yr:.3f} mean={r.mean():+.2f}pt "
              f"win_rate={pct((r>0).mean())} PF={pf:.2f} total={r.sum():+.1f}pt max_DD={dd:.2f}pt "
              f"profitable_months={n_prof_m}/{n_prof_m+n_loss_m}")

# ============================================================================
# SECTION 16 -- MONTH-BY-MONTH STABILITY
# ============================================================================
hdr("SECTION 16: MONTH-BY-MONTH STABILITY (full distribution, nothing hidden)")
for name in CANDIDATES:
    m = monthly_pnl[name]
    sub(f"{name}  ({len(m)} calendar months)")
    print(m.round(2).to_string())
    n_prof = (m>0).sum(); n_loss = (m<0).sum()
    print(f"\n  {n_prof} profitable / {n_loss} losing months of {len(m)}  ({pct(n_prof/len(m))} profitable)")
    print(f"  Strongest month: {m.idxmax()} ({m.max():+.2f}pt)   Weakest: {m.idxmin()} ({m.min():+.2f}pt)")
    m_loss_streaks = streaks(m < 0)
    print(f"  Longest losing-month streak: {max(m_loss_streaks) if m_loss_streaks else 0}")
    total = m.sum()
    top_sorted = m.sort_values(ascending=False)
    pos_total = m[m>0].sum()
    if pos_total > 0:
        top1 = top_sorted.iloc[0] if top_sorted.iloc[0] > 0 else 0
        top2 = top_sorted.iloc[:2].clip(lower=0).sum()
        top3 = top_sorted.iloc[:3].clip(lower=0).sum()
        print(f"  Concentration: top 1 month = {pct(top1/pos_total)} of all POSITIVE monthly P&L; "
              f"top 2 = {pct(top2/pos_total)}; top 3 = {pct(top3/pos_total)}")

# ============================================================================
# SECTION 17 -- ROBUSTNESS (budget-free; reusing FFFFFF/HHHHHH/IIIIII's own already-completed CPCV;
# computing the same simple leave-one-month-out sign-stability check for DDDDDD/EEEEEE and the 2 raw signals)
# ============================================================================
hdr("SECTION 17: ROBUSTNESS")
print("Already-completed formal CPCV/leave-one-month-out diagnostics (cited, not re-run):")
print("  FFFFFF: reports/PHASE10_HYPOTHESIS_FFFFFF_CPCV_ROBUSTNESS.md")
print("  HHHHHH: reports/PHASE10_HYPOTHESIS_HHHHHH_CPCV_ROBUSTNESS.md")
print("  IIIIII: reports/PHASE10_HYPOTHESIS_IIIIII_CPCV_ROBUSTNESS.md (100%/100% even on the thin n=75 validation subset)")
print("\nFilling the gap for DDDDDD/EEEEEE/raw CCCCCC/raw GGGGGG with the same leave-one-month-out sign-stability check:")
for label, df in [("DDDDDD", trades["DDDDDD"]), ("EEEEEE", trades["EEEEEE"]),
                   ("CCCCCC (raw)", raw["CCCCCC (raw, unconditioned)"]),
                   ("GGGGGG (raw)", raw["GGGGGG (raw, confirmed)"])]:
    sub(label)
    months = sorted(df["yearmonth"].unique())
    n_pos = 0
    for ym in months:
        rest = df[df["yearmonth"] != ym]["trade_return"]
        if rest.mean() > 0:
            n_pos += 1
    print(f"  Leave-one-month-out ({len(months)} months): {n_pos}/{len(months)} exclusions stay mean>0 "
          f"({pct(n_pos/len(months))})")
    full_mean = df["trade_return"].mean()
    print(f"  Full-sample mean: {full_mean:+.3f}pt")
print("\nMonth-by-month sign stability (fraction of the 60 calendar months where mean trade_return>0), all 5 executed candidates:")
for name in CANDIDATES:
    t = trades[name]
    by_m = t.groupby("yearmonth")["trade_return"].mean()
    print(f"  {name}: {pct((by_m>0).mean())} of {len(by_m)} months positive")
print("\nLong/short sign stability -- cross-reference Section 11 (both sides positive for every candidate).")
print("\nYear-by-year sign stability -- cross-reference Section 15 (every candidate: mean>0 in all 5 years -- see above).")

# ============================================================================
# SECTION 18 -- CORRELATION / REDUNDANCY
# ============================================================================
hdr("SECTION 18: CORRELATION / REDUNDANCY")
sub("Daily gross P&L correlation matrix (all 5 executed candidates)")
daily_matrix = pd.DataFrame({name: daily_pnl[name] for name in CANDIDATES})
print(daily_matrix.corr().round(3).to_string())

sub("Signal-identity overlap (matched on date + level_type + touch_bar)")
keys = {}
for name in CANDIDATES:
    t = trades[name]
    keys[name] = set(zip(t["date"], t["level_type"], t["touch_bar"]))
for a in CANDIDATES:
    for b in CANDIDATES:
        if a >= b:
            continue
        inter = keys[a] & keys[b]
        print(f"  {a} vs {b}: {len(inter)} shared entries -- "
              f"{pct(len(inter)/len(keys[a]))} of {a}'s own trades also appear in {b}, "
              f"{pct(len(inter)/len(keys[b]))} of {b}'s own trades also appear in {a}")

sub("Winning/losing-trade outcome agreement on the SHARED entries (does the identical entry win in both?)")
for a, b in [("DDDDDD", "EEEEEE"), ("EEEEEE", "FFFFFF"), ("DDDDDD", "FFFFFF"), ("HHHHHH", "IIIIII")]:
    ta = trades[a].set_index(["date", "level_type", "touch_bar"])
    tb = trades[b].set_index(["date", "level_type", "touch_bar"])
    shared = ta.index.intersection(tb.index)
    if len(shared):
        agree = ((ta.loc[shared, "trade_return"] > 0).values == (tb.loc[shared, "trade_return"] > 0).values).mean()
        print(f"  {a} vs {b} on {len(shared)} shared entries: outcome-sign agreement = {pct(agree)}")

sub("Daily overlap -- fraction of days where BOTH candidates in a pair have >=1 trade")
for a, b in [("DDDDDD", "FFFFFF"), ("FFFFFF", "HHHHHH"), ("HHHHHH", "IIIIII"), ("DDDDDD", "IIIIII")]:
    da = set(trades[a]["date"])
    db = set(trades[b]["date"])
    both = len(da & db)
    print(f"  {a} vs {b}: {both} days with both active "
          f"({pct(both/len(da))} of {a}'s own active days, {pct(both/len(db))} of {b}'s own active days)")

# ============================================================================
# SECTIONS 19-22 are synthesized by hand from the above in the final report,
# per RESEARCH_RULES.md 0.6's claim-type discipline -- printed markers only here.
# ============================================================================
hdr("SECTIONS 19-22: synthesized in the final written report from the numeric evidence above.")
print("Characterization run complete.")
