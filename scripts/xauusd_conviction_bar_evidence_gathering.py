"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.266+)

Track B, refocused on genuinely fresh OHLC-native price-structure
mechanisms per owner redirect (2026-09-10). The "conviction bar"
construction just tested on MNQ (v22.259, MARGINAL: real dev effect that
fades to zero in validation) applied fresh to XAU/USD -- built and
parameterized independently, no assumption of transfer (Part I Sec 2/
22). NY-session-only, matching this track's own established convention.

Mechanism, named loser, same as the MNQ version: CONTINUATION (a large
-range bar closing at its own extreme reflects one-sided pressure that
met no resistance whatsoever) vs. REVERSAL (an unusually large, un
-rejected move is itself evidence of an overextension that reverses).

Construction: NY-session-only, pure OHLC. Bar range causally z-scored
(as a ratio) against a trailing 20-day distribution; top-decile range
AND close within 15% of the bar's own high (bullish) or low (bearish)
jointly define the event; forward return signed onto the bar's own
direction.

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

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

RANGE_DECILE = 0.90
CLOSE_LOCATION_THRESHOLD = 0.15
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
ZSCORE_TRAILING_DAYS = 20


def build_signal(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    ny["bar_range"] = ny["high"] - ny["low"]

    daily_avg_range = ny.groupby("trade_date")["bar_range"].mean()
    trailing_avg = daily_avg_range.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS // 2).mean().shift(1)
    ny["trailing_avg_range"] = ny["trade_date"].map(trailing_avg)
    ny["range_ratio"] = ny["bar_range"] / ny["trailing_avg_range"]

    rng = ny["bar_range"].replace(0, np.nan)
    close_from_high = (ny["high"] - ny["close"]) / rng
    close_from_low = (ny["close"] - ny["low"]) / rng
    return ny, close_from_high, close_from_low


def run_block(ny: pd.DataFrame, close_from_high: pd.Series, close_from_low: pd.Series,
              start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = ny[(ny.index >= pd.Timestamp(start, tz="UTC")) & (ny.index <= pd.Timestamp(end, tz="UTC"))]
    block = block.dropna(subset=["range_ratio"])
    thresh = block["range_ratio"].quantile(RANGE_DECILE)
    large_range = block[block["range_ratio"] >= thresh]

    cfh = close_from_high.reindex(large_range.index)
    cfl = close_from_low.reindex(large_range.index)
    bullish = large_range[cfh <= CLOSE_LOCATION_THRESHOLD]
    bearish = large_range[cfl <= CLOSE_LOCATION_THRESHOLD]
    print(f"  n conviction bars: {len(bullish) + len(bearish):,} ({len(bullish):,} bullish, {len(bearish):,} bearish)")

    events = pd.concat([
        pd.Series(1, index=bullish.index), pd.Series(-1, index=bearish.index)
    ]).sort_index()
    events = events[~events.index.duplicated(keep="first")]
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(ny["close"])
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
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny, close_from_high, close_from_low = build_signal(ny)

    run_block(ny, close_from_high, close_from_low, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, close_from_high, close_from_low, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests the 'conviction bar' construction just tried on MNQ (v22.259, MARGINAL) fresh on")
    print("XAU/USD -- built independently, no assumed transfer.")


if __name__ == "__main__":
    main()
