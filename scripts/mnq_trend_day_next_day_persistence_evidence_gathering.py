"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.215+)
-- continuing the fourth-independent-directional-edge search: a fresh
CROSS-DAY application of Kaufman's Efficiency Ratio (already used
same-day for the overnight session, v22.187/200, and for morning ->
afternoon RTH continuation, v22.201/202) -- does YESTERDAY's own
full-RTH-session trend efficiency (smooth vs. choppy) predict TODAY's
own direction? Genuinely distinct from both prior ER applications (this
one crosses the overnight gap, testing day-to-day persistence rather
than an intraday relationship) and from the already-tested "late extreme
predicts next day" screen (v22.51, NULL, which used only WHICH extreme
came later, never the day's own trend smoothness).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: PERSISTENCE/TREND-DAY account -- a smooth, low-noise
full-session trend day (high ER) reflects a genuine, broadly-shared
directional shift (institutional participation, not noise), plausibly
still unfolding and continuing into the next session, with counter
-trend fade traders the losing side. EXHAUSTION account (equally
plausible) -- a smooth trend day consumes the available buying/selling
interest in one direction, leaving the next day vulnerable to a
reversal as that one-sided flow abates.

Construction: RTH-only, pure OHLC. ER(day) = |close - open| / sum(|1-min
log return|) over that day's own RTH session (bounded [0,1], Kaufman's
own standard definition, reused verbatim from the morning-ER screen).
Trend-day event = ER in the top quartile of a trailing 60-day rolling
distribution (causal, shifted -- avoids MNQ's own multi-year drift in
typical daily ER). Target = the FOLLOWING day's own full-session return,
signed onto the trend day's own net direction.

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

ER_LOOKBACK = 60
ER_QUANTILE = 0.75
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_er_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date

    rows = []
    for d, day_df in rth.groupby("trade_date"):
        day_df = day_df.sort_index()
        day_open = day_df.iloc[0]["open"]
        day_close = day_df.iloc[-1]["close"]
        net_move = day_close - day_open
        one_min_moves = day_df["close"].diff().abs().dropna()
        path_length = one_min_moves.sum()
        if path_length <= 0:
            continue
        er = abs(net_move) / path_length
        rows.append({"trade_date": pd.Timestamp(d), "day_open": day_open, "day_close": day_close,
                     "er": er, "net_dir": np.sign(net_move)})
    daily = pd.DataFrame(rows).set_index("trade_date").sort_index()

    # causal: today's own eligibility threshold uses only PRIOR days' own ER
    daily["er_threshold"] = daily["er"].shift(1).rolling(ER_LOOKBACK).quantile(ER_QUANTILE)
    daily["is_trend_day"] = daily["er"] >= daily["er_threshold"]

    daily["next_open"] = daily["day_open"].shift(-1)
    daily["next_close"] = daily["day_close"].shift(-1)
    daily["next_day_ret"] = np.log(daily["next_close"] / daily["next_open"])
    return daily.dropna(subset=["er_threshold", "next_day_ret"])


def run_block(panel: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = panel[(panel.index >= pd.Timestamp(start)) & (panel.index <= pd.Timestamp(end))]
    trend_days = block[block["is_trend_day"]]
    print(f"  n trend days: {len(trend_days):,} (of {len(block):,} total days)")

    signed = (trend_days["next_day_ret"] * trend_days["net_dir"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "PERSISTENCE (next day continues the trend day's own direction)" if res.point_estimate > 0 else "EXHAUSTION (next day reverses)"
    print(f"  next-day return signed onto trend-day direction: mean={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily Efficiency-Ratio / trend-day panel...")
    panel = build_daily_er_panel(rth)
    print(f"Total usable trading days (2020-2025): {len(panel):,}")

    run_block(panel, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(panel, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Cross-day application of Kaufman's ER -- persistence vs. exhaustion of a smooth trend day,")
    print("genuinely distinct from the same-day overnight/morning-afternoon ER applications already tested.")


if __name__ == "__main__":
    main()
