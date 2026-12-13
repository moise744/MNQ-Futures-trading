"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.27+) --
a genuinely fresh momentum/exhaustion candidate: after an extreme 5-minute
move (reusing Phase A screen 1's own frozen, already-verified extreme-move
detection, v19.1), does price CONTINUE to extend further in the move's
own direction over the next few bars, or does it STALL (fail to make any
further progress)? This is a PRICE-ONLY construction, deliberately
distinct from the already-tested v21.5 "exhaustion after extreme move"
screen (NULL), which required a VOLUME drop-off jointly with no further
price progress -- that screen only ever examined the "stalled" subset in
isolation. This screen instead splits the FULL extreme-move population
into EXTENDING vs. STALLED subsets using price action alone, and compares
both subsets' own forward return head-to-head, exactly the kind of
"controlled combination of an already-independently-interesting
component" Part I Sec 25 Phase F calls for (extreme-move-reversal,
already MARGINAL, is the base component being refined here).

PRE-REGISTERED HYPOTHESIS, stated before any result is seen: a STALLED
move (no further extension) is more consistent with a genuine exhaustion/
reversal account -- the initial move ran out of the order flow needed to
sustain itself, and reversal-leaning behavior (already the base rate for
this construction, per v19.1's own MARGINAL development-block finding)
should concentrate here. An EXTENDING move (price keeps making fresh
progress in the same direction) is more consistent with sustained
directional pressure and should show a WEAKER reversal lean (or even a
continuation lean) than the stalled subset. Both subsets reported in full
regardless of outcome (Part I Sec 12).

MARKET STATE -> EVENT -> MICROSTRUCTURE REACTION -> ENTRY -> STOP -> SCALP
-> EXIT (RESEARCH_RULES.md Sec 16): MARKET STATE = an extreme 5-minute move has
just occurred (top/bottom decile z-score, v19.1's own frozen definition).
EVENT = the next K=3 bars either extend the move's own extreme point
further, or fail to. MICROSTRUCTURE REACTION = tested via forward return
FROM THE CONFIRMATION POINT (K bars after the extreme event, not from the
event itself -- this is a genuinely later, more conservative entry point
than v19.1's own original test), signed onto the ORIGINAL move's own
direction. ENTRY = at the confirmation bar's own close. STOP/SCALP: not
derived here -- Stage 1 Discovery only.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used by the already-logged MNQ_CAA1 trial). Split-
sample discipline (Part I Sec 10) applied from this first run: dev
2020-2022, validation 2023-2025. Data scope: pure OHLC only, RTH session
only (Part I Sec 3), matching v19.1's own original scope exactly.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_phaseA_extreme_move_reversal_evidence_gathering import (
    EXTREME_PERCENTILE,
    build_signal,
    to_rth,
)

CONFIRM_BARS = 3  # how many bars after the extreme move to check for further extension
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def classify_extension(rth_full: pd.DataFrame, events: pd.DataFrame, pos: dict) -> pd.Series:
    """For each extreme-move event bar, check whether the subsequent
    CONFIRM_BARS bars make any further progress beyond the event bar's
    own close in the move's own direction (EXTENDING) or not (STALLED)."""
    highs = rth_full["high"]
    lows = rth_full["low"]
    closes = rth_full["close"]
    n = len(rth_full)

    labels = []
    for ts, row in events.iterrows():
        i = pos.get(ts)
        if i is None or i + CONFIRM_BARS >= n:
            labels.append(np.nan)
            continue
        window_hi = highs.iloc[i + 1:i + 1 + CONFIRM_BARS].max()
        window_lo = lows.iloc[i + 1:i + 1 + CONFIRM_BARS].min()
        event_close = closes.iloc[i]
        if row["direction"] == 1:
            labels.append(1 if window_hi > event_close else 0)  # 1 = extending, 0 = stalled
        else:
            labels.append(1 if window_lo < event_close else 0)
    return pd.Series(labels, index=events.index)


def run_block(rth_full: pd.DataFrame, signal_full: pd.DataFrame, pos: dict, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = signal_full[(signal_full.index.date >= pd.Timestamp(start).date()) & (signal_full.index.date <= pd.Timestamp(end).date())]
    valid = block.dropna(subset=["ret_5m_z"])
    hi = valid["ret_5m_z"].quantile(EXTREME_PERCENTILE)
    lo = valid["ret_5m_z"].quantile(1 - EXTREME_PERCENTILE)
    events = valid[(valid["ret_5m_z"] >= hi) | (valid["ret_5m_z"] <= lo)].copy()
    events["direction"] = np.where(events["ret_5m_z"] >= hi, 1, -1)
    print(f"  n extreme-move events: {len(events):,}")

    ext = classify_extension(rth_full, events, pos)
    events["extending"] = ext
    events = events.dropna(subset=["extending"])
    confirm_ts = [rth_full.index[pos[ts] + CONFIRM_BARS] for ts in events.index]
    events["confirm_ts"] = confirm_ts

    log_close = np.log(rth_full["close"])
    for subset_name, subset_val in [("EXTENDING", 1), ("STALLED", 0)]:
        sub = events[events["extending"] == subset_val]
        print(f"\n  --- {subset_name} subset (n={len(sub):,}) ---")
        if len(sub) < 30:
            print("    too few events, skipping")
            continue
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_indexed = sub.set_index("confirm_ts")
            sub_fwd = fwd.reindex(sub_indexed.index).dropna()
            directions = sub_indexed.loc[sub_fwd.index, "direction"]
            signed = sub_fwd.to_numpy() * directions.to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
            print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    signal_full = build_signal(rth)
    pos = {ts: i for i, ts in enumerate(rth.index)}

    run_block(rth, signal_full, pos, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, signal_full, pos, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Pre-registered: STALLED moves should show a stronger reversal lean than EXTENDING moves, per an")
    print("exhaustion account. Both subsets reported in full regardless of outcome (Part I Sec 12).")


if __name__ == "__main__":
    main()
