"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.84+) --
a genuinely fresh, classical candlestick construction never tested in
this program: the "Engulfing Candle" reversal pattern -- a BODY-based
2-candle pattern (the second candle's own OPEN/CLOSE body fully contains
the first candle's own body, with the two candles opposite in direction)
-- distinct from the already-tested "outside bar" (v22.27, NULL), which
is a RANGE-based construction (second bar's own HIGH/LOW fully contains
the first bar's), not a body-based one. Classical candlestick theory
(Nison, "Japanese Candlestick Charting Techniques") treats these as
different, not interchangeable, signals.

Mechanism, named loser (Part II Sec II.6): the classical reversal
account -- a bearish-to-bullish (or bullish-to-bearish) engulfing body
reflects a decisive reversal of net order-flow pressure within a single
bar, with participants still positioned in the prior bar's own direction
the losing side. Per the staleness gate (Part II Sec II.7), this is one
of the most widely-taught candlestick patterns in retail technical
analysis -- a strong prior expectation of a null or non-replicating
result applies, disclosed here before any result is seen.

Construction: RTH-only, pure OHLC. Bullish engulfing = bar(i-1) bearish
(close<open) AND bar(i) bullish (close>open) AND bar(i)'s own open <=
bar(i-1)'s own close AND bar(i)'s own close >= bar(i-1)'s own open
(body fully engulfs). Bearish engulfing = the mirror. Forward return
signed onto the engulfing bar's own implied direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
1/60 used). Split-sample discipline (Part I Sec 10) applied from the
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

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    op = df["open"].to_numpy()
    cl = df["close"].to_numpy()
    n = len(df)

    direction = np.zeros(n, dtype=int)
    for i in range(1, n):
        prior_bearish = cl[i - 1] < op[i - 1]
        prior_bullish = cl[i - 1] > op[i - 1]
        cur_bullish = cl[i] > op[i]
        cur_bearish = cl[i] < op[i]
        if prior_bearish and cur_bullish and op[i] <= cl[i - 1] and cl[i] >= op[i - 1]:
            direction[i] = 1  # bullish engulfing
        elif prior_bullish and cur_bearish and op[i] >= cl[i - 1] and cl[i] <= op[i - 1]:
            direction[i] = -1  # bearish engulfing

    df["engulf_dir"] = direction
    return df


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = df[(df.index >= pd.Timestamp(start, tz=df.index.tz)) & (df.index <= pd.Timestamp(end, tz=df.index.tz))]
    marked = build_signal(block)
    events = marked[marked["engulf_dir"] != 0].copy()
    print(f"  n engulfing events: {len(events):,} ({(events['engulf_dir']==1).sum():,} bullish, {(events['engulf_dir']==-1).sum():,} bearish)")

    log_close = np.log(marked["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["engulf_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION (confirms engulfing direction)" if res.point_estimate > 0 else "REVERSAL (fades engulfing direction)"
        print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the classical body-based 'Engulfing Candle' pattern -- distinct from the already-tested")
    print("range-based outside bar (v22.27, NULL). Staleness-gate expectation disclosed up front.")


if __name__ == "__main__":
    main()
