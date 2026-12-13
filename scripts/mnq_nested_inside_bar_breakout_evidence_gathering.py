"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.340+)
-- Track B, a fifth fresh BASE mechanism this session: a "triple nested
inside bar" -- 3 consecutive 1-minute bars, each one fully contained
within the immediately preceding bar's own high-low range -- a deeper
compression than the already-tested single inside bar (v19.24, NULL) and
a genuinely different construction from NR7 (v22.83/84, NULL, a daily-
resolution "narrowest of 7 days" measure, not a nested-containment one).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION/COMPRESSION-RELEASE account -- three
successive bars of shrinking (nested) range reflect a genuine, tightening
consolidation building energy for a decisive move once it finally
breaks, in the direction of the eventual break; participants faded
against the resolution of a well-defined, deep compression are the
losing counterparty. REVERSAL/FALSE-BREAKOUT account -- a nested triple
nested consolidation this tight is itself a sign of indecision/thin
participation, and the eventual breakout is more likely an initial false
move that quickly reverses once genuine two-sided interest returns;
breakout-chasers are the losing counterparty.

Construction: RTH-only, pure OHLC. A nested-triple-inside event is
identified when bar i-2 is inside bar i-3, bar i-1 is inside bar i-2, AND
bar i is inside bar i-1 (three consecutive strict containments, all
within the same trading day). The breakout event fires at the first
subsequent bar whose own close moves beyond the innermost (bar i's own)
high or low -- fully causal, no forward lookahead. Forward return signed
onto CONTINUATION (with the breakout's own direction) and REVERSAL
(against it).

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

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    dates = rth["trade_date"].to_numpy()
    high = rth["high"].to_numpy()
    low = rth["low"].to_numpy()
    close = rth["close"].to_numpy()
    n = len(rth)

    is_inside = np.zeros(n, dtype=bool)
    for i in range(1, n):
        if dates[i] != dates[i - 1]:
            continue
        if high[i] < high[i - 1] and low[i] > low[i - 1]:
            is_inside[i] = True

    triple_inside_end = np.zeros(n, dtype=bool)
    for i in range(3, n):
        if dates[i] != dates[i - 3]:
            continue
        if is_inside[i - 2] and is_inside[i - 1] and is_inside[i]:
            triple_inside_end[i] = True

    break_dir = np.zeros(n, dtype=int)
    break_fire = np.zeros(n, dtype=bool)
    compress_idx = np.where(triple_inside_end)[0]
    for i in compress_idx:
        hi = high[i]
        lo = low[i]
        day = dates[i]
        for j in range(i + 1, n):
            if dates[j] != day:
                break
            if close[j] > hi:
                break_fire[j] = True
                break_dir[j] = 1
                break
            if close[j] < lo:
                break_fire[j] = True
                break_dir[j] = -1
                break

    rth["break_fire"] = break_fire
    rth["break_dir_out"] = break_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["break_fire"] & (df["break_dir_out"] != 0)]
    print(f"  n nested-triple-inside-bar breakout events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with breakout direction)", 1), ("REVERSAL (against breakout direction)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["break_dir_out"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building nested-triple-inside-bar breakout signal...")
    sig = build_signal(rth)
    n_events = int((sig["break_fire"] & (sig["break_dir_out"] != 0)).sum())
    print(f"Total breakout events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A deeper 3-bar nested compression than the already-tested single inside bar (v19.24) --")
    print("a genuinely different, stricter containment condition, never before tested.")


if __name__ == "__main__":
    main()
