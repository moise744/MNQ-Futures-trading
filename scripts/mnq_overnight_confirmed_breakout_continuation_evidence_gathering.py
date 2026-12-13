"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.339+)
-- Track B, a fourth fresh BASE mechanism this session: the complement of
the already-tested overnight-level sweep-FAILURE-reclaim candidate
(v21.6, MARGINAL, which fades sweeps that RECLAIM within 15 minutes) --
CONFIRMED-BREAKOUT continuation, i.e. overnight-level sweeps that do NOT
reclaim within the same 15-minute window (a genuine, sustained break),
tested for continuation in the sweep's own direction. Never tested on
this reference level before; the analogous confirmed-breakout question
has been asked of other levels (e.g. the held Donchian-channel breakout,
v22.152, NULL) but never the overnight session's own high/low.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- a sweep that survives 15 minutes
without being reclaimed reflects a genuine, sustained shift beyond the
overnight session's own boundary, with participants still positioned for
the old overnight range (fading a level that has already held for 15
minutes) the losing counterparty. EXHAUSTION/REVERSAL account -- the
level-defense window itself consumes the breakout's own urgency, and a
genuinely well-tested overnight boundary that finally gives way often
does so on a final push that promptly exhausts once RTH's own deeper
liquidity fully engages; late continuation-chasers are the losing
counterparty.

Construction: reuses the frozen overnight-level sweep detection verbatim
(v21.6: compute_overnight_levels, find_sweeps_and_reclaims's own
is_sweep_up/is_sweep_down flags). A confirmed-breakout event fires at the
bar exactly RECLAIM_WINDOW_MIN (15) bars after the sweep bar, for every
sweep that was never reclaimed within that same window -- the earliest
point "no reclaim occurred" is genuinely, causally knowable, matching the
confirmation-bar-timing discipline already learned at v22.260. Forward
return measured from that confirmation bar's own close, signed onto
CONTINUATION (with the sweep's own direction) and REVERSAL (against it).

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
from mnq_overnight_level_sweep_failure_reclaim_evidence_gathering import (
    compute_overnight_levels, to_rth, RECLAIM_WINDOW_MIN,
)

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_confirmed_breakouts(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    dates = rth["trade_date"].to_numpy()
    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    closes = rth["close"].to_numpy()
    on_hi = rth["overnight_high"].to_numpy()
    on_lo = rth["overnight_low"].to_numpy()
    n = len(rth)

    is_sweep_up = np.zeros(n, dtype=bool)
    is_sweep_down = np.zeros(n, dtype=bool)
    swept_up_today, swept_down_today = set(), set()
    for i in range(n):
        d = dates[i]
        if np.isnan(on_hi[i]):
            continue
        if highs[i] > on_hi[i] and d not in swept_up_today:
            is_sweep_up[i] = True
            swept_up_today.add(d)
        if lows[i] < on_lo[i] and d not in swept_down_today:
            is_sweep_down[i] = True
            swept_down_today.add(d)

    confirm_fire = np.zeros(n, dtype=bool)
    confirm_dir = np.zeros(n, dtype=int)

    for i in np.where(is_sweep_up)[0]:
        end = min(i + RECLAIM_WINDOW_MIN, n - 1)
        if dates[end] != dates[i]:
            continue  # do not let the confirmation window cross a session boundary
        reclaimed = False
        for j in range(i + 1, end + 1):
            if closes[j] < on_hi[i]:
                reclaimed = True
                break
        if not reclaimed:
            confirm_fire[end] = True
            confirm_dir[end] = 1
    for i in np.where(is_sweep_down)[0]:
        end = min(i + RECLAIM_WINDOW_MIN, n - 1)
        if dates[end] != dates[i]:
            continue
        reclaimed = False
        for j in range(i + 1, end + 1):
            if closes[j] > on_lo[i]:
                reclaimed = True
                break
        if not reclaimed:
            confirm_fire[end] = True
            confirm_dir[end] = -1

    rth["confirm_fire"] = confirm_fire
    rth["confirm_dir"] = confirm_dir
    log_close = np.log(rth["close"])
    for h in FORWARD_HORIZONS_MIN:
        rth[f"fwd_ret_{h}m"] = log_close.shift(-h) - log_close
    return rth


def run_block(df: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    events = df[df["confirm_fire"] & (df["confirm_dir"] != 0)]
    print(f"  n confirmed-breakout events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    for name, sign in [("CONTINUATION (with sweep direction)", 1), ("REVERSAL (against sweep direction)", -1)]:
        print(f"  -- {name} --")
        for h in FORWARD_HORIZONS_MIN:
            col = f"fwd_ret_{h}m"
            sub = events.dropna(subset=[col])
            if len(sub) < 15:
                print(f"    horizon={h}m: too few obs, skipping")
                continue
            signed = (sub[col] * sub["confirm_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)

    print("Computing overnight-session high/low per RTH day...")
    overnight_hi, overnight_lo = compute_overnight_levels(full)

    rth = to_rth(full)
    rth["date_key"] = rth.index.date
    rth["overnight_high"] = rth["date_key"].map(overnight_hi)
    rth["overnight_low"] = rth["date_key"].map(overnight_lo)

    print("Building confirmed-breakout (non-reclaimed sweep) events...")
    sig = find_confirmed_breakouts(rth)
    n_events = int(sig["confirm_fire"].sum())
    print(f"Total confirmed-breakout events (2020-2025): {n_events:,}")

    dev = sig[(sig.index.date >= pd.Timestamp(DEV_START).date()) & (sig.index.date <= pd.Timestamp(DEV_END).date())]
    val = sig[(sig.index.date >= pd.Timestamp(VAL_START).date()) & (sig.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("The complement of the already-tested overnight-level sweep-failure-reclaim fade (v21.6) --")
    print("confirmed (non-reclaimed) breakouts, tested for continuation, never examined before.")


if __name__ == "__main__":
    main()
