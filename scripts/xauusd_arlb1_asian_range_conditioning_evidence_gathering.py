"""XAU/USD track (RESEARCH_RULES.md v22.207+) -- a genuinely new conditioning of
`XAUUSD_ARLB1` (Asian-range/London-breakout fade, formally registered
Trial #1), using the Asian range's own SIZE (relative to its own
trailing average) as a magnitude regime classifier. This variable did
not exist as a tested conditioning dimension during ARLB1's own prior
diligence arc (v22.67-116) -- genuinely new ground, not a rescue.

Directly motivated by MNQ_CAA1's own analogous success this session
(v22.206-207): an "activity/range regime at the reference level" filter
substantially improved that candidate. Testing the parallel idea here --
does the SIZE of the Asian range itself (the very level ARLB1's own
breakout is measured against) predict the strength of the eventual fade?

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: NARROW-ASIAN-RANGE account -- an unusually tight Asian
range reflects a cleaner, more genuine liquidity-void level, plausibly
making a London "Judas swing" sweep of it MORE decisive (Asian
participants' own resting orders are more concentrated, a sweep clears
them more completely, strengthening the reversal). WIDE-ASIAN-RANGE
account (equally plausible) -- a wide, already-volatile Asian range
suggests genuine two-sided information already being priced in
overnight, making a subsequent London breakout MORE likely to be a
genuine continuation of that information rather than a stop-hunt.

Construction: reuses ARLB1's own identical, frozen breakout/fade event
population (`find_breakouts`) verbatim. Asian range (Tokyo session high
-low) causally normalized by a trailing 20-day average, terciled;
events split accordingly; forward return signed onto the FADE direction
(negative of the breakout's own direction, matching ARLB1's own
established convention) tested separately per tercile.

Budget-free Discovery-phase / Stage 2 conditioning work on an already
-registered Trial #1 -- NOT a new hypothesis, no variant budget
consumed (XAU/USD-OHLC ledger, 1/60 used). Split-sample discipline
(Part I Sec 10): dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

ADR_WINDOW = 20
FORWARD_HORIZONS_MIN = [15, 30, 60]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_asian_range_ratio(full: pd.DataFrame) -> pd.Series:
    tokyo = full[full["session"] == "tokyo"]
    asian_range = tokyo.groupby("utc_date").apply(lambda g: g["high"].max() - g["low"].min())
    asian_range.index = pd.to_datetime(asian_range.index)
    asian_range = asian_range.sort_index()
    avg20 = asian_range.shift(1).rolling(ADR_WINDOW).mean()
    return (asian_range / avg20)


def run_group(full: pd.DataFrame, events: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(events):,}")
    if len(events) < 30:
        print("    too few events, skipping")
        return
    log_close = np.log(full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * (-e["break_dir"])  # FADE direction, matching ARLB1's own established convention
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "FADE CONFIRMED" if res.point_estimate > 0 else "FADE CONTRADICTED"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def run_block(full: pd.DataFrame, asian_ratio: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    events = find_breakouts(block)
    events = events[events["break_dir"] != 0].copy()
    events["asian_ratio"] = events["utc_date"].map(lambda d: asian_ratio.get(pd.Timestamp(d), np.nan))
    events = events.dropna(subset=["asian_ratio"])

    threshold_lo = events["asian_ratio"].quantile(1 / 3)
    threshold_hi = events["asian_ratio"].quantile(2 / 3)
    narrow = events[events["asian_ratio"] <= threshold_lo]
    wide = events[events["asian_ratio"] >= threshold_hi]
    run_group(block, narrow, "NARROW Asian range")
    run_group(block, wide, "WIDE Asian range")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    print("Computing Asian-range ratio...")
    asian_ratio = build_asian_range_ratio(labeled)

    run_block(labeled, asian_ratio, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(labeled, asian_ratio, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nStage 2 conditioning conclusion (not a new hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A genuinely new conditioning of XAUUSD_ARLB1 using Asian-range size, motivated directly by")
    print("MNQ_CAA1's own analogous overnight-range filter success this session (v22.206-207).")


if __name__ == "__main__":
    main()
