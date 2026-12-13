"""OHLC-Based Technical Edge Discovery Program -- a placebo/null-baseline
diagnostic addressing a genuinely open question raised across this
session's own accumulated record: at least 4 structurally unrelated
candidates (swing-structure break, day-of-week Monday, Liu & Tse
overnight-return, turn-of-month) each showed a pooled/2-block result
whose own significance traced, under year-by-year replication, to ONE
specific year -- but not always the SAME year (2020 in two cases, 2023
in two others). This raises a real methodological question this session
has not yet directly answered: is "pooled significance concentrated in
one year" itself diagnostic of something genuinely present in these
specific candidates, or is it simply the EXPECTED statistical signature
of testing small (~250-observation) yearly subsamples at alpha=0.05,
regardless of whether any real effect exists anywhere?

This is a Question A (magnitude/methodology) diagnostic, not a
directional-edge screen -- it tests the RESEARCH PROCESS itself, not the
market. Construction: an economically MEANINGLESS partition (ISO
calendar-week-number parity -- odd vs. even week of the year, chosen
specifically because it has no plausible market mechanism, Part I Sec 5's
"name a mechanism" requirement is deliberately NOT satisfiable here, on
purpose) is run through the EXACT SAME dev/validation two-block test and
year-by-year replication methodology already used throughout this
session. If this known-null placebo ALSO shows a "pooled/one-year"
pattern at a similar rate to the real candidates, that is strong evidence
the pattern is a generic small-sample statistical artifact, not a
genuine signature of unusual price behavior in specific years. If the
placebo does NOT show this pattern, that argues the real candidates'
own year-concentration is not fully explained by sample-size noise alone.

Budget-free Discovery-phase / methodology diagnostic (RESEARCH_RULES.md Part II
Sec II.12) -- no variant budget consumed, no hypothesis about market
behavior is being tested here at all.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
BLOCK_SIZE = 5
N_PLACEBO_PARTITIONS = 5  # test several genuinely arbitrary partitions, not just one

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_daily(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["trade_date"] = df.index.date
    daily = df.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))
    daily["daily_ret"] = np.log(daily["rth_close"]) - np.log(daily["rth_open"])
    daily.index = pd.to_datetime(daily.index)
    return daily


def run_placebo(daily: pd.DataFrame, partition_seed: int):
    """An economically meaningless partition: ISO week number, offset by partition_seed, taken
    mod 2. Deliberately chosen to have no plausible market mechanism (Part I Sec 5's own
    named-mechanism requirement is intentionally left unsatisfied here)."""
    iso_week = daily.index.isocalendar().week.to_numpy()
    is_group_a = ((iso_week + partition_seed) % 2) == 0
    daily = daily.copy()
    daily["placebo_group"] = is_group_a

    results = {}
    for block_label, start, end in [("DEV", DEV_START, DEV_END), ("VAL", VAL_START, VAL_END)]:
        block = daily[(daily.index.date >= pd.Timestamp(start).date()) & (daily.index.date <= pd.Timestamp(end).date())]
        ys = block.loc[block["placebo_group"], "daily_ret"].dropna().to_numpy()
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        results[block_label] = (len(ys), res.point_estimate, res.p_value)

    year_results = {}
    for year in YEARS:
        sub = daily[(daily.index.year == year) & daily["placebo_group"]]
        ys = sub["daily_ret"].dropna().to_numpy()
        if len(ys) < 10:
            continue
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        year_results[year] = (len(ys), res.point_estimate, res.p_value)

    return results, year_results


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily(rth)
    print(f"Total RTH trading days: {len(daily):,}")

    dev_block_sig_count = 0
    val_block_sig_count = 0
    at_least_one_year_sig_count = 0
    total_partitions = N_PLACEBO_PARTITIONS

    for seed in range(N_PLACEBO_PARTITIONS):
        print(f"\n{'=' * 78}\nPLACEBO PARTITION #{seed + 1} (ISO week parity, offset={seed})")
        print("=" * 78)
        block_results, year_results = run_placebo(daily, seed)
        for label, (n, pe, p) in block_results.items():
            sig = "SIGNIFICANT" if p < 0.05 else "not significant"
            print(f"  {label} block: n={n:,}, mean_ret={pe:+.6f}, p={p:.4f} [{sig}]")
            if label == "DEV" and p < 0.05:
                dev_block_sig_count += 1
            if label == "VAL" and p < 0.05:
                val_block_sig_count += 1

        any_year_sig = False
        for year, (n, pe, p) in year_results.items():
            sig = "SIGNIFICANT" if p < 0.05 else "not significant"
            print(f"    {year}: n={n:,}, mean_ret={pe:+.6f}, p={p:.4f} [{sig}]")
            if p < 0.05:
                any_year_sig = True
        if any_year_sig:
            at_least_one_year_sig_count += 1

    print(f"\n{'=' * 78}\nPlacebo diagnostic conclusion")
    print("=" * 78)
    print(f"Across {total_partitions} genuinely arbitrary, economically meaningless partitions:")
    print(f"  DEV block reached p<0.05: {dev_block_sig_count}/{total_partitions}")
    print(f"  VAL block reached p<0.05: {val_block_sig_count}/{total_partitions}")
    print(f"  At least one individual year reached p<0.05: {at_least_one_year_sig_count}/{total_partitions}")
    print("If 'at least one year significant' occurs frequently here despite NO real economic content,")
    print("that is direct evidence the single-year-concentration pattern observed on real candidates this")
    print("session is substantially a small-sample statistical artifact, not a genuine market signature.")


if __name__ == "__main__":
    main()
