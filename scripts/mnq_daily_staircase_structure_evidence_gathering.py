"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.362+)
-- Track B, a twentieth fresh BASE mechanism this segment: a daily-
resolution "staircase" market-structure pattern -- three consecutive
RTH trading days each setting a STRICTLY HIGHER high AND a strictly
higher low than the prior day (a classic discretionary uptrend
structure), or the mirror (strictly lower highs and lows) -- genuinely
distinct from the already-tested intraday fractal swing-point structure
(v19.6, MARGINAL, a bar-level K=3 confirmation, not a daily-bar
sequence), the daily close-based streak (v22.137, NULL, tests only the
CLOSE's own direction, not the full high/low structure), and the
2-day combined level (v22.355, NULL, a static range, not a directional
staircase).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account (three consecutive days of genuine
higher-highs/higher-lows structure reflects a real, still-developing
trend with fresh participants likely to keep joining) vs. REVERSAL/
EXHAUSTION account (staleness gate, Part II Sec II.7) -- a classic,
widely-taught "3 up days = overextended" discretionary belief; the
structure itself may represent a crowded, well-recognized trend ripe
for a pullback.

Construction: daily resolution (RTH full-session bars). Staircase-up
event = day t's own high > day (t-1)'s own high > day (t-2)'s own high
AND day t's own low > day (t-1)'s own low > day (t-2)'s own low (three
consecutive days, all strictly increasing on both extremes); staircase-
down is the mirror. Forward return = the FOLLOWING trading day's own
full RTH-session return (open to close), signed onto the staircase's
own implied direction. Block-bootstrap significance with block_size=5.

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

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    daily = rth.groupby(rth.index.date).agg(
        open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last")
    )
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["session_ret"] = np.log(daily["close"]) - np.log(daily["open"])

    h, l = daily["high"], daily["low"]
    up = (h > h.shift(1)) & (h.shift(1) > h.shift(2)) & (l > l.shift(1)) & (l.shift(1) > l.shift(2))
    down = (h < h.shift(1)) & (h.shift(1) < h.shift(2)) & (l < l.shift(1)) & (l.shift(1) < l.shift(2))

    daily["direction"] = np.where(up, 1, np.where(down, -1, 0))
    # forward return = the NEXT day's own full-session return (fully causal: the staircase
    # is complete as of day t's own close, and the target is day (t+1)'s own session)
    daily["fwd_next_day_ret"] = daily["session_ret"].shift(-1)
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    events = block[(block["direction"] != 0)].dropna(subset=["fwd_next_day_ret"])
    n_up = int((events["direction"] == 1).sum())
    n_down = int((events["direction"] == -1).sum())
    print(f"  n staircase-up: {n_up:,}  n staircase-down: {n_down:,}  total: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with staircase direction)", 1), ("REVERSAL (against it)", -1)]:
        signed = (events["fwd_next_day_ret"] * events["direction"] * sign).to_numpy()
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  -- {name} --  mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sigflag}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily staircase (3-day higher-highs/higher-lows) signal...")
    daily = build_daily(rth)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A 3-day staircase (strictly higher highs AND higher lows, or the mirror) -- never before")
    print("tested in this program -- distinct from intraday swing points and close-only streaks.")


if __name__ == "__main__":
    main()
