"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.377+)
-- Track B, a genuinely fresh BASE mechanism: the RTH session's own
REALIZED RETURN SKEWNESS (the statistical shape of that day's own
1-minute log-return distribution) predicting the FOLLOWING day's own
direction.

Distinct from every prior skewness-related construction this program has
run: v19.23 used trailing 20-DAY realized skewness of DAILY returns as a
REGIME-CONDITIONING variable on an already-existing extreme-move
candidate (NULL for the crash-character hypothesis, contradicted); this
screen instead computes a genuinely different quantity -- the
WITHIN-DAY skewness of 1-minute returns for a SINGLE session -- and
tests it directly as a standalone next-day directional predictor, never
attempted before. Also distinct from v22.377's own just-closed
volume-profile skew (a PRICE-LOCATION-of-volume measure, not a
statistical shape of the RETURN distribution itself).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: NEGATIVE-skew day (a session dominated by generally calm/
up-trending 1-minute bars punctuated by a few sharp down-moves, the
classic "up the escalator, down the elevator" shape) -- CONTINUATION
account: the sharp down-moves reflect genuine, still-unfolding informed
selling that continues into the next session; REVERSAL account: the
sharp moves were a one-off liquidity shock/overreaction that the market
promptly corrects. The mirror (POSITIVE-skew day) is tested identically.

Construction: RTH-only, pure OHLC (no volume needed -- a genuinely
OHLC-only construction, distinct from the volume-dependent screens this
segment has mostly favored). For each trading day, compute the sample
skewness of that day's own 1-minute log returns; top/bottom decile
defines the event; forward return = the FOLLOWING trading day's own
full RTH-session return, signed onto the skew's own implied direction
for both accounts.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1 entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy.stats import skew

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_daily_skewness(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["log_ret"] = np.log(rth["close"]).diff()
    rth.loc[rth.groupby("trade_date")["log_ret"].head(1).index, "log_ret"] = np.nan  # drop day-boundary jump

    grp = rth.groupby("trade_date")
    daily = grp.agg(day_open=("open", "first"), day_close=("close", "last"))
    skewness = grp["log_ret"].apply(lambda s: skew(s.dropna().to_numpy()) if s.dropna().shape[0] > 30 else np.nan)
    daily["skewness"] = skewness
    daily["day_ret"] = np.log(daily["day_close"]) - np.log(daily["day_open"])
    return daily.dropna(subset=["skewness"])


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    dates_sorted = sorted(daily.index)
    next_ret_map = {dates_sorted[i - 1]: daily.loc[dates_sorted[i], "day_ret"] for i in range(1, len(dates_sorted))}
    daily = daily.copy()
    daily["next_day_ret"] = pd.Series(next_ret_map)
    valid = daily.dropna(subset=["next_day_ret"])

    hi_thresh = valid["skewness"].quantile(0.9)
    lo_thresh = valid["skewness"].quantile(0.1)
    pos_skew = valid[valid["skewness"] >= hi_thresh]
    neg_skew = valid[valid["skewness"] <= lo_thresh]

    print(f"  n POSITIVE-skew days: {len(pos_skew):,}")
    print(f"  n NEGATIVE-skew days: {len(neg_skew):,}")

    for name, sub, event_dir in [("POSITIVE-skew day", pos_skew, 1.0), ("NEGATIVE-skew day", neg_skew, -1.0)]:
        if len(sub) < 20:
            print(f"  {name}: too few events, skipping")
            continue
        print(f"  -- {name} --")
        for account_name, sign_mult in [("CONTINUATION", 1.0), ("REVERSAL", -1.0)]:
            signed = (sub["next_day_ret"] * event_dir * sign_mult).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    {account_name}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = rth.copy()
    rth["trade_date"] = rth.index.date

    print("Computing daily within-day return skewness...")
    daily = compute_daily_skewness(rth)
    daily.index = pd.to_datetime(list(daily.index))
    print(f"Total trading days: {len(daily):,}")

    dev = daily[(daily.index >= DEV_START) & (daily.index <= DEV_END)]
    val = daily[(daily.index >= VAL_START) & (daily.index <= VAL_END)]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Within-day realized return skewness (statistical shape, not volume-location) as a")
    print("standalone next-day directional predictor -- never tested this way in this program before.")


if __name__ == "__main__":
    main()
