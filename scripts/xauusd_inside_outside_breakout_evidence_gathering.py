"""XAU/USD track (RESEARCH_RULES.md v22.351+) -- the "Inside-Outside" (ioi) 3-bar
contraction-then-expansion sequence just tested on MNQ (v22.351,
MARGINAL, decisively favoring REVERSAL in development) -- applied fresh
to XAU/USD. Built and parameterized independently per Part I Sec 2/22's
own cross-asset-independence requirement, no assumption the MNQ result
transfers.

Mechanism, named loser, both tested equally -- identical framing to the
MNQ screen: CONTINUATION/BREAKOUT account (the expansion reflects
resting liquidity built up during the contraction being consumed
decisively, likely to continue) vs. REVERSAL/TRAP account (the sudden
expansion overshoots on thin liquidity, mean-reverting once genuine
two-sided interest reasserts).

Construction: NY-session-only 1-minute bars (build_ny_session, already-
established convention); identical contraction/expansion logic to the
MNQ screen -- bar 2 fully inside bar 1's own range, bar 3 fully outside
bar 2's own range; direction = sign(close3-open3); fires at bar 3's own
close, fully causal.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10): dev
2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(ny: pd.DataFrame) -> pd.DataFrame:
    ny = ny.copy()
    dates = ny["trade_date"].to_numpy()
    open_ = ny["open"].to_numpy()
    high = ny["high"].to_numpy()
    low = ny["low"].to_numpy()
    close = ny["close"].to_numpy()
    n = len(ny)

    fires = np.zeros(n, dtype=bool)
    bar_dir = np.zeros(n, dtype=int)

    for i in range(2, n):
        if dates[i] != dates[i - 1] or dates[i - 1] != dates[i - 2]:
            continue
        is_inside = high[i - 1] < high[i - 2] and low[i - 1] > low[i - 2]
        if not is_inside:
            continue
        is_outside = high[i] > high[i - 1] and low[i] < low[i - 1]
        if not is_outside:
            continue
        d = np.sign(close[i] - open_[i])
        if d == 0:
            continue
        fires[i] = True
        bar_dir[i] = int(d)

    ny["ioi_fire"] = fires
    ny["bar_dir"] = bar_dir
    log_close = np.log(ny["close"])
    for h in FORWARD_HORIZONS_MIN:
        ny[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return ny


def run_block(df: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["ioi_fire"] & (block["bar_dir"] != 0)]
    print(f"  n Inside-Outside events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with bar-3 direction)", 1), ("REVERSAL (against it)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["bar_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    print("Building Inside-Outside (contraction-then-expansion) signal...")
    sig = build_signal(ny)
    n_events = int(sig["ioi_fire"].sum())
    print(f"Total Inside-Outside events (2020-2025): {n_events:,}")

    run_block(sig, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(sig, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The Inside-Outside sequence, just tested on MNQ (v22.351, MARGINAL, decisively favoring")
    print("REVERSAL in development) -- does the same shape hold on XAU/USD?")


if __name__ == "__main__":
    main()
