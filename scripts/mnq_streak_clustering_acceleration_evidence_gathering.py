"""A genuinely fresh mechanism-inventory angle (RESEARCH_RULES.md v22.19+),
distinct from every screen tried so far this session: does a same-
direction STREAK'S OWN continuation tendency depend on whether market
activity is currently ACCELERATING (rising clustering ratio) or not?

Book grounding (`books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_
DIRECTIONS.md`; Ch. 22's own "market-maker panic" account): a run of
same-direction moves can create anxiety for liquidity providers on the
opposing side, who withdraw, thinning the book and ACCELERATING the very
move that spooked them -- a self-reinforcing continuation mechanism,
structurally the OPPOSITE of the ordinary "tit-for-tat" resilience that
this program's other conditioning attempts have mostly been probing
(fade-favoring). This is a directly different, causally-motivated
prediction: continuation should be more likely specifically when a
streak coincides with ACCELERATING (not merely elevated-LEVEL) activity
clustering -- a genuinely different dimension from every clustering-ratio
test already run this session (v22.1's own unconditioned magnitude test;
v22.2/v22.5's own LEVEL-based regime split and entry filter on the
overnight-sweep fade; v22.19's own LEVEL-based tercile split on
MNQ_CAA1). None of those tested the RATE OF CHANGE of clustering ratio,
nor paired it with a pure momentum/streak construction.

PRE-REGISTERED HYPOTHESIS, stated before any result is seen: streaks
(Phase A screen 2's own construction, v19.2, MARGINAL when tested
unconditionally) should show a MORE continuation-leaning (or, at least,
LESS reversal-leaning) forward-return profile when clustering ratio is
RISING (comparing its current value to 10 bars earlier) than when it is
flat or falling during the same streak. Both subsets reported in full
regardless of outcome (Part I Sec 12). Not a rescue of v19.2's own
MARGINAL classification, which stands unchanged -- this asks whether a
genuinely different conditioning dimension (rate of change, not level)
identifies a subset with a different forward-return profile.

Reuses Phase A screen 2's own streak construction verbatim (Part II
Sec II.8).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_activity_clustering_ratio_magnitude_evidence_gathering import (
    CR_WINDOW_BARS,
    MIN_WINDOW_BARS,
)
from mnq_phaseA_consecutive_bars_evidence_gathering import (
    build_signal,
    to_rth,
)

CR_ACCEL_LAG = 10  # bars back, for the "is clustering ratio rising" comparison
FORWARD_HORIZONS = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_clustering_acceleration(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    vol = df["volume"]
    roll_mean = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).mean().shift(1)
    roll_var = vol.rolling(CR_WINDOW_BARS, min_periods=MIN_WINDOW_BARS).var().shift(1)
    df["clustering_ratio"] = roll_var / roll_mean
    df["cr_rising"] = df["clustering_ratio"] > df["clustering_ratio"].shift(CR_ACCEL_LAG)
    return df


def run_block(df: pd.DataFrame, label: str, streak_len: int):
    print(f"\n{'=' * 78}\n{label} -- streak length={streak_len}\n{'=' * 78}")
    streak_bars = df[(df["streak_len"] == streak_len) & df["cr_rising"].notna()]
    print(f"  n streak events total: {len(streak_bars):,}")

    for subset_name, mask in [("RISING clustering ratio", streak_bars["cr_rising"]),
                               ("FLAT/FALLING clustering ratio", ~streak_bars["cr_rising"])]:
        sub = streak_bars[mask]
        print(f"\n  --- {subset_name}, n={len(sub):,} ---")
        for h in FORWARD_HORIZONS:
            col = f"fwd_ret_signed_{h}m"
            s = sub.dropna(subset=[col])
            if len(s) < 100:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            res = block_bootstrap_mean(s[col].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            interp = "CONTINUATION-leaning" if res.point_estimate > 0 else "REVERSAL-leaning"
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(s):,}, mean_signed_ret={res.point_estimate:+.6f} [{interp}], "
                  f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    sig = build_signal(rth)
    sig = add_clustering_acceleration(sig)

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    # Focus on streak length 4, the strongest cell in v19.2's own original (unconditioned) result.
    streak_len = 4
    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})", streak_len)
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})", streak_len)

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Pre-registered expectation: streaks show a more continuation-leaning (or less reversal-leaning)")
    print("profile when clustering ratio is RISING than when FLAT/FALLING. Not a rescue of v19.2's own")
    print("MARGINAL classification, which stands unchanged -- a genuinely different conditioning dimension")
    print("(rate of change, not level) from every clustering-ratio test run so far this session.")


if __name__ == "__main__":
    main()
