"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.5) --
the last untested pre-book ACTIVE-list mechanism (Part I Sec 25):
**absorption near objectively defined levels** (OHLC/volume-proxy
version), genuinely distinct from the already-tested sweep-failure-
reclaim (v21.3/v21.6, which requires an actual intrabar penetration
BEYOND the level) and from the breakout-absorption-failure screen
(v21.4, which conditions on a rolling-range breakout, not a fixed
reference level).

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP ->
SCALP -> EXIT (RESEARCH_RULES.md Sec 16): MARKET STATE = the prior RTH day's own
high/low, an objectively defined, widely-watched level (reused verbatim
from v21.3). EVENT = an RTH bar TESTS the level -- its own high (low)
comes within a causal, volatility-scaled tolerance of the level -- on
unusually HIGH volume (top tercile of a causal 20-day volume ratio) --
WITHOUT actually breaking it (high stays strictly below the level for a
resistance test, low strictly above for a support test). MICROSTRUCTURE
REACTION = ABSORPTION, by construction: aggressive volume pressed toward
the level and failed to break it, the OHLC+volume-native signature of a
defended level (the order-flow-native version would be resting depth
absorbing the incoming flow; we cannot observe that directly, MBO
deprioritized per Sec 3/v21.2, so heavy volume + no breakthrough is used
as the proxy). ENTRY = fade AWAY from the level at the test bar's own
close. STOP = beyond the tested level itself (a natural, structurally-
derived level). SCALP = real point-value MAE/MFE, built in from the
start per Sec 15.

Mechanism, named loser (Part II Sec II.6): a well-known level tested with
genuinely heavy volume yet failing to break plausibly reflects a large,
resting counterparty defending that level (institutional profit-taking
or a resting order at a widely-watched price) -- breakout-anticipating
traders who pressed the level on the test bar itself, expecting a
breakthrough that did not come, are the structurally wrong-footed
counterparty once price fades away.

Budget-free Discovery-phase screen (Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
0/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. Data scope: OHLC+volume (Part I Sec 3 labeling
discipline), RTH only.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

VOLUME_AVG_WINDOW_MIN = 20 * 390  # causal trailing ~20-trading-day volume baseline
HIGH_VOLUME_TERCILE = 2 / 3
TOLERANCE_FRACTION = 0.10  # "near" the level = within 10% of the prior day's own range
FORWARD_HORIZONS_MIN = [5, 10, 15]
MAE_MFE_HORIZON_MIN = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_vol_ratio(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    vol_avg = rth["volume"].rolling(VOLUME_AVG_WINDOW_MIN, min_periods=390).mean().shift(1)
    rth["vol_ratio"] = rth["volume"] / vol_avg
    return rth


def find_absorption_tests(rth: pd.DataFrame, vol_thresh: float) -> pd.DataFrame:
    """`vol_thresh` must be computed from THIS block's own vol_ratio distribution only (passed in,
    not recomputed globally) -- matches the established per-block-quantile convention used
    throughout this program's own prior screens (e.g. v21.4's own high-volume tercile), avoiding
    any cross-block leakage between dev and validation."""
    rth = rth.copy()
    prior_range = rth["prior_day_high"] - rth["prior_day_low"]
    tol = prior_range * TOLERANCE_FRACTION

    highs, lows = rth["high"].to_numpy(), rth["low"].to_numpy()
    phi, plo = rth["prior_day_high"].to_numpy(), rth["prior_day_low"].to_numpy()
    tol_arr = tol.to_numpy()
    vol_ratio = rth["vol_ratio"].to_numpy()
    dates = rth["trade_date"].to_numpy()

    tested_res_today, tested_sup_today = set(), set()
    test_dir = np.zeros(len(rth), dtype=int)  # +1 = resistance test (fade SHORT), -1 = support test (fade LONG)

    for i in range(len(rth)):
        if np.isnan(phi[i]) or np.isnan(tol_arr[i]) or np.isnan(vol_ratio[i]):
            continue
        if vol_ratio[i] < vol_thresh:
            continue
        d = dates[i]
        # Resistance test: high approaches (within tol) but does NOT reach/exceed the prior-day high.
        if (phi[i] - tol_arr[i]) <= highs[i] < phi[i] and d not in tested_res_today:
            test_dir[i] = 1
            tested_res_today.add(d)
        # Support test: low approaches (within tol) but does NOT reach/fall below the prior-day low.
        if plo[i] < lows[i] <= (plo[i] + tol_arr[i]) and d not in tested_sup_today:
            test_dir[i] = -1
            tested_sup_today.add(d)

    rth["test_dir"] = test_dir
    return rth


def compute_mae_mfe(rth: pd.DataFrame, events: pd.DataFrame) -> pd.DataFrame:
    highs, lows, closes = rth["high"], rth["low"], rth["close"]
    idx = rth.index
    n = len(idx)
    idx_pos = {ts: i for i, ts in enumerate(idx)}
    mfe_list, mae_list = [], []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + 1 >= n:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        entry_price = closes.iloc[pos]
        end_pos = min(pos + MAE_MFE_HORIZON_MIN, n - 1)
        window_high = highs.iloc[pos + 1:end_pos + 1]
        window_low = lows.iloc[pos + 1:end_pos + 1]
        if len(window_high) == 0:
            mfe_list.append(np.nan); mae_list.append(np.nan)
            continue
        fade_dir = -row["test_dir"]  # resistance test (+1) -> fade SHORT; support test (-1) -> fade LONG
        if fade_dir == 1:
            mfe = window_high.max() - entry_price
            mae = entry_price - window_low.min()
        else:
            mfe = entry_price - window_low.min()
            mae = window_high.max() - entry_price
        mfe_list.append(mfe); mae_list.append(mae)
    events = events.copy()
    events["mfe_points"] = mfe_list
    events["mae_points"] = mae_list
    return events


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    print(f"  block-own high-volume threshold (top tercile of vol_ratio): {vol_thresh:.3f}")
    block = find_absorption_tests(raw_block, vol_thresh)
    events = block[block["test_dir"] != 0].copy()
    print(f"  n absorption-test events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * (-e["test_dir"])  # fade direction
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")

    events_mae_mfe = compute_mae_mfe(rth_full, events).dropna(subset=["mfe_points", "mae_points"])
    mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"\n  MAE/MFE ({MAE_MFE_HORIZON_MIN}min, n={len(events_mae_mfe):,}): "
          f"MFE mean={mfe_mean:.3f}, MAE mean={mae_mean:.3f}, ratio={ratio:.3f}")
    favorable = ((events_mae_mfe["mfe_points"] >= 2.0) & (events_mae_mfe["mae_points"] < 1.0)).mean()
    print(f"    Illustrative check: MFE>=2pts AND MAE<1pt within {MAE_MFE_HORIZON_MIN}min: {favorable:.1%}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Last untested pre-book ACTIVE-list mechanism (Sec 25). Split-sample discipline (Part I Sec 10)")
    print("applies: only described as encouraging if both blocks show the same sign and clear significance.")


if __name__ == "__main__":
    main()
