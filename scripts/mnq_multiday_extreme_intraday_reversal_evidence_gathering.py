"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.235+)
-- Track B, third candidate: an INTRADAY-COMPATIBLE adaptation of this
program's own single largest-gross-magnitude finding, the multi-day
extreme-move reversal (v22.128-135, MARGINAL, HIGH-volume-conditioned,
CPCV-clean, but ultimately closed as impractical because the mechanism's
own construction REQUIRED a multi-day hold, which is explicitly outside
Track B's own intraday-compatible constraint).

The adaptation: use the identical multi-day-extreme TRIGGER (a 3-day
cumulative return, z-scored against its own trailing 60-day distribution,
observable as of the overnight close/pre-open, i.e. BEFORE today's own
RTH session begins) as a pre-market signal, but hold the resulting
reversal bet ONLY for today's own RTH session (enter at the open, exit
at the close) -- fully intraday, no overnight exposure whatsoever,
unlike the original multi-day-hold version. This keeps the "genuinely
large trigger magnitude" property that made the original construction
economically interesting while respecting Track B's own intraday
-compatibility requirement.

Mechanism, named loser (Part II Sec II.6), both tested equally: REVERSAL
account -- an extreme 3-day cumulative move (capitulation/euphoria)
reflects an overshoot that begins correcting once fresh RTH-session
liquidity and participation arrive, even if the correction is not fully
complete within one session. CONTINUATION account -- a genuine 3-day
extreme move reflects a still-unfolding trend that continues into and
through the next RTH session.

Construction: daily-resolution trigger (3-day cumulative return,
z-scored vs. a trailing 60-day rolling std, extreme decile), computed
using data available AT THE PRIOR DAY'S OWN CLOSE (fully causal, no
lookahead into the trading day itself) -- entry at today's own RTH open,
exit at today's own RTH close, direction = NEGATIVE of the trigger's own
sign (reversal) tested as the primary account, CONTINUATION (positive
sign) reported alongside for completeness.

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

ZSCORE_WINDOW_DAYS = 60
EXTREME_DECILE = 0.10
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()

    daily["daily_ret"] = np.log(daily["rth_close"] / daily["rth_open"])
    # 3-day cumulative return AS OF YESTERDAY's own close (shift(1) makes it strictly prior-day
    # information, so today's own trigger never uses today's own RTH session data)
    cum3 = daily["daily_ret"].rolling(3).sum()
    trailing_std = cum3.shift(1).rolling(ZSCORE_WINDOW_DAYS, min_periods=ZSCORE_WINDOW_DAYS).std()
    trailing_mean = cum3.shift(1).rolling(ZSCORE_WINDOW_DAYS, min_periods=ZSCORE_WINDOW_DAYS).mean()
    daily["trigger_z"] = (cum3.shift(1) - trailing_mean) / trailing_std

    daily["today_ret"] = daily["daily_ret"]  # today's own RTH open-to-close return (the target)
    return daily.dropna(subset=["trigger_z", "today_ret"])


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    lo = block["trigger_z"].quantile(EXTREME_DECILE)
    hi = block["trigger_z"].quantile(1 - EXTREME_DECILE)
    extreme = block[(block["trigger_z"] <= lo) | (block["trigger_z"] >= hi)].copy()
    print(f"  n extreme-trigger days: {len(extreme):,} (of {len(block):,} total)")

    for name, sign in [("REVERSAL (bet against the 3-day trigger)", -1), ("CONTINUATION (bet with the trigger)", 1)]:
        signed = (extreme["today_ret"] * np.sign(extreme["trigger_z"]) * sign).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    {name}: mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")

    mean_abs_trigger_move = (extreme["trigger_z"].abs() * block["today_ret"].std()).mean()  # rough context
    print(f"  Mean |today's own RTH return| among extreme-trigger days: {extreme['today_ret'].abs().mean():.6f} "
          f"(vs. {block['today_ret'].abs().mean():.6f} across all days this block) -- magnitude context")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building multi-day-extreme-trigger / intraday-only-hold panel...")
    daily = build_daily_panel(rth)
    print(f"Total usable trading days (2020-2025): {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Intraday-only adaptation of the multi-day-extreme trigger -- retains the large-magnitude")
    print("pre-market signal while respecting Track B's own intraday-compatibility constraint.")


if __name__ == "__main__":
    main()
