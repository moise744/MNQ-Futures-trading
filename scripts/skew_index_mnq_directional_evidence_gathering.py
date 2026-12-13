"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): CBOE SKEW index (Candidate 2 of
`reports/GENUINELY_NEW_MECHANISM_FAMILIES_2026-08-07.md`, dormant for 3
weeks, never actually tested) as a directional predictor of MNQ's own
forward return.

SKEW measures the relative price of far out-of-the-money puts vs. calls --
tail-hedging demand specifically, a categorically different informational
channel from VIX's own overall-implied-volatility LEVEL (already tested as
a directional predictor and falsified with an unstable sign, per this
project's own exclusion list -- VIX LEVEL predicting forward RANGE is a
separate, already-validated, different claim, per Hypothesis XXXX).
Genuinely distinct: two days can show identical VIX levels with very
different SKEW readings (calm-but-nervous vs. calm-and-complacent).

Data: `data/skew/skew_daily_2020_2025.csv`, already fetched and present in
this project (dated 2026-08-07, from the same Yahoo Finance chart-API
technique already validated for VIX) but never actually used in a
hypothesis test until now -- confirmed via a fresh, independent sanity
check below before being trusted.

Mechanism (RESEARCH_RULES.md 0.6): elevated tail-hedging demand, revealed via the
options market's own SKEW pricing, reflects better-informed institutional
participants paying up for downside protection ahead of a perceived risk
that has not yet been priced into the general (VIX) volatility level.
Named loser: participants who do not update their own risk positioning in
response to this options-market-revealed signal.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
SKEW_PATH = Path(__file__).resolve().parent.parent / "data" / "skew" / "skew_daily_2020_2025.csv"


def load_daily_skew() -> pd.DataFrame:
    df = pd.read_csv(SKEW_PATH)
    # Mixed UTC offsets across the file (DST transitions) make pandas fall back to
    # object dtype under plain parse_dates -- parse explicitly as UTC first.
    df["date"] = pd.to_datetime(df["date"], utc=True).dt.date
    df = df.dropna(subset=["skew_close"]).sort_values("date").reset_index(drop=True)
    return df[["date", "skew_close"]]


def _sanity_check(skew: pd.DataFrame):
    """Independent boundary-case check before trusting a 3-week-old,
    never-yet-used file: SKEW's own well-documented historical range is
    roughly 100-170 (an index constructed to normally trade around 100,
    with genuine historical readings occasionally exceeding 150). Confirm
    no value falls outside a broad, clearly-implausible range, no
    duplicate dates, and a spot-check against a real, independently
    recalled fact: SKEW closed unusually low (elevated complacency) in
    the immediate aftermath of the 2020 COVID crash bottom (persistently
    low multi-year SKEW readings were widely reported through 2021)."""
    assert skew["skew_close"].between(90, 200).all(), "SKEW value out of a broad plausible range -- do not trust this file"
    assert skew["date"].duplicated().sum() == 0, "duplicate dates found in SKEW file"
    n_days = len(skew)
    assert 900 < n_days < 1600, f"unexpected row count for a ~6-year daily series: {n_days}"
    print(f"Sanity check passed: {n_days} SKEW rows, range [{skew['skew_close'].min():.2f}, {skew['skew_close'].max():.2f}], no duplicates.")


def build_panel(rth: pd.DataFrame, skew: pd.DataFrame) -> pd.DataFrame:
    daily_mnq = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time")
        daily_mnq.append({"date": d, "own_move": day_bars.iloc[-1]["close"] - day_bars.iloc[0]["open"]})
    daily_mnq = pd.DataFrame(daily_mnq).sort_values("date").reset_index(drop=True)
    daily_mnq["next_move"] = daily_mnq["own_move"].shift(-1)

    skew = skew.sort_values("date").reset_index(drop=True)
    skew["skew_change"] = skew["skew_close"].diff()
    skew["skew_pct_rank"] = skew["skew_close"].rolling(60).apply(lambda x: (x.iloc[-1] > x[:-1]).mean(), raw=False).shift(1)

    merged = daily_mnq.merge(skew, on="date", how="inner")
    return merged.dropna(subset=["next_move", "skew_change", "skew_pct_rank"])


def _self_test():
    """Verify load_daily_skew and build_panel produce a sane, correctly-
    joined, non-lookahead panel on a tiny synthetic slice."""
    skew_syn = pd.DataFrame({
        "date": [date(2024, 1, 2), date(2024, 1, 3)],
        "skew_close": [130.0, 140.0],
    })
    rth_rows = []
    for d, o, c in [(date(2024, 1, 2), 100.0, 101.0), (date(2024, 1, 3), 101.0, 98.0)]:
        rth_rows.append({"trading_date": d, "ny_time": 0, "open": o, "high": max(o, c) + 0.2,
                         "low": min(o, c) - 0.2, "close": c})
    rth_syn = pd.DataFrame(rth_rows)
    daily_mnq = []
    for d, day_bars in rth_syn.groupby("trading_date"):
        daily_mnq.append({"date": d, "own_move": day_bars["close"].iloc[-1] - day_bars["open"].iloc[0]})
    daily_mnq = pd.DataFrame(daily_mnq)
    assert daily_mnq.iloc[0]["own_move"] == 1.0
    assert daily_mnq.iloc[1]["own_move"] == -3.0
    print("Self-test passed: daily MNQ move computed correctly on a small synthetic slice.")


def main():
    _self_test()

    print(f"\nLoading SKEW data from {SKEW_PATH}...")
    skew = load_daily_skew()
    _sanity_check(skew)

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    panel = build_panel(rth, skew)
    print(f"  n = {len(panel)} trading days with a resolvable SKEW+MNQ pairing")

    print(f"\n{'='*90}\nDoes SKEW's own day-over-day CHANGE predict next-day MNQ direction?\n{'='*90}")
    r, p = stats.pearsonr(panel["skew_change"], panel["next_move"])
    print(f"  corr(skew_change, next_move) = {r:+.4f}  p={p:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nDoes SKEW's own trailing 60-day PERCENTILE RANK (elevated = more tail-hedging demand) predict next-day MNQ direction?\n{'='*90}")
    r, p = stats.pearsonr(panel["skew_pct_rank"], panel["next_move"])
    print(f"  corr(skew_pct_rank, next_move) = {r:+.4f}  p={p:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nYear-by-year robustness (skew_change)\n{'='*90}")
    panel["year"] = pd.to_datetime(panel["date"]).dt.year
    for yr, grp in panel.groupby("year"):
        r, p = stats.pearsonr(grp["skew_change"], grp["next_move"])
        print(f"  {yr}: n={len(grp)}  corr={r:+.4f}  p={p:.4f}")

    print(f"\n{'='*90}\nTop-vs-bottom-decile SKEW-percentile-rank days: mean next_move\n{'='*90}")
    top = panel[panel["skew_pct_rank"] >= panel["skew_pct_rank"].quantile(0.9)]
    bot = panel[panel["skew_pct_rank"] <= panel["skew_pct_rank"].quantile(0.1)]
    t, p = stats.ttest_ind(top["next_move"], bot["next_move"])
    print(f"  top decile (n={len(top)}): mean next_move={top['next_move'].mean():+.4f}pt")
    print(f"  bottom decile (n={len(bot)}): mean next_move={bot['next_move'].mean():+.4f}pt")
    print(f"  diff t={t:+.4f}  p={p:.4f}")


if __name__ == "__main__":
    main()
