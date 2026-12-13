"""XAU/USD track (RESEARCH_RULES.md v22.270+) -- the gap-fill-then-reaction
construction just tested on MNQ (v22.269 in the OHLC-native Track B
search, NULL -- a sign flip between blocks), applied fresh to XAU/USD's
own NY session. Built and parameterized entirely independently, per
Part I Sec 2/22's own cross-asset-independence requirement -- no
assumption the MNQ result transfers.

Mechanism, both tested equally: EXHAUSTION-OF-FILL (the gap fill itself
represents a capitulation/completion of the corrective move; price
reasserts the ORIGINAL gap's own direction) vs. FILL-AND-EXTEND (the
fill was not resistance at all; price continues PAST the prior close in
the same direction the fill move was already traveling).

Construction: NY-session-only, pure OHLC. Gap = today's own NY-session
open minus the immediately preceding NY-session trading day's own close
(DST-aware, per the already-verified `build_ny_session` convention).
Fill event = the first bar (after the open bar) whose own [low, high]
touches the prior day's own NY-session close, fully causal. Forward
return from the fill bar's own close signed onto the ORIGINAL gap
direction.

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

FORWARD_HORIZONS_MIN = [5, 10, 15, 30]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_gaps(ny: pd.DataFrame) -> pd.DataFrame:
    daily = ny.groupby("trade_date").agg(
        ny_open=("open", "first"),
        ny_close=("close", "last"),
    )
    daily = daily.sort_index()
    daily["prior_close"] = daily["ny_close"].shift(1)
    daily["gap"] = daily["ny_open"] - daily["prior_close"]
    daily["gap_direction"] = np.sign(daily["gap"])
    return daily.dropna(subset=["prior_close"])


def find_fill_events(daily: pd.DataFrame, ny: pd.DataFrame) -> pd.DataFrame:
    records = []
    for d, row in daily.iterrows():
        if row["gap_direction"] == 0:
            continue
        day_slice = ny[ny["trade_date"] == d]
        if len(day_slice) < 2:
            continue
        day_slice = day_slice.iloc[1:]
        level = row["prior_close"]
        if row["gap_direction"] == 1:
            touch = day_slice[day_slice["low"] <= level]
        else:
            touch = day_slice[day_slice["high"] >= level]
        if touch.empty:
            continue
        fill_ts = touch.index[0]
        records.append({"trade_date": d, "fill_ts": fill_ts, "gap_direction": row["gap_direction"]})
    return pd.DataFrame.from_records(records)


def run_block(events: pd.DataFrame, ny: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = events[(events["trade_date"] >= pd.Timestamp(start).date()) & (events["trade_date"] <= pd.Timestamp(end).date())]
    print(f"  n gap-fill events: {len(block):,} ({(block['gap_direction']==1).sum():,} gap-up-filled, {(block['gap_direction']==-1).sum():,} gap-down-filled)")
    if len(block) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(ny["close"])
    idx = ny.index
    pos = pd.Series(np.arange(len(idx)), index=idx)

    for h in FORWARD_HORIZONS_MIN:
        signed = []
        for _, r in block.iterrows():
            fts = r["fill_ts"]
            if fts not in pos.index:
                continue
            p0 = pos.loc[fts]
            p1 = p0 + h
            if p1 >= len(idx):
                continue
            if idx[p1].date() != fts.date():
                continue
            fwd = log_close.iloc[p1] - log_close.iloc[p0]
            signed.append(fwd * r["gap_direction"])
        if len(signed) < 30:
            print(f"    horizon={h}m: too few observations, skipping")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "EXHAUSTION-OF-FILL (reasserts gap dir)" if res.point_estimate > 0 else "FILL-AND-EXTEND (continues past close)"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily = build_daily_gaps(ny)
    events = find_fill_events(daily, ny)
    print(f"Total gap-fill events found: {len(events):,} / {len(daily):,} gap days")

    run_block(events, ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(events, ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests reaction FROM the gap-fill event on XAU/USD (MNQ v22.269, NULL) -- built independently.")


if __name__ == "__main__":
    main()
