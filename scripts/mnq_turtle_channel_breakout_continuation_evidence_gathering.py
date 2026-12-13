"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.151+) --
the natural complementary test to the just-closed "Turtle Soup" FAILED-
breakout fade (v22.151, NULL): the original Turtle Trading System's own
actual signal -- a breakout of the rolling 20-trading-day Donchian
channel that HOLDS (closes beyond the channel, not back inside it),
traded for CONTINUATION. Reuses the identical channel construction;
only the event definition and predicted direction differ.

Mechanism, named loser (Part II Sec II.6): a close beyond the 20-day
channel reflects a genuine breakout that trend-followers (the original
Turtle system's own live audience for decades) buy into, and shorter-
term mean-reversion traders who fade it early are the named losing
counterparty if the move continues (CONTINUATION account). A REVERSAL
account (the breakout is itself an overextension, exactly what v22.151
already found failed breakouts tend to NOT show) is tested with equal
seriousness. Staleness-gate expectation disclosed up front -- this may
be the single most famous systematic trading signal in existence.

Construction: RTH-only, pure OHLC, DAILY bars. Channel = trailing
20-trading-day high/low, shifted 1 day (causal, no lookahead). A
breakout-up day: today's own CLOSE exceeds the channel high (a HELD
breakout, the complement of v22.151's own failed-breakout definition).
Breakout-down is the mirror. Entry at today's own close; forward return
over the next 1/3/5/10 trading days signed onto the breakout's own
direction (positive = continuation).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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
from mnq_turtle_soup_failed_breakout_evidence_gathering import CHANNEL_WINDOW

FORWARD_HORIZONS_DAYS = [1, 3, 5, 10]
BLOCK_SIZE = 15
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(
        high=("high", "max"), low=("low", "min"), close=("close", "last")
    )
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["channel_hi"] = daily["high"].rolling(CHANNEL_WINDOW).max().shift(1)
    daily["channel_lo"] = daily["low"].rolling(CHANNEL_WINDOW).min().shift(1)

    held_up = daily["close"] > daily["channel_hi"]
    held_down = daily["close"] < daily["channel_lo"]
    daily["break_dir"] = 0
    daily.loc[held_up, "break_dir"] = 1
    daily.loc[held_down, "break_dir"] = -1
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))].copy()
    events = block[block["break_dir"] != 0]
    print(f"  n held-breakout events: {len(events):,} "
          f"({(events['break_dir']==1).sum():,} up, {(events['break_dir']==-1).sum():,} down)")
    if len(events) < 20:
        print("  too few events, skipping")
        return

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_DAYS:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["break_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"    horizon={h}d: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily(rth)
    print(f"Total held-breakout days flagged: {(daily['break_dir'] != 0).sum():,} / {len(daily):,} trading days")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the original Turtle Trading System's own actual signal (a HELD 20-day channel")
    print("breakout, continuation) -- the complementary test to v22.151's own failed-breakout fade.")


if __name__ == "__main__":
    main()
