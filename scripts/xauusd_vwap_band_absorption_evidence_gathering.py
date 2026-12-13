"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.244+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): the VWAP-band heavy-volume
absorption construction just tested on MNQ (v22.244, NULL) applied
fresh to XAU/USD -- built and parameterized independently, no
assumption of transfer (Part I Sec 2/22). Labeled `OHLC+volume(broker
-specific)` per Part I Sec 3's own disclosure requirement -- XAU/USD's
own tick-count volume is broker/venue-specific, never treated as
equivalent to a consolidated-tape measure.

Mechanism, named loser, both tested with equal seriousness (mirroring
`XAUUSD_ARLB1`'s and MNQ_CAA1's own precedent of testing both fade and
continuation): FADE (heavy volume testing the VWAP band without
breaking through reflects a successfully defended level, price reverts
toward VWAP) vs. CONTINUATION (heavy volume at the band without an
immediate break reflects the early stage of an eventual break).

Construction: NY-session-only, reusing the causal VWAP infrastructure
verbatim and the block-own high-volume-tercile/heavy-volume-test
-without-break construction from `XAUUSD_ARLB1`'s own sibling screen
(continuation-after-absorption, v22.38) verbatim -- only the reference
level changes (VWAP +/- 2 trailing-std bands instead of the prior NY
-session day's own high/low).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline applied from the first run:
dev 2020-2022, validation 2023-2025.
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

VOLUME_AVG_WINDOW_BARS = 20 * 540  # ~20 NY-session trading days (9h/day, 1-min bars), causal
HIGH_VOLUME_TERCILE = 2 / 3
BAND_K = 2.0
TOLERANCE_FRACTION = 0.10
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
ZSCORE_TRAILING_DAYS = 20


def compute_vwap_bands(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    typical_price = (ny["high"] + ny["low"] + ny["close"]) / 3.0
    pv = typical_price * ny["volume"]
    cum_pv = pv.groupby(ny["trade_date"]).cumsum()
    cum_vol = ny["volume"].groupby(ny["trade_date"]).cumsum()
    ny["vwap"] = cum_pv / cum_vol.replace(0, np.nan)
    ny["dev_points"] = ny["close"] - ny["vwap"]

    # NOTE: XAU/USD's own 24/7-ish corpus has periodic stale/thin-quote days (already documented,
    # v20.15) producing scattered NaN daily-std values -- requiring ALL ZSCORE_TRAILING_DAYS days in
    # the window to be valid (min_periods == window size) causes essentially every window to fail.
    # A more lenient min_periods (half the window) is used here, a disclosed, reasonable adjustment
    # for a rolling average of daily summary statistics, not a lookahead concern.
    daily_std = ny.groupby("trade_date")["dev_points"].std()
    trailing_std = daily_std.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS // 2).mean().shift(1)
    ny["trailing_std"] = ny["trade_date"].map(trailing_std)

    ny["upper_band"] = ny["vwap"] + BAND_K * ny["trailing_std"]
    ny["lower_band"] = ny["vwap"] - BAND_K * ny["trailing_std"]

    vol_avg = ny["volume"].rolling(VOLUME_AVG_WINDOW_BARS, min_periods=540).mean().shift(1)
    ny["vol_ratio"] = ny["volume"] / vol_avg
    return ny


def find_band_absorption_tests(ny: pd.DataFrame, vol_thresh: float) -> pd.DataFrame:
    ny = ny.copy()
    tol = ny["trailing_std"] * BAND_K * TOLERANCE_FRACTION

    highs, lows = ny["high"].to_numpy(), ny["low"].to_numpy()
    ub, lb = ny["upper_band"].to_numpy(), ny["lower_band"].to_numpy()
    tol_arr = tol.to_numpy()
    vol_ratio = ny["vol_ratio"].to_numpy()
    dates = ny["trade_date"].to_numpy()

    tested_upper_today, tested_lower_today = set(), set()
    test_dir = np.zeros(len(ny), dtype=int)

    for i in range(len(ny)):
        if np.isnan(ub[i]) or np.isnan(tol_arr[i]) or np.isnan(vol_ratio[i]) or tol_arr[i] <= 0:
            continue
        if vol_ratio[i] < vol_thresh:
            continue
        d = dates[i]
        if (ub[i] - tol_arr[i]) <= highs[i] < ub[i] and d not in tested_upper_today:
            test_dir[i] = 1
            tested_upper_today.add(d)
        if lb[i] < lows[i] <= (lb[i] + tol_arr[i]) and d not in tested_lower_today:
            test_dir[i] = -1
            tested_lower_today.add(d)

    ny["test_dir"] = test_dir
    return ny


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    raw_block = ny_full[(ny_full.index.date >= pd.Timestamp(start).date()) &
                         (ny_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    print(f"  block-own high-volume threshold (top tercile of vol_ratio): {vol_thresh:.3f}")
    block = find_band_absorption_tests(raw_block, vol_thresh)
    events = block[block["test_dir"] != 0].copy()
    print(f"  n band-absorption-test events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(ny_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        fwd_events = fwd.reindex(events.index)
        for hyp_name, direction_multiplier in [("FADE", -1), ("CONTINUATION", +1)]:
            signed = (fwd_events * events["test_dir"] * direction_multiplier).dropna().tolist()
            if len(signed) < 10:
                continue
            res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"  [{hyp_name:>12}] {h}m: n={len(signed):>4} mean={res.point_estimate:+.6f} "
                  f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD 1-minute Dukascopy corpus...")
    full = load_range("2019-12-01", "2026-01-01")
    ny = build_ny_session(full)
    ny = compute_vwap_bands(ny)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests heavy-volume absorption at a DYNAMIC VWAP band on XAU/USD, mirroring the MNQ")
    print("screen (v22.244, NULL) -- built fresh, not assumed to transfer. OHLC+volume(broker-specific).")


if __name__ == "__main__":
    main()
