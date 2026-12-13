"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.258+)

Track B, refocused on genuinely fresh OHLC-native price-structure
mechanisms per owner redirect (2026-09-10: "why are you using macro?").
A genuinely novel combination never jointly tested in this program: a
"CONVICTION BAR" -- a bar with an unusually LARGE range (top-decile,
causal, distinct from v19.1's own RETURN-z-score-based extreme-move
screen) that ALSO closes very near its own extreme (within 15% of its
own high or low). Prior screens tested bar SIZE (v19.1, extreme return)
and candle wick GEOMETRY (v19.3, rejection candle, NULL) each in
isolation; this is the first screen to require BOTH jointly -- a large
bar that closes near its own extreme shows NO immediate rejection at
all (the opposite structural signature from a rejection/pin-bar candle),
a genuinely different, undertested condition.

Mechanism, named loser (Part II Sec II.6): CONTINUATION (a large-range
bar closing at its own extreme reflects one-sided pressure that met no
resistance whatsoever within the bar itself -- the path of least
resistance continues) vs. REVERSAL (an unusually large, un-rejected move
is itself evidence of an overextension/climax that reverses once the
immediate order-flow burst is absorbed). Both tested with equal
seriousness.

Construction: RTH-only, pure OHLC. Bar range = high-low, causal z-score
against a trailing 20-day distribution of 1-minute bar ranges (matching
this program's own established trailing-window convention); top-decile
range AND close within 15% of the bar's own high (bullish conviction) or
low (bearish conviction) jointly define the event; forward return
signed onto the bar's own direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed. Split-sample
discipline applied from the first run: dev 2020-2022, validation 2023
-2025.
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

RANGE_DECILE = 0.90
CLOSE_LOCATION_THRESHOLD = 0.15
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["bar_range"] = rth["high"] - rth["low"]
    # trailing 20-day average of bar range, computed on complete PRIOR days only
    daily_avg_range = rth.groupby("trade_date")["bar_range"].mean()
    trailing_avg = daily_avg_range.rolling(20, min_periods=20).mean().shift(1)
    rth["trailing_avg_range"] = rth["trade_date"].map(trailing_avg)
    rth["range_ratio"] = rth["bar_range"] / rth["trailing_avg_range"]

    rng = rth["bar_range"].replace(0, np.nan)
    close_from_high = (rth["high"] - rth["close"]) / rng
    close_from_low = (rth["close"] - rth["low"]) / rng

    rth["direction"] = 0
    return rth, close_from_high, close_from_low


def run_block(rth: pd.DataFrame, close_from_high: pd.Series, close_from_low: pd.Series,
              start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block_mask = (rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())
    block = rth[block_mask].dropna(subset=["range_ratio"])
    thresh = block["range_ratio"].quantile(RANGE_DECILE)
    large_range = block[block["range_ratio"] >= thresh]

    cfh = close_from_high.reindex(large_range.index)
    cfl = close_from_low.reindex(large_range.index)
    bullish = large_range[cfh <= CLOSE_LOCATION_THRESHOLD]
    bearish = large_range[cfl <= CLOSE_LOCATION_THRESHOLD]
    print(f"  block-own range threshold (top {int((1-RANGE_DECILE)*100)}%): {thresh:.3f}")
    print(f"  n conviction bars: {len(bullish) + len(bearish):,} ({len(bullish):,} bullish, {len(bearish):,} bearish)")

    events = pd.concat([
        pd.Series(1, index=bullish.index), pd.Series(-1, index=bearish.index)
    ]).sort_index()
    events = events[~events.index.duplicated(keep="first")]
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth["close"])
    for hyp_name, direction_multiplier in [("CONTINUATION", +1), ("REVERSAL", -1)]:
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            fwd_events = fwd.reindex(events.index)
            signed = (fwd_events * events * direction_multiplier).dropna().tolist()
            if len(signed) < 20:
                continue
            res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    [{hyp_name:>12}] {h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    rth, close_from_high, close_from_low = build_signal(rth)

    run_block(rth, close_from_high, close_from_low, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, close_from_high, close_from_low, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests a 'conviction bar' -- large range AND close near its own extreme, jointly --")
    print("never tested in combination before (size and close-location each tested alone previously).")


if __name__ == "__main__":
    main()
