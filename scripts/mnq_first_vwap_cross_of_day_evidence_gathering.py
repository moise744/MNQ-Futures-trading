"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.341+)
-- Track B, a sixth fresh BASE mechanism this session: the FIRST time
each RTH session's own close crosses the session's own causal cumulative
VWAP (switching from trading above it to below, or vice versa, relative
to the immediately preceding bar) -- a discrete, one-time-per-day event,
genuinely distinct from every prior VWAP screen (deviation-from-level,
rejection-wick, band-absorption, slope, TWAP-spread -- none test the
FIRST crossing specifically, all either use VWAP as a static reference
or examine repeated/aggregate behavior around it).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION/TREND-CONFIRMATION account -- the first
crossing of the session's own volume-weighted fair-value anchor reflects
a genuine, still-developing directional bias (the earliest point real
two-sided flow has tipped the balance), and the new side should persist
for the remainder of the session; participants still anchored to the old
side are the losing counterparty. REVERSAL/OVERSHOOT account -- an early
single crossing is itself noisy (VWAP is still thinly formed early in
the session and easily crossed by a small move), and the "new side" is
more likely a temporary overshoot that reverts back across VWAP; traders
who chase the fresh cross are the losing counterparty.

Construction: RTH-only, OHLC+volume. Causal within-day cumulative VWAP
(no lookahead). The first-cross event fires at the first bar of the
session whose own close falls on the opposite side of VWAP from the
immediately preceding bar's own close (requires the preceding bar's own
side to be genuinely defined, i.e. not the very first bar of the day).
Forward return signed onto CONTINUATION (with the new side) and REVERSAL
(back toward the old side).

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
    typical = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    pv = typical * rth["volume"]
    cum_pv = pv.groupby(rth["trade_date"]).cumsum()
    cum_v = rth["volume"].groupby(rth["trade_date"]).cumsum()
    rth["vwap"] = cum_pv / cum_v.replace(0, np.nan)
    side = np.sign(rth["close"] - rth["vwap"])

    n = len(rth)
    dates = rth["trade_date"].to_numpy()
    side_arr = side.to_numpy()
    fires = np.zeros(n, dtype=bool)
    new_side = np.zeros(n, dtype=int)
    crossed_today = set()
    for i in range(1, n):
        if dates[i] != dates[i - 1]:
            continue
        d = dates[i]
        if d in crossed_today:
            continue
        s_prev, s_now = side_arr[i - 1], side_arr[i]
        if np.isnan(s_prev) or np.isnan(s_now) or s_prev == 0 or s_now == 0:
            continue
        if s_now != s_prev:
            fires[i] = True
            new_side[i] = int(s_now)
            crossed_today.add(d)

    rth["cross_fire"] = fires
    rth["cross_new_side"] = new_side
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["cross_fire"] & (df["cross_new_side"] != 0)]
    print(f"  n first-VWAP-cross events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with new side)", 1), ("REVERSAL (back toward old side)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["cross_new_side"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building first-VWAP-cross-of-day signal...")
    sig = build_signal(rth)
    n_events = int(sig["cross_fire"].sum())
    print(f"Total first-VWAP-cross events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The FIRST VWAP cross of the day, a discrete one-time-per-day event, never before")
    print("tested in this program despite VWAP's own extensive prior use.")


if __name__ == "__main__":
    main()
