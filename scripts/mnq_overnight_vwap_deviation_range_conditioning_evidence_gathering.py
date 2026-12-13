"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.327+)
-- continuing the systematic application of the "reference-level
activity-regime" filter recipe (v22.206-210) to a MARGINAL directional
candidate that never received it: the overnight-VWAP-deviation reversion
candidate (v22.49/50 -- one of this program's own most thoroughly
sign-consistent non-two-gate-passing MNQ candidates: 10/10 pooled cells,
9/9 parameter-grid cells, 5/6 individual years, all reversion-signed,
zero sign flips anywhere).

The conditioning variable is the OVERNIGHT SESSION's OWN RANGE -- the
exact reference window the deviation is itself measured against,
already independently validated as a genuine magnitude classifier
(v22.185, forward RTH realized volatility, two-gate, 6/6-year
replication). This is precisely the recipe that already sharpened BOTH
frozen candidates (MNQ_CAA1's own LOW-overnight-range filter, v22.206-
207; XAUUSD_ARLB1's own NARROW-Asian-range filter, v22.208-209) --
applied here for the first time to a candidate outside that pair.

Mechanism, both tested with equal seriousness: NARROW-range account --
a large VWAP deviation on a QUIET overnight session more likely reflects
a thin-liquidity/stale-quote artifact rather than genuine price
discovery, and should revert MORE cleanly once RTH liquidity arrives.
WIDE-range account -- a large deviation on an already-volatile overnight
session reflects genuine, still-unresolved price discovery, and the
reversion pull should be STRONGER (not weaker) as RTH liquidity corrects
a real overshoot.

Construction: reuses the frozen overnight-VWAP-deviation event
population verbatim (20-day trailing z-score, extreme decile, 60-minute
horizon -- the candidate's own strongest, most-replicated horizon per
v22.49/50); adds the overnight session's own raw range (v22.185's own
`build_daily_overnight_range`), terciled within each block separately
(the established within-block-tercile convention used throughout this
program's own Discovery-phase conditioning screens).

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
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range
from mnq_overnight_vwap_deviation_evidence_gathering import compute_overnight_vwap, ZSCORE_TRAILING_DAYS

HORIZON_MIN = 60  # the candidate's own strongest, most-replicated horizon (v22.49/50)
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(daily_open: pd.DataFrame, rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily_open[(daily_open.index >= pd.Timestamp(start).date()) & (daily_open.index <= pd.Timestamp(end).date())]
    extreme_lo = block["dev_z"].quantile(0.10)
    extreme_hi = block["dev_z"].quantile(0.90)
    events = block[(block["dev_z"] <= extreme_lo) | (block["dev_z"] >= extreme_hi)].copy()
    events["direction"] = np.where(events["dev_z"] >= extreme_hi, 1, -1)
    print(f"  n extreme overnight-VWAP-deviation events: {len(events):,}")

    rng_lo = events["overnight_range"].quantile(1 / 3)
    rng_hi = events["overnight_range"].quantile(2 / 3)

    log_price = np.log(rth["close"])
    idx = rth.index
    idx_dates = idx.date

    for name, mask in [("NARROW range", events["overnight_range"] <= rng_lo),
                        ("MID range", (events["overnight_range"] > rng_lo) & (events["overnight_range"] < rng_hi)),
                        ("WIDE range", events["overnight_range"] >= rng_hi)]:
        sub = events.loc[mask]
        fwd_rets = []
        for d, row in sub.iterrows():
            target_ts = row["open_ts"] + pd.Timedelta(minutes=HORIZON_MIN)
            pos = idx.searchsorted(target_ts)
            if pos >= len(idx) or idx_dates[pos] != d:
                continue
            fwd_ret = log_price.iloc[pos] - np.log(row["rth_open"])
            fwd_rets.append(fwd_ret * row["direction"])
        if len(fwd_rets) < 15:
            print(f"  {name}: n={len(fwd_rets)} (too few, skipped)")
            continue
        res = block_bootstrap_mean(fwd_rets, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "REVERSION" if res.point_estimate < 0 else "CONTINUATION"
        print(f"  {name}: n={len(fwd_rets)}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date

    print("Computing overnight-session VWAP + overnight range per trading day...")
    overnight_vwap = compute_overnight_vwap(full)
    overnight_rng = build_daily_overnight_range(full, rth)

    daily_open = rth.groupby("trade_date").agg(rth_open=("open", "first"), open_ts=("open", lambda s: s.index[0]))
    daily_open["overnight_vwap"] = daily_open.index.map(overnight_vwap)
    daily_open["overnight_range"] = daily_open.index.map(lambda d: overnight_rng["overnight_range"].get(pd.Timestamp(d), np.nan))
    daily_open = daily_open.dropna(subset=["overnight_vwap", "overnight_range"])
    daily_open["dev_points"] = daily_open["rth_open"] - daily_open["overnight_vwap"]

    trailing_std = daily_open["dev_points"].rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).std().shift(1)
    daily_open["dev_z"] = daily_open["dev_points"] / trailing_std
    daily_open = daily_open.dropna(subset=["dev_z"])

    run_block(daily_open, rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily_open, rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Applies the proven reference-level activity-regime filter recipe (overnight range) to the")
    print("overnight-VWAP-deviation reversion candidate for the first time. Both regime accounts tested.")


if __name__ == "__main__":
    main()
