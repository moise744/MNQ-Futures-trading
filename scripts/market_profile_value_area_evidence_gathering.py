"""Discovery-phase evidence-gathering: Market Profile Value Area breakout/
rejection -- redirected here per
`reports/CROSS_ASSET_SIGNAL_FORWARD_PREDICTABILITY_SYNTHESIS_2026-08-07.md`,
away from the now-heavily-tested "external daily signal -> forward return"
template, toward a mechanism class not yet touched: intraday
volume-DISTRIBUTION structure (not a single VWAP average -- that is
Hypothesis L, already falsified -- and not an ICT price-pattern concept,
all five of which were tested and falsified/rejected this session).

Mechanism (CME's own Market Profile education material; Steidlmayer's
original framework, adopted exchange-wide, not a retail-educator claim):
each session's traded volume, distributed across price, reveals where the
most two-sided agreement on "fair value" occurred (the Point of Control,
POC, and the surrounding Value Area holding ~70% of volume). Price trading
OUTSIDE the prior session's Value Area reflects an attempt to establish a
NEW fair value; whether that attempt is confirmed (further two-sided
participation validates the new level -> continuation/"initiative"
activity) or rejected (no real participation follows -> price reverts back
into the old value area/"responsive" activity) is the classic Market
Profile day-type question (trend day vs. normal/non-trend day). Named
loser: participants who chase a Value Area breakout without checking
whether genuine participation (not just a brief price probe) confirms the
new level -- a well-documented retail-momentum-chasing failure mode in
futures-trading practice.

Data: MNQ's own already-owned 1-minute OHLCV + volume. Zero new data cost.
Volume-at-price approximated by bucketing each 1-minute bar's volume at its
close price into fixed 5-point buckets (a standard, defensible
approximation -- true tick-by-tick volume-at-price would need MBO data,
out of scope for this Discovery-stage check per RESEARCH_RULES.md 0.3's
mechanism-appropriate-data principle: this is a daily-resolution
regime-classification question, not a microstructure one).

Not a pre-registered hypothesis test. Block-bootstrap significance
throughout. No decision rule. Not logged against the variant budget
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

BUCKET_SIZE = 5.0  # points
VALUE_AREA_PCT = 0.70


def compute_value_area(prices: np.ndarray, volumes: np.ndarray, bucket_size: float, va_pct: float):
    """Returns (poc, vah, val) for one session's volume-at-price distribution."""
    buckets = np.floor(prices / bucket_size) * bucket_size
    df = pd.DataFrame({"bucket": buckets, "vol": volumes}).groupby("bucket")["vol"].sum().sort_index()
    if len(df) == 0 or df.sum() <= 0:
        return None, None, None

    poc_bucket = df.idxmax()
    total_vol = df.sum()
    target_vol = total_vol * va_pct

    included = {poc_bucket}
    acc_vol = df[poc_bucket]
    bucket_list = sorted(df.index.tolist())
    poc_idx = bucket_list.index(poc_bucket)
    lo_idx, hi_idx = poc_idx, poc_idx

    while acc_vol < target_vol and (lo_idx > 0 or hi_idx < len(bucket_list) - 1):
        vol_below = df[bucket_list[lo_idx - 1]] if lo_idx > 0 else -1
        vol_above = df[bucket_list[hi_idx + 1]] if hi_idx < len(bucket_list) - 1 else -1
        if vol_above >= vol_below:
            hi_idx += 1
            acc_vol += df[bucket_list[hi_idx]]
        else:
            lo_idx -= 1
            acc_vol += df[bucket_list[lo_idx]]

    val = bucket_list[lo_idx]
    vah = bucket_list[hi_idx] + bucket_size  # top of the top bucket
    return poc_bucket, vah, val


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute["date_only"] = minute.index.date

    print("Computing daily Value Area (POC/VAH/VAL) from each session's 1-minute volume-at-price "
          f"distribution (5-point buckets, {VALUE_AREA_PCT:.0%} value area)...")
    records = []
    for day, g in minute.groupby("date_only"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({
            "date_only": day,
            "poc": poc, "vah": vah, "val": val,
            "close": g["close"].iloc[-1],
            "high": g["high"].max(), "low": g["low"].min(),
        })
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    print(f"  {len(profile)} daily value-area profiles computed")

    # Shift so "prior day's" VAH/VAL/POC are compared against TODAY's close (causal).
    profile["prior_vah"] = profile["vah"].shift(1)
    profile["prior_val"] = profile["val"].shift(1)
    profile["prior_poc"] = profile["poc"].shift(1)

    profile["classification"] = np.where(
        profile["close"] > profile["prior_vah"], "breakout_up",
        np.where(profile["close"] < profile["prior_val"], "breakout_down", "inside_value")
    )

    closes = profile["close"].to_numpy()
    for h in [1, 5, 20]:
        profile[f"fwd_ret_{h}d"] = np.r_[closes[h:] - closes[:-h], [np.nan] * h]

    valid = profile.dropna(subset=["prior_vah", "prior_val"]).copy()
    print(f"  {len(valid)} days with a valid prior-day value area")
    print(f"  classification counts:\n{valid['classification'].value_counts().to_string()}")

    print("\n=== Check 1: does closing OUTSIDE the prior day's Value Area predict forward "
          "CONTINUATION (breakout confirmed) or REVERSION (breakout rejected)? ===")
    for cls in ["breakout_up", "breakout_down"]:
        sub_cls = valid[valid["classification"] == cls]
        print(f"\n  -- {cls} (n={len(sub_cls)}) --")
        for h in [1, 5, 20]:
            col = f"fwd_ret_{h}d"
            s = sub_cls.dropna(subset=[col])
            if len(s) < 10:
                continue
            res = block_bootstrap_mean(s[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
            baseline_mean = valid.dropna(subset=[col])[col].mean()
            print(f"    {h}d: n={len(s)}, mean fwd ret={res.point_estimate:+.2f}, p(vs 0)={res.p_value:.4f}, "
                  f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}] (unconditional baseline mean={baseline_mean:+.2f})")

    print("\n=== Check 2: regime breakdown by year, on the ACTUALLY significant bucket "
          "(breakout_down, both 1d and 5d) ===")
    for h in [1, 5]:
        col = f"fwd_ret_{h}d"
        bd = valid[valid["classification"] == "breakout_down"].dropna(subset=[col]).copy()
        bd["year"] = pd.to_datetime(bd["date_only"]).dt.year
        print(f"\n  -- {h}d horizon --")
        for yr in sorted(bd["year"].unique()):
            s = bd[bd["year"] == yr]
            if len(s) < 8:
                continue
            t, p = stats.ttest_1samp(s[col], 0)
            print(f"  {yr}: n={len(s)}, naive mean={s[col].mean():+.2f}, naive p={p:.4f} "
                  "(naive, quick regime scan only)")

    print("\n=== Check 3: does the breakout_down result hold WITHOUT 2020 (COVID-crash-dominated year)? ===")
    for h in [1, 5]:
        col = f"fwd_ret_{h}d"
        bd = valid[valid["classification"] == "breakout_down"].dropna(subset=[col]).copy()
        bd["year"] = pd.to_datetime(bd["date_only"]).dt.year
        ex2020 = bd[bd["year"] != 2020]
        res = block_bootstrap_mean(ex2020[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {h}d ex-2020: n={len(ex2020)}, mean={res.point_estimate:+.2f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")

    print("\n=== Check 4: does the reversion effect STRENGTHEN for larger downside breakouts "
          "(bigger penetration below prior VAL -- the mechanism says a more decisively unconfirmed "
          "probe should revert harder, not weaker)? Top-half vs bottom-half breakout magnitude. ===")
    bd_all = valid[valid["classification"] == "breakout_down"].dropna(subset=["fwd_ret_1d", "fwd_ret_5d"]).copy()
    bd_all["penetration"] = bd_all["prior_val"] - bd_all["close"]
    median_pen = bd_all["penetration"].median()
    shallow = bd_all[bd_all["penetration"] <= median_pen]
    deep = bd_all[bd_all["penetration"] > median_pen]
    for label, sub in [("shallow (below-median penetration)", shallow), ("deep (above-median penetration)", deep)]:
        for h in [1, 5]:
            col = f"fwd_ret_{h}d"
            res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
            print(f"  {label}, {h}d: n={len(sub)}, mean={res.point_estimate:+.2f}, p={res.p_value:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
