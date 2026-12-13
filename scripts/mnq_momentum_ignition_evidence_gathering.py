"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.338+)
-- Track B, a third genuinely fresh BASE mechanism this session, and a
Phase F-style controlled combination of two already-individually-tested
components (Part I Sec 25's own "F" phase -- controlled combinations of
already-independently-interesting components, never combined before each
has earned its own place individually): a "momentum ignition" burst --
3 consecutive same-direction 1-minute bars (matching the minimum streak
length already tested for directional persistence, v19.2, MARGINAL) where
EACH bar's own range is also strictly LARGER than the immediately
preceding bar's range (the same monotonic-range-expansion condition
already tested on its own, direction-agnostic, in v22.266, NULL).
Genuinely distinct from both individual components: v19.2 never required
range expansion; v22.266 never required same-direction closes.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- a directionally-aligned run of
bars that is ALSO accelerating in range reflects genuine, still-building
momentum (real information flow attracting more aggressive participation
bar over bar), favoring continuation; late fade-traders betting against
an accelerating burst are the losing counterparty. EXHAUSTION account --
an accelerating 3-bar burst is a climactic, unsustainable pace (the same
kind of "ignition" that quickly burns out once the urgent flow is
consumed), favoring reversal; late momentum-chasers entering right after
the burst peaks are the losing counterparty.

Construction: RTH-only, pure OHLC. Fires the first time a run reaches
exactly 3 consecutive same-direction closes with strictly increasing bar
range, at that 3rd bar's own close -- fully causal, no forward
confirmation used (learned directly from the MNQ_SMBR1 lesson, v22.100).
Forward return signed onto CONTINUATION (with the burst's own direction)
and EXHAUSTION (against it).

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

STREAK_LEN = 3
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
    rng = high - low
    direction = np.sign(close - open_)

    n = len(rth)
    fires = np.zeros(n, dtype=bool)
    fire_dir = np.zeros(n, dtype=int)
    for i in range(STREAK_LEN - 1, n):
        # all STREAK_LEN bars must fall on the same trading day (no overnight-boundary bursts)
        if dates[i] != dates[i - STREAK_LEN + 1]:
            continue
        window_dir = direction[i - STREAK_LEN + 1:i + 1]
        window_rng = rng[i - STREAK_LEN + 1:i + 1]
        if np.any(window_dir == 0):
            continue
        if not np.all(window_dir == window_dir[0]):
            continue
        if not np.all(np.diff(window_rng) > 0):
            continue
        # fires only at the FIRST bar completing the pattern -- confirm the pattern did NOT
        # already hold one bar earlier (i.e. bar i-1 was not already the 3rd bar of a
        # qualifying run), so each burst is counted exactly once, at its own completion.
        if i - STREAK_LEN >= 0 and dates[i - STREAK_LEN] == dates[i - 1]:
            prev_dir = direction[i - STREAK_LEN:i]
            prev_rng = rng[i - STREAK_LEN:i]
            if not np.any(prev_dir == 0) and np.all(prev_dir == prev_dir[0]) and np.all(np.diff(prev_rng) > 0):
                continue
        fires[i] = True
        fire_dir[i] = int(window_dir[0])

    rth["ignition_fire"] = fires
    rth["ignition_dir"] = fire_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["ignition_fire"] & (df["ignition_dir"] != 0)]
    print(f"  n momentum-ignition events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with burst direction)", 1), ("EXHAUSTION (against burst direction)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["ignition_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building momentum-ignition signal (directional streak + monotonic range expansion)...")
    sig = build_signal(rth)
    n_events = int(sig["ignition_fire"].sum())
    print(f"Total momentum-ignition events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("A Phase F-style controlled combination of directional streak persistence (v19.2) and")
    print("monotonic range expansion (v22.266), neither previously combined.")


if __name__ == "__main__":
    main()
