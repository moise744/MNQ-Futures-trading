"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.243+)

Track B (owner-directed 2026-09-08/09, standing "continue and never stop
until we found things" instruction): a genuinely fresh application of
the ONLY mechanism family that has produced real successes in this
program (heavy-volume absorption-test at an objectively-defined level,
per `MNQ_CAA1`'s own discovery arc, v22.6-v22.11) -- applied here to a
DYNAMIC level (the session VWAP's own N-std deviation band) never
tested for absorption before. Genuinely distinct from every prior VWAP
construction (deviation magnitude, v22.25/114, both NULL; rejection
wick at plain VWAP with no volume condition, v22.113, NULL) -- this is
the first screen combining VWAP with the specific HEAVY-VOLUME-TEST-
WITHOUT-BREAK construction that produced `MNQ_CAA1` itself.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness, mirroring `MNQ_CAA1`'s own original two-hypothesis journey
(the fade-at-a-level version was REJECTED, v22.6; the continuation
-after-absorption mirror was PROMISING/EXPLORATORY, v22.7-11): FADE
(heavy volume testing the VWAP band without breaking through reflects
a successfully defended level, price reverts toward VWAP) vs.
CONTINUATION (heavy volume at the band without an immediate break
reflects the early stage of an eventual break, price continues away
from VWAP). Reuses the causal VWAP/trailing-deviation-std infrastructure
from v22.25 verbatim and the block-own high-volume-tercile / heavy
-volume-test-without-break construction from `MNQ_CAA1`'s own original
screen (v22.6) verbatim, only the reference level changes (a dynamic
VWAP band instead of the static prior-day high/low).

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

VOLUME_AVG_WINDOW_MIN = 390 * 20  # trailing ~20 RTH trading days of 1-minute bars
HIGH_VOLUME_TERCILE = 2 / 3
BAND_K = 2.0  # VWAP +/- 2 trailing-std bands
TOLERANCE_FRACTION = 0.10  # "near" the band = within 10% of the band's own current width
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"

ZSCORE_TRAILING_DAYS = 20


def compute_vwap_bands(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    typical_price = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    pv = typical_price * rth["volume"]
    cum_pv = pv.groupby(rth["trade_date"]).cumsum()
    cum_vol = rth["volume"].groupby(rth["trade_date"]).cumsum()
    rth["vwap"] = cum_pv / cum_vol.replace(0, np.nan)
    rth["dev_points"] = rth["close"] - rth["vwap"]

    daily_std = rth.groupby("trade_date")["dev_points"].std()
    trailing_std = daily_std.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).mean().shift(1)
    rth["trailing_std"] = rth["trade_date"].map(trailing_std)

    rth["upper_band"] = rth["vwap"] + BAND_K * rth["trailing_std"]
    rth["lower_band"] = rth["vwap"] - BAND_K * rth["trailing_std"]

    vol_avg = rth["volume"].rolling(VOLUME_AVG_WINDOW_MIN, min_periods=390).mean().shift(1)
    rth["vol_ratio"] = rth["volume"] / vol_avg
    return rth


def find_band_absorption_tests(rth: pd.DataFrame, vol_thresh: float) -> pd.DataFrame:
    rth = rth.copy()
    tol = rth["trailing_std"] * BAND_K * TOLERANCE_FRACTION

    highs, lows = rth["high"].to_numpy(), rth["low"].to_numpy()
    ub, lb = rth["upper_band"].to_numpy(), rth["lower_band"].to_numpy()
    tol_arr = tol.to_numpy()
    vol_ratio = rth["vol_ratio"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    tested_upper_today, tested_lower_today = set(), set()
    test_dir = np.zeros(len(rth), dtype=int)  # +1 = upper-band test (fade SHORT), -1 = lower-band test (fade LONG)

    for i in range(len(rth)):
        if np.isnan(ub[i]) or np.isnan(tol_arr[i]) or np.isnan(vol_ratio[i]):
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

    rth["test_dir"] = test_dir
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) &
                          (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    print(f"  block-own high-volume threshold (top tercile of vol_ratio): {vol_thresh:.3f}")
    block = find_band_absorption_tests(raw_block, vol_thresh)
    events = block[block["test_dir"] != 0].copy()
    print(f"  n band-absorption-test events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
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
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = compute_vwap_bands(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests heavy-volume absorption at a DYNAMIC VWAP band, mirroring MNQ_CAA1's own")
    print("static-level construction -- both FADE and CONTINUATION reported for both blocks.")


if __name__ == "__main__":
    main()
