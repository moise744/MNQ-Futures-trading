"""URGENT re-verification (RESEARCH_RULES.md v22.373+) of `XAUUSD_PRE_NY_RANGE_
VOLATILITY_EVIDENCE_GATHERING.md` (v22.186, currently classified
PROMISING/EXPLORATORY for magnitude) -- flagged in the v22.373 critical
lookahead-bug discovery report as using the IDENTICAL same-UTC-date
"tokyo"+"london" grouping already confirmed to contain a lookahead
defect in `XAUUSD_ARLB1`'s own construction.

The original v22.186 script groups `pre_ny = full[session in
{tokyo, london}]` by the SAME `utc_date` as the "new_york" target, then
joins on that same date. Per v22.373's own direct verification, a given
UTC calendar date's own "tokyo"-labeled residual fragment (UTC ~22:00-
23:59) occurs chronologically AFTER that SAME date's own "new_york"
session (UTC ~13:00-22:00) has already closed -- so the "pre_ny_range"
computed for date D partly reflects price action that happened AFTER
date D's own NY session, not before it.

Unlike `XAUUSD_ARLB1`'s own DIRECTIONAL open-to-close test (fully
order-dependent, hence maximally vulnerable), v22.186's own target is a
RANGE (max high minus min low, order-independent) -- the contamination
is a magnitude question: does including the chronologically-later,
same-date tokyo residual materially change the measured relationship
with that date's own NY realized volatility, plausibly via a mechanical
channel (a volatile NY session closing near an extreme, with the
immediately-following few hours of tokyo-labeled trading still
reflecting -- or extending -- that same extreme)?

This script reruns the IDENTICAL two-gate test with the CORRECTED
same-date-shift-removed construction: "pre_ny" for NY-session-day D uses
tokyo(D-1) [the residual fragment that genuinely precedes today's own
london/NY, verified 100% causally valid the same way as the ARLB1
diagnostic] + london(D) [already correctly same-date, since london
chronologically precedes NY on the same UTC date], instead of the
original's own tokyo(D) + london(D).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.features.xauusd_sessions import session_label
from engine.xauusd_corpus import load_range

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel_original(full: pd.DataFrame) -> pd.DataFrame:
    """Exact reproduction of v22.186's own original construction."""
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date

    pre_ny = full[full["session"].isin(["tokyo", "london"])]
    pre_ny_range = pre_ny.groupby("utc_date").apply(lambda g: g["high"].max() - g["low"].min())

    ny = full[full["session"] == "new_york"].copy()
    ny["log_ret"] = np.log(ny["close"]).diff()
    ny_rv = ny.groupby("utc_date")["log_ret"].std()

    panel = pd.DataFrame({"pre_ny_range": pre_ny_range}).join(pd.DataFrame({"ny_rv": ny_rv}), how="inner")
    panel.index = pd.to_datetime(panel.index)
    return panel.sort_index()


def build_daily_panel_corrected(full: pd.DataFrame) -> pd.DataFrame:
    """CORRECTED: tokyo(D-1) [genuinely precedes] + london(D) [already
    correctly same-date], instead of tokyo(D) [chronologically FUTURE
    relative to that date's own NY session] + london(D)."""
    full = full.copy()
    full["session"] = session_label(full["timestamp"])
    full["utc_date"] = full["timestamp"].dt.date

    tokyo = full[full["session"] == "tokyo"]
    tokyo_hi = tokyo.groupby("utc_date")["high"].max()
    tokyo_lo = tokyo.groupby("utc_date")["low"].min()
    tokyo_hi_shifted = tokyo_hi.copy()
    tokyo_hi_shifted.index = [d + pd.Timedelta(days=1) for d in tokyo_hi_shifted.index]
    tokyo_lo_shifted = tokyo_lo.copy()
    tokyo_lo_shifted.index = [d + pd.Timedelta(days=1) for d in tokyo_lo_shifted.index]

    london = full[full["session"] == "london"]
    london_hi = london.groupby("utc_date")["high"].max()
    london_lo = london.groupby("utc_date")["low"].min()

    all_dates = sorted(set(tokyo_hi_shifted.index) | set(london_hi.index))
    combined_hi = pd.Series({d: np.nanmax([tokyo_hi_shifted.get(d, np.nan), london_hi.get(d, np.nan)]) for d in all_dates})
    combined_lo = pd.Series({d: np.nanmin([tokyo_lo_shifted.get(d, np.nan), london_lo.get(d, np.nan)]) for d in all_dates})
    pre_ny_range = combined_hi - combined_lo

    ny = full[full["session"] == "new_york"].copy()
    ny["log_ret"] = np.log(ny["close"]).diff()
    ny_rv = ny.groupby("utc_date")["log_ret"].std()

    panel = pd.DataFrame({"pre_ny_range": pre_ny_range}).join(pd.DataFrame({"ny_rv": ny_rv}), how="inner")
    panel.index = pd.to_datetime(panel.index)
    return panel.sort_index()


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))].dropna()
    threshold_lo = block["pre_ny_range"].quantile(1 / 3)
    threshold_hi = block["pre_ny_range"].quantile(2 / 3)
    low = block[block["pre_ny_range"] <= threshold_lo]
    high = block[block["pre_ny_range"] >= threshold_hi]
    print(f"  n days: {len(block):,}, low-tercile n={len(low):,}, high-tercile n={len(high):,}")
    if len(low) < 15 or len(high) < 15:
        print("  too few obs, skipping")
        return
    res = block_bootstrap_difference(high["ny_rv"].tolist(), low["ny_rv"].tolist(),
                                      block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  low-tercile mean NY realized vol: {low['ny_rv'].mean():.6f}")
    print(f"  high-tercile mean NY realized vol: {high['ny_rv'].mean():.6f}")
    print(f"  diff={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD 1-minute corpus (2019-2026)...")
    full = load_range("2019-01-01", "2026-08-31")

    print(f"\n\n{'#' * 90}\nSTEP 1: Reproduce v22.186's own ORIGINAL (potentially buggy) result\n{'#' * 90}")
    panel_orig = build_daily_panel_original(full)
    run_block(panel_orig, DEV_START, DEV_END, "DEVELOPMENT (ORIGINAL construction)")
    run_block(panel_orig, VAL_START, VAL_END, "VALIDATION (ORIGINAL construction)")

    print(f"\n\n{'#' * 90}\nSTEP 2: Re-run with the CORRECTED (tokyo(D-1)+london(D)) construction\n{'#' * 90}")
    panel_corr = build_daily_panel_corrected(full)
    run_block(panel_corr, DEV_START, DEV_END, "DEVELOPMENT (CORRECTED construction)")
    run_block(panel_corr, VAL_START, VAL_END, "VALIDATION (CORRECTED construction)")


if __name__ == "__main__":
    main()
