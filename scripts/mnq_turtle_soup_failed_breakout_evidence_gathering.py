"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.150+) --
a genuinely fresh, classical, named technical setup never tested in this
program: "Turtle Soup" (Linda Bradford Raschke) -- a fade of a FAILED
breakout of the rolling 20-trading-day Donchian channel (the same
lookback window used by the original Turtle Trading system, whose own
breakout-CONTINUATION variant this program has never directly tested
either). Distinct from every already-tested level construction: prior-
day high/low (v21.3, NULL), overnight high/low (v21.6, MARGINAL),
fractal swing points (v22.13, NULL), round numbers (v22.24, NULL), POC
(v22.47, NULL) -- all of those use either a single prior session's own
level or a locally-adaptive swing point; this uses a MULTI-WEEK ROLLING
CHANNEL, a genuinely different scale and definition.

Mechanism, named loser (Part II Sec II.6): a day that intrudes beyond the
20-day channel intraday but closes back INSIDE it reflects a failed
attempt by breakout-chasing trend-followers to establish a new trend --
those traders, now trapped on the wrong side, are the named losing
counterparty as the market reverts (REVERSAL/fade account, Raschke's own
published claim). A CONTINUATION account (the failed close is transient
noise and the underlying pressure that drove the breakout attempt
resumes) is tested with equal seriousness. Per the staleness gate (Part
II Sec II.7): "Turtle Soup" is a well-known, decades-old, heavily-
publicized named pattern -- a strong prior expectation of a null or
non-replicating result applies, disclosed here before any result is
seen.

Construction: RTH-only, pure OHLC, DAILY bars. Channel = trailing
20-trading-day high/low, computed causally (shifted by 1 day so today's
own bar never informs today's own channel). A "failed breakout up" day:
today's own HIGH exceeds the channel high, but today's own CLOSE ends
back at or below the channel high (the breakout failed to hold by the
close). Failed breakout down is the mirror. Entry = fade at today's own
close; forward return over the next 1/3/5 trading days' own close-to-
close, signed onto the fade's own direction (positive = fade succeeds).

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

CHANNEL_WINDOW = 20
FORWARD_HORIZONS_DAYS = [1, 3, 5]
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
    # Causal channel: trailing 20 days EXCLUDING today (shift by 1 so today's own
    # bar can never inform today's own channel level -- no lookahead).
    daily["channel_hi"] = daily["high"].rolling(CHANNEL_WINDOW).max().shift(1)
    daily["channel_lo"] = daily["low"].rolling(CHANNEL_WINDOW).min().shift(1)

    failed_up = (daily["high"] > daily["channel_hi"]) & (daily["close"] <= daily["channel_hi"])
    failed_down = (daily["low"] < daily["channel_lo"]) & (daily["close"] >= daily["channel_lo"])
    daily["fade_dir"] = 0
    daily.loc[failed_up, "fade_dir"] = -1  # failed breakout UP -> fade SHORT
    daily.loc[failed_down, "fade_dir"] = 1  # failed breakout DOWN -> fade LONG
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))].copy()
    events = block[block["fade_dir"] != 0]
    print(f"  n failed-breakout events: {len(events):,} "
          f"({(events['fade_dir']==1).sum():,} failed-down/fade-long, "
          f"{(events['fade_dir']==-1).sum():,} failed-up/fade-short)")
    if len(events) < 20:
        print("  too few events, skipping")
        return

    log_close = np.log(block["close"])
    for h in FORWARD_HORIZONS_DAYS:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["fade_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "FADE SUCCEEDS (reversal)" if res.point_estimate > 0 else "FADE FAILS (continuation)"
        print(f"    horizon={h}d: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily(rth)
    print(f"Total failed-breakout days flagged: {(daily['fade_dir'] != 0).sum():,} / {len(daily):,} trading days")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests Linda Bradford Raschke's own classical 'Turtle Soup' failed-20-day-channel-breakout")
    print("fade -- staleness-gate expectation disclosed up front given decades of public familiarity.")


if __name__ == "__main__":
    main()
