"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.350+)
-- Track B, a thirteenth fresh BASE mechanism this segment: the "Inside-
Outside" (ioi) 3-bar sequence -- a contraction bar (bar 2 fully contained
within bar 1's own RANGE) immediately followed by an expansion bar
(bar 3's own range fully contains bar 2's own range) -- a specific
compression-then-expansion SEQUENCE never tested in this program.
Genuinely distinct from the already-tested single inside bar (v19.24,
NULL), single outside bar (v22.27, NULL), triple nested inside bar
(v22.341, NULL, three CONSECUTIVE contractions, no expansion stage),
and range-expansion streak (v22.266, NULL, a run of monotonically
increasing ranges irrespective of any prior containment structure) --
none of which require this specific two-stage contraction-then-
expansion shape.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION/BREAKOUT account -- the contraction (bar 2)
reflects a genuine pause while resting liquidity rebuilds, and the
expansion (bar 3) reflects that liquidity being consumed decisively in
one direction, likely to continue as the move has genuine room to run.
REVERSAL/TRAP account -- the sudden expansion overshoots on the thin
liquidity built up during the contraction, and mean-reverts once
two-sided interest reasserts, the classic "engulfing move as an
exhaustion trap" reading.

Construction: RTH-only, pure OHLC. Contraction: bar 2's own high < bar
1's own high AND bar 2's own low > bar 1's own low (bar 2 fully inside
bar 1). Expansion: bar 3's own high > bar 2's own high AND bar 3's own
low < bar 2's own low (bar 3 fully outside bar 2). Direction =
sign(close3 - open3). Fires at bar 3's own close -- fully causal, no
forward confirmation needed. Forward return measured from bar 3's own
close, signed onto CONTINUATION (with bar 3's own direction) and
REVERSAL (against it).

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

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_signal(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    open_ = rth["open"].to_numpy()
    high = rth["high"].to_numpy()
    low = rth["low"].to_numpy()
    close = rth["close"].to_numpy()
    dates = rth["trade_date"].to_numpy()
    n = len(rth)

    fires = np.zeros(n, dtype=bool)
    bar_dir = np.zeros(n, dtype=int)

    for i in range(2, n):
        if dates[i] != dates[i - 1] or dates[i - 1] != dates[i - 2]:
            continue
        # bar (i-1) fully inside bar (i-2)
        is_inside = high[i - 1] < high[i - 2] and low[i - 1] > low[i - 2]
        if not is_inside:
            continue
        # bar i fully outside bar (i-1)
        is_outside = high[i] > high[i - 1] and low[i] < low[i - 1]
        if not is_outside:
            continue
        d = np.sign(close[i] - open_[i])
        if d == 0:
            continue
        fires[i] = True
        bar_dir[i] = int(d)

    rth["ioi_fire"] = fires
    rth["bar_dir"] = bar_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["ioi_fire"] & (df["bar_dir"] != 0)]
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
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building Inside-Outside (contraction-then-expansion) signal...")
    sig = build_signal(rth)
    n_events = int(sig["ioi_fire"].sum())
    print(f"Total Inside-Outside events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The Inside-Outside (contraction-then-expansion) 3-bar sequence -- never before tested")
    print("in this program -- distinct from every prior single-stage inside/outside/streak construction.")


if __name__ == "__main__":
    main()
