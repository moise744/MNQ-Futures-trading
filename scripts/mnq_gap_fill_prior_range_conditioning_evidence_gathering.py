"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.366+)
-- Track B, a fresh cross-day range/gap combination: conditions the
already-tested overnight gap-fill candidate (v22.26/43, MARGINAL) on
whether YESTERDAY's own RTH session range was COMPRESSED or EXPANDED
relative to its own trailing average -- genuinely distinct from every
prior gap-fill conditioning variable already tried on this candidate
(overnight efficiency v22.187/200, NULL; gap magnitude v22.123, NULL;
overnight illiquidity v22.296, NULL) -- none of which used YESTERDAY's
own realized range LEVEL as the conditioning variable.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: COMPRESSED-yesterday account -- a narrow, quiet prior day
suggests today's own gap formed on comparatively thin information flow,
more likely to be a stale/less-meaningful move that FILLS (reversion).
EXPANDED-yesterday account -- an active, wide-range prior day suggests
genuine ongoing information flow, making today's own gap more likely to
reflect real news that does NOT fill (continuation/gap-and-go).

Construction: RTH-only, pure OHLC. Reuses the overnight-gap construction
from v22.26/43 verbatim (today's RTH open minus yesterday's RTH close).
day_range = yesterday's own RTH high-low range; trailing_avg_range =
causal trailing 20-day average range (shifted one day); range_ratio =
day_range / trailing_avg_range, terciled within each block. Forward
return signed onto the gap's own direction, 5/10/15-minute horizons.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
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

FORWARD_HORIZONS_MIN = [5, 10, 15]
AVG_RANGE_WINDOW_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_gaps(rth: pd.DataFrame) -> pd.DataFrame:
    daily = rth.groupby(rth.index.date).agg(
        open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last")
    )
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["gap"] = np.log(daily["open"]) - np.log(daily["close"].shift(1))
    daily["day_range"] = daily["high"] - daily["low"]
    daily["trailing_avg_range"] = daily["day_range"].rolling(AVG_RANGE_WINDOW_DAYS, min_periods=AVG_RANGE_WINDOW_DAYS).mean().shift(1)
    daily["prior_range_ratio"] = daily["day_range"].shift(1) / daily["trailing_avg_range"]
    return daily


def get_forward_returns(rth: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    log_price = np.log(rth["close"])
    dates_arr = rth.index.date
    daily = daily.copy()
    for h in FORWARD_HORIZONS_MIN:
        col_vals = []
        for d in daily.index:
            day_open_idx = np.searchsorted(dates_arr, d.date())
            if day_open_idx >= len(rth):
                col_vals.append(np.nan)
                continue
            target_idx = day_open_idx + h
            if target_idx >= len(rth) or dates_arr[target_idx] != d.date():
                col_vals.append(np.nan)
                continue
            col_vals.append(log_price.iloc[target_idx] - log_price.iloc[day_open_idx])
        daily[f"fwd_ret_{h}m"] = col_vals
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block = block.dropna(subset=["gap", "prior_range_ratio"])
    block = block[block["gap"] != 0]
    if len(block) < 30:
        print("  too few obs, skipping")
        return
    terciles = pd.qcut(block["prior_range_ratio"], 3, labels=["COMPRESSED", "MID", "EXPANDED"])
    block = block.assign(tercile=terciles)
    gap_dir = np.sign(block["gap"])

    for tname in ["COMPRESSED", "MID", "EXPANDED"]:
        sub_mask = block["tercile"] == tname
        sub = block[sub_mask]
        sub_dir = gap_dir[sub_mask]
        print(f"  -- {tname} (n={len(sub):,}) --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            valid = sub[col].notna()
            if valid.sum() < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            for name, sign in [("FILL/reversion", -1), ("gap-and-go/continuation", 1)]:
                signed = (sub.loc[valid, col] * sub_dir[valid] * sign).to_numpy()
                res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
                sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
                print(f"    {h}m {name}: n={len(signed):,} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sigflag}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily gaps and prior-day-range conditioning...")
    daily = build_daily_gaps(rth)
    daily = get_forward_returns(rth, daily)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Overnight gap-fill (v22.26, MARGINAL), conditioned on yesterday's own realized-range")
    print("level (compressed vs expanded) -- a genuinely new cross-day range/gap combination.")


if __name__ == "__main__":
    main()
