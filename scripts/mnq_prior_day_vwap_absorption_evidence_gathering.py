"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.260+)

Track B, refocused on genuinely fresh OHLC-native price-structure
mechanisms per owner redirect (2026-09-10). A genuinely fresh reference
LEVEL, directly following `MNQ_CAA1`'s own successful heavy-volume
-absorption-test template (v22.6-11): yesterday's own COMPLETED session
VWAP (a single, volume-weighted "fair value" scalar), never before used
as a static reference level for the FOLLOWING day (distinct from
`MNQ_CAA1` itself, which uses the prior day's own HIGH/LOW extremes;
distinct from the already-tested TODAY's-own-still-forming intraday VWAP
deviation screens, v22.25/49/113/114, all NULL/MARGINAL, none of which
use a COMPLETED prior day's VWAP as a level for a NEW day).

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY (RESEARCH_RULES.md
Sec 16): MARKET STATE = yesterday's own fully-completed session VWAP, an
objectively-defined "fair value" anchor distinct from any price extreme.
EVENT = today's own price approaches that level (within a causal,
volatility-scaled tolerance) on unusually HIGH volume, WITHOUT actually
crossing it. MICROSTRUCTURE REACTION = ABSORPTION (heavy volume fails to
push price through yesterday's own fair-value anchor). ENTRY = tested
both as FADE (bounce away from the level) and CONTINUATION (eventual
break), mirroring `MNQ_CAA1`'s own two-hypothesis discovery journey
(the fade version at the prior-day HIGH/LOW was REJECTED, v22.6; the
continuation mirror was PROMISING/EXPLORATORY, v22.7-11).

Mechanism, named loser (Part II Sec II.6): yesterday's own VWAP
represents where the bulk of yesterday's own volume actually transacted
-- a genuine consensus "fair value," distinct from an extreme high/low
that may reflect only a thin, momentary excursion. A heavy-volume test
of that level today without a break could reflect either a successfully
-defended consensus price (FADE) or the early stage of a genuine
re-pricing away from yesterday's own consensus (CONTINUATION).

Construction: RTH-only, pure OHLC+volume. Yesterday's own VWAP computed
from RTH volume and typical price; tolerance = 10% of yesterday's own
RTH range (matching `MNQ_CAA1`'s own established convention); high
-volume = top tercile of a causal 20-day volume ratio; a test bar's own
high (low) comes within tolerance of the level without crossing it,
approaching from below (resistance test) or above (support test).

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

VOLUME_AVG_WINDOW_MIN = 20 * 390
HIGH_VOLUME_TERCILE = 2 / 3
TOLERANCE_FRACTION = 0.10
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_prior_day_vwap(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    typical_price = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    pv = typical_price * rth["volume"]
    daily_pv = pv.groupby(rth["trade_date"]).sum()
    daily_vol = rth.groupby("trade_date")["volume"].sum()
    daily_vwap = daily_pv / daily_vol.replace(0, np.nan)
    daily_hi = rth.groupby("trade_date")["high"].max()
    daily_lo = rth.groupby("trade_date")["low"].min()
    daily_range = daily_hi - daily_lo

    dates_sorted = sorted(daily_vwap.index)
    prior_vwap = {d: np.nan for d in dates_sorted}
    prior_range = {d: np.nan for d in dates_sorted}
    for i in range(1, len(dates_sorted)):
        prior_vwap[dates_sorted[i]] = daily_vwap[dates_sorted[i - 1]]
        prior_range[dates_sorted[i]] = daily_range[dates_sorted[i - 1]]
    rth["prior_day_vwap"] = rth["trade_date"].map(prior_vwap)
    rth["prior_day_range"] = rth["trade_date"].map(prior_range)
    return rth


def compute_vol_ratio(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    vol_avg = rth["volume"].rolling(VOLUME_AVG_WINDOW_MIN, min_periods=390).mean().shift(1)
    rth["vol_ratio"] = rth["volume"] / vol_avg
    return rth


def find_absorption_tests(rth: pd.DataFrame, vol_thresh: float) -> pd.DataFrame:
    rth = rth.copy()
    tol = rth["prior_day_range"] * TOLERANCE_FRACTION

    highs, lows = rth["high"].to_numpy(), rth["low"].to_numpy()
    vwap = rth["prior_day_vwap"].to_numpy()
    tol_arr = tol.to_numpy()
    vol_ratio = rth["vol_ratio"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    tested_res_today, tested_sup_today = set(), set()
    test_dir = np.zeros(len(rth), dtype=int)  # +1 = resistance test (from below), -1 = support test (from above)

    for i in range(len(rth)):
        if np.isnan(vwap[i]) or np.isnan(tol_arr[i]) or np.isnan(vol_ratio[i]) or tol_arr[i] <= 0:
            continue
        if vol_ratio[i] < vol_thresh:
            continue
        d = dates[i]
        # resistance test: high approaches (within tol) but does NOT reach/exceed the level
        if (vwap[i] - tol_arr[i]) <= highs[i] < vwap[i] and d not in tested_res_today:
            test_dir[i] = 1
            tested_res_today.add(d)
        # support test: low approaches (within tol) but does NOT reach/fall below the level
        if vwap[i] < lows[i] <= (vwap[i] + tol_arr[i]) and d not in tested_sup_today:
            test_dir[i] = -1
            tested_sup_today.add(d)

    rth["test_dir"] = test_dir
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) &
                          (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    marked = find_absorption_tests(raw_block, vol_thresh)
    events = marked[marked["test_dir"] != 0].copy()
    print(f"  n VWAP-absorption-test events: {len(events):,} "
          f"({(events['test_dir']==1).sum():,} resistance, {(events['test_dir']==-1).sum():,} support)")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(raw_block["close"])
    for hyp_name, direction_multiplier in [("FADE", -1), ("CONTINUATION", +1)]:
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            fwd_events = fwd.reindex(events.index)
            signed = (fwd_events * events["test_dir"] * direction_multiplier).dropna().tolist()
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
    rth = build_prior_day_vwap(rth)
    rth = compute_vol_ratio(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests heavy-volume absorption at YESTERDAY's own completed session VWAP -- a genuinely")
    print("fresh reference level, mirroring MNQ_CAA1's own successful template on a new level type.")


if __name__ == "__main__":
    main()
