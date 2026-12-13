"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.31+) --
a purpose-built, independently-motivated refinement of the volume-climax
candidate (v22.30, NULL): that screen's own report explicitly flagged,
BEFORE seeing what excluding the open would do, that its climax bar was
heavily and mechanically concentrated in the RTH open's own first 30
minutes (~53-65% of all events) -- a well-known, structural artifact of
the open itself (the largest single influx of new information/orders of
the day, unrelated to any "surprise" mid-session volume spike). This
screen tests the identical mechanism on a genuinely different population:
the day's own single highest-volume bar EXCLUDING the first 30 minutes,
isolating a genuine intraday volume surprise from the mechanical opening
effect. This is an independently-motivated refinement, not a post-hoc
rescue (Part I Sec 12) -- the exclusion criterion (first 30 minutes) was
stated as a reasonable next step in v22.30's own report before this
screen's own result was seen, for a structural reason (removing a known
confound), not because v22.30's own result looked promising and needed
saving (it did not; it was a clean null).

Same disclosed lookahead caveat as v22.30 (Part II Sec II.10): identifying
"the day's own maximum-volume bar" (even restricted to post-09:59:59)
still requires knowing no later bar in the same window will have higher
volume -- an honest, explicitly-labeled lookahead diagnostic, not a
live-tradable signal in its tested form.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used by the already-logged MNQ_CAA1 trial). Split-
sample discipline (Part I Sec 10) applied from this first run: dev
2020-2022, validation 2023-2025. Data scope: pure OHLC+volume, RTH session
only (Part I Sec 3), matching v22.30's own scope exactly except for the
first-30-minute exclusion.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

EXCLUDE_MINUTES = 30  # exclude the first 30 minutes of RTH (09:30-09:59) from climax-bar eligibility
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 5  # daily-level series, ~1 trading week
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_climax_events(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["minutes_since_open"] = rth.groupby("trade_date").cumcount()
    eligible = rth[rth["minutes_since_open"] >= EXCLUDE_MINUTES]
    idx_of_max = eligible.groupby("trade_date")["volume"].idxmax()
    events = rth.loc[idx_of_max].copy()
    events["direction"] = np.sign(events["close"] - events["open"])
    events = events[events["direction"] != 0]
    return events


def run_block(rth_full: pd.DataFrame, events_all: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    events = events_all[(events_all.index.date >= pd.Timestamp(start).date()) & (events_all.index.date <= pd.Timestamp(end).date())].copy()
    print(f"  n climax-bar events (post-first-{EXCLUDE_MINUTES}-min): {len(events):,} "
          f"({(events['direction'] == 1).sum():,} bullish, {(events['direction'] == -1).sum():,} bearish)")
    print(f"  climax-bar timing (minutes since RTH open): "
          f"mean={events['minutes_since_open'].mean():.1f}, median={events['minutes_since_open'].median():.1f}")

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    events_all = build_climax_events(rth)

    run_block(rth, events_all, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, events_all, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("An independently-motivated refinement of v22.30 (NULL), excluding the mechanical RTH-open")
    print("volume concentration to isolate a genuine intraday volume surprise. Still an honest lookahead")
    print("diagnostic, not a live-tradable construction as tested.")


if __name__ == "__main__":
    main()
