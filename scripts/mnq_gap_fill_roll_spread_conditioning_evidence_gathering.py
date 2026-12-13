"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.334+)
-- Track B, a fourth application of the intraday Roll-spread illiquidity
estimator (v22.290-291), this time conditioning the already-established
overnight RTH-to-RTH gap-fill tendency (v22.26/43, MARGINAL) -- genuinely
distinct from the two conditioning variables already tried on this exact
candidate (overnight efficiency, v22.187/200, NULL; gap magnitude,
v22.123, NULL).

Uses the PRIOR trading day's own final valid intraday Roll-spread reading
(the last ~20-bar illiquidity estimate available before that session
closed) as a proxy for how liquid the market context was as today's own
gap formed -- since Roll's estimator requires a ~20-bar within-day
warm-up window, it is not available AT the open bar itself, so the most
recent genuinely causal reading (known well before today's open) is the
prior day's own closing value.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH prior-close-illiquidity account -- a gap forming after
a session that closed in a genuinely thin, wide-effective-spread
environment is more likely a mechanical, less information-laden jump,
favoring a STRONGER fill. LOW prior-close-illiquidity account -- a gap
forming after an efficient, liquid close more likely reflects genuine
overnight information, favoring a WEAKER fill (or gap-and-go).

Construction: reuses the frozen overnight-gap event population verbatim
(v22.26: build_daily_gaps); reuses the already-validated intraday
Roll-spread bar-level construction verbatim, taking each day's own LAST
valid reading as that day's own closing illiquidity value, terciled
within each block.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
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
from mnq_overnight_gap_fill_evidence_gathering import build_daily_gaps
from mnq_swing_break_roll_spread_conditioning_evidence_gathering import add_roll_spread

FORWARD_HORIZONS_MIN = [5, 10, 15, 30, 60]
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_prior_close_illiquidity(daily: pd.DataFrame, rth_with_spread: pd.DataFrame) -> pd.DataFrame:
    rth_with_spread = rth_with_spread.copy()
    rth_with_spread["trade_date"] = rth_with_spread.index.date
    last_valid = rth_with_spread.dropna(subset=["roll_spread"]).groupby("trade_date")["roll_spread"].last()
    daily = daily.copy()
    # prior day's own last valid intraday Roll-spread reading -- strictly known before today's open
    daily["prior_close_illiq"] = pd.Series(last_valid).reindex(daily.index).shift(1)
    return daily


def run_block(daily: pd.DataFrame, rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start).date()) & (daily.index <= pd.Timestamp(end).date())]
    events = block[(block["gap_direction"] != 0) & block["prior_close_illiq"].notna()].copy()
    print(f"  n gap days: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    lo = events["prior_close_illiq"].quantile(1 / 3)
    hi = events["prior_close_illiq"].quantile(2 / 3)

    log_price = np.log(rth_full["close"])
    for name, mask in [("LOW prior-close illiquidity (efficient)", events["prior_close_illiq"] <= lo),
                        ("MID prior-close illiquidity", (events["prior_close_illiq"] > lo) & (events["prior_close_illiq"] < hi)),
                        ("HIGH prior-close illiquidity (thin)", events["prior_close_illiq"] >= hi)]:
        sub = events.loc[mask]
        print(f"  -- {name} (n={len(sub):,}) --")
        for h in FORWARD_HORIZONS_MIN:
            fwd_rets = []
            for d, row in sub.iterrows():
                open_ts = row["open_ts"]
                target_ts = open_ts + pd.Timedelta(minutes=h)
                future_slice = log_price.loc[log_price.index.date == d]
                future_slice = future_slice[future_slice.index >= target_ts]
                if future_slice.empty:
                    continue
                fwd_ret = future_slice.iloc[0] - np.log(row["rth_open"])
                fwd_rets.append(fwd_ret * row["gap_direction"])
            if len(fwd_rets) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            res = block_bootstrap_mean(fwd_rets, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "GAP-FILL" if res.point_estimate < 0 else "GAP-AND-GO"
            print(f"    horizon={h}m: n={len(fwd_rets):,}, mean={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building gap-fill event population and intraday Roll-spread series...")
    daily = build_daily_gaps(rth)
    rth_spread = add_roll_spread(rth)
    daily = add_prior_close_illiquidity(daily, rth_spread)

    run_block(daily, rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Prior-day closing Roll-implied illiquidity, applied for the first time as a conditioning")
    print("variable on the overnight gap-fill candidate.")


if __name__ == "__main__":
    main()
