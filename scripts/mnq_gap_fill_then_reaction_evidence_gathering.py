"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.269+) --
Track B, OHLC-native price-structure search (owner redirect 2026-09-10:
"Find new mechanisms ... using OHLC. why are you using macro?").

A genuinely fresh, two-stage EVENT->REACTION construction built directly
on the already-tested overnight gap-fill screen (v22.26/43, MARGINAL --
tested only the UNCONDITIONAL tendency to fill). This screen asks a
different, causally sequenced question: conditional on the gap actually
BEING FILLED (price first trades back to touch the prior day's own RTH
close) within the RTH session, what happens NEXT, from the fill moment
onward? Genuinely distinct from every prior gap screen (v22.26/43/46/
123), none of which conditioned on the fill EVENT itself as a fresh
market state with its own forward reaction, and distinct from the
"gap magnitude" conditioning (v22.123, NULL), which conditioned on the
gap's own SIZE, not on whether/when it got filled.

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION (RESEARCH_RULES.md Sec 16):
MARKET STATE = a nonzero RTH open gap exists. EVENT = the first RTH bar
whose own range touches back to the prior day's own close (a full gap
fill), a genuinely causal, real-time-observable trigger. MICROSTRUCTURE
REACTION, both tested equally: EXHAUSTION-OF-FILL account -- the fill
itself represents a capitulation/completion of the corrective move, and
price should now reassert the ORIGINAL gap's own direction (a bounce off
the touched level); FILL-AND-EXTEND account -- the fill was not
resistance at all, and price continues PAST the prior close in the same
direction the fill move was already traveling (i.e. against the
original gap's own direction). ENTRY = at the fill bar's own close (the
earliest point the event is causally known). STOP/SCALP: not derived
here -- Stage 1 Discovery only.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. Pure OHLC only (Part I Sec 3).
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
from mnq_overnight_gap_fill_evidence_gathering import build_daily_gaps

FORWARD_HORIZONS_MIN = [5, 10, 15, 30]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_fill_events(daily: pd.DataFrame, rth: pd.DataFrame) -> pd.DataFrame:
    """For each gap day, find the first RTH bar (strictly after the open bar)
    whose own [low, high] range touches the prior day's own RTH close.
    Fully causal: the fill bar is the exact real-time moment the touch occurs.
    """
    records = []
    for d, row in daily.iterrows():
        if row["gap_direction"] == 0:
            continue
        day_slice = rth[rth.index.date == d]
        if len(day_slice) < 2:
            continue
        day_slice = day_slice.iloc[1:]  # skip the open bar itself
        level = row["prior_close"]
        if row["gap_direction"] == 1:
            touch = day_slice[day_slice["low"] <= level]
        else:
            touch = day_slice[day_slice["high"] >= level]
        if touch.empty:
            continue
        fill_ts = touch.index[0]
        records.append({
            "trade_date": d,
            "fill_ts": fill_ts,
            "gap_direction": row["gap_direction"],
        })
    return pd.DataFrame.from_records(records)


def run_block(events: pd.DataFrame, rth: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = events[(events["trade_date"] >= pd.Timestamp(start).date()) & (events["trade_date"] <= pd.Timestamp(end).date())]
    print(f"  n gap-fill events: {len(block):,} ({(block['gap_direction']==1).sum():,} gap-up-filled, {(block['gap_direction']==-1).sum():,} gap-down-filled)")
    if len(block) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth["close"])
    idx = rth.index
    pos = pd.Series(np.arange(len(idx)), index=idx)

    for h in FORWARD_HORIZONS_MIN:
        exhaustion_signed = []
        for _, r in block.iterrows():
            fts = r["fill_ts"]
            if fts not in pos.index:
                continue
            p0 = pos.loc[fts]
            p1 = p0 + h
            if p1 >= len(idx):
                continue
            # same-day only (do not bleed into the next session)
            if idx[p1].date() != fts.date():
                continue
            fwd = log_close.iloc[p1] - log_close.iloc[p0]
            # EXHAUSTION-OF-FILL prediction: reassert ORIGINAL gap direction
            exhaustion_signed.append(fwd * r["gap_direction"])
        if len(exhaustion_signed) < 30:
            print(f"    horizon={h}m: too few observations, skipping")
            continue
        res = block_bootstrap_mean(exhaustion_signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "EXHAUSTION-OF-FILL (reasserts gap dir)" if res.point_estimate > 0 else "FILL-AND-EXTEND (continues past close)"
        print(f"    horizon={h}m: n={len(exhaustion_signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily_gaps(rth)
    events = find_fill_events(daily, rth)
    print(f"Total gap-fill events found: {len(events):,} / {len(daily):,} gap days")

    run_block(events, rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests reaction FROM the gap-fill event, not the unconditional fill tendency (already v22.26/43).")


if __name__ == "__main__":
    main()
