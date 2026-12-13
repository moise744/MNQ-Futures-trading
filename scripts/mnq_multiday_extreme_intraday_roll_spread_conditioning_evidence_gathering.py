"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.330+)
-- Track B, resuming genuine mechanism-inventory hunting after the
"reference-level activity-regime" filter recipe was found exhausted as a
general lever (0/4 transfer this segment, v22.327-330).

Conditions the intraday-only-hold multi-day-extreme-move reversal
candidate (v22.236-237, MARGINAL: real, cost-surviving, CPCV-clean edge,
statistically underpowered at ~150 events/block) on a DAILY-resolution
Roll (1984) implied illiquidity estimator computed on the trigger's own
formation window -- genuinely distinct from the already-tried accompanying
-volume conditioning on this exact candidate (v22.327, NULL for
discrimination) and from the multi-day-HOLD sibling's own volume
conditioning (v22.133-135). Roll's estimator (already validated on this
program as an intraday magnitude classifier, v22.290-291, 6/6-year
replication on both instruments) has never been applied at DAILY
resolution, nor as a conditioning variable on any directional candidate.

Mechanism, named loser (Part II Sec II.6), both tested equally:
HIGH-illiquidity account -- a 3-day extreme move occurring in a genuinely
illiquid trading environment (wide effective bid-ask bounce, thin
two-sided participation) is more likely a mechanical dislocation/
overshoot, favoring a STRONGER reversal once liquidity normalizes.
LOW-illiquidity account -- a 3-day extreme move occurring in an
efficient, well-supported environment reflects a genuine, still-
unfolding shift in consensus value, favoring a WEAKER reversal (or
outright continuation).

Construction: daily Roll spread = 2*sqrt(max(0,-Cov(dClose_t,
dClose_{t-1}))) over a trailing 20-trading-day window of daily RTH
closes, computed strictly using days available as of the trigger day's
own close (shift(1), no lookahead), terciled within each block. Reuses
the frozen multi-day-extreme trigger/panel construction verbatim (v22.236).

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
from mnq_multiday_extreme_intraday_reversal_evidence_gathering import build_daily_panel

ROLL_WINDOW_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_daily_roll_spread(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.copy()
    dClose = daily["rth_close"].diff()
    dClose_prior = dClose.shift(1)
    cov = dClose.rolling(ROLL_WINDOW_DAYS, min_periods=ROLL_WINDOW_DAYS).cov(dClose_prior)
    # shift(1) so today's own trigger day only ever uses covariance information
    # available as of YESTERDAY's own close -- strictly no lookahead into the
    # trigger day itself, matching the trigger_z construction's own convention.
    daily["roll_spread"] = 2 * np.sqrt(np.clip(-cov.shift(1), 0, None))
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))].dropna(subset=["roll_spread"])
    lo = block["trigger_z"].quantile(0.10)
    hi = block["trigger_z"].quantile(0.90)
    extreme = block[(block["trigger_z"] <= lo) | (block["trigger_z"] >= hi)].copy()
    print(f"  n extreme-trigger days: {len(extreme):,} (of {len(block):,} total)")
    if len(extreme) < 20:
        print("  too few events, skipping")
        return

    spread_lo = extreme["roll_spread"].quantile(1 / 3)
    spread_hi = extreme["roll_spread"].quantile(2 / 3)

    for name, mask in [("LOW illiquidity (efficient move)", extreme["roll_spread"] <= spread_lo),
                        ("MID illiquidity", (extreme["roll_spread"] > spread_lo) & (extreme["roll_spread"] < spread_hi)),
                        ("HIGH illiquidity (dislocation)", extreme["roll_spread"] >= spread_hi)]:
        sub = extreme.loc[mask]
        print(f"  -- {name} (n={len(sub):,}) --")
        signed_rev = (sub["today_ret"] * np.sign(sub["trigger_z"]) * -1).tolist()
        if len(signed_rev) < 10:
            print("    too few obs, skipping")
            continue
        res = block_bootstrap_mean(signed_rev, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    REVERSAL: n={len(signed_rev):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building multi-day-extreme-trigger panel and daily Roll-implied-spread series...")
    daily = build_daily_panel(rth)
    daily = add_daily_roll_spread(daily)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Daily-resolution Roll-implied illiquidity, applied for the first time as a conditioning")
    print("variable on a directional candidate's own trigger-day formation window.")


if __name__ == "__main__":
    main()
