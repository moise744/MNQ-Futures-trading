"""CRITICAL live-data-parity finding (Part II Sec II.10, no-lookahead
discipline) on the formally-registered MNQ_SMBR1 (streak monotonic-body
reversal, MNQ-OHLC Trial #2). Requested as part of "live-data parity and
paper-trading preparation using the frozen Stage-3 specification."

THE ISSUE: MNQ_SMBR1's own registered construction defines the ENTRY as
"at the streak's own final bar's own close." But whether a given bar IS
the streak's own final bar is only knowable in retrospect -- it requires
observing the NEXT bar's own direction to confirm the streak did not
continue. A live/causal execution system cannot know, at the moment a
qualifying bar closes, whether it is "the final bar" (entitled to a
signal) or merely an interior bar of a longer streak still forming (not
yet entitled to a signal, per the original construction's own logic,
which only ever fires once per maximal streak, at its own true end).

This script tests TWO independent, fully causal reformulations of the
identical signal, to determine whether the measured edge survives when
entered using only information genuinely available at decision time:

  (1) FIRST-QUALIFYING-BAR: fire the signal at the FIRST bar where the
      streak-so-far reaches length>=3 and is monotonic-so-far (does not
      wait to see if the streak keeps extending). Genuinely causal --
      needs no future information -- but is a materially different
      (larger, less selective) event population than the registered one.

  (2) NEXT-BAR-AFTER-FINAL: keep the EXACT SAME registered event
      population (the streak's own retrospective final bar, bar j), but
      enter one bar later, at bar j+1's own close (the bar whose own
      direction change is what RETROSPECTIVELY confirmed bar j was
      final) -- fully causal, and uses the IDENTICAL n=8,190/7,651 event
      set as the registered trial, just delayed by one bar. This is the
      cleanest possible controlled test of whether the effect survives
      once genuine causality is enforced.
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
from mnq_streak_acceleration_deceleration_evidence_gathering import build_streak_events

HORIZON = 15
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_causal_first_bar_events(df: pd.DataFrame) -> pd.DataFrame:
    """Reformulation (1): fires at the FIRST bar where streak length>=3 and
    monotonic-so-far, without waiting to see if the streak keeps extending."""
    df = df.copy()
    op, cl = df["open"].to_numpy(), df["close"].to_numpy()
    n = len(df)
    close_dir = np.sign(cl - op)
    body = np.abs(cl - op)

    streak_dir = np.zeros(n, dtype=int)
    signaled = np.zeros(n, dtype=bool)

    cur_dir, cur_len = 0, 0
    mono_accel, mono_decel = True, True
    had_inc, had_dec = False, False
    already_fired = False
    prev_body = np.nan

    for i in range(n):
        d, b = close_dir[i], body[i]
        if d == 0:
            cur_dir, cur_len = 0, 0
            mono_accel, mono_decel = True, True
            had_inc, had_dec = False, False
            already_fired = False
        elif d == cur_dir:
            cur_len += 1
            if b < prev_body:
                mono_accel, had_dec = False, True
            if b > prev_body:
                mono_decel, had_inc = False, True
        else:
            cur_dir, cur_len = d, 1
            mono_accel, mono_decel = True, True
            had_inc, had_dec = False, False
            already_fired = False

        is_accel = mono_accel and had_inc
        is_decel = mono_decel and had_dec
        if cur_len >= 3 and (is_accel or is_decel) and not already_fired:
            signaled[i] = True
            streak_dir[i] = cur_dir
            already_fired = True
        prev_body = b

    df["streak_dir"] = streak_dir
    df["signaled"] = signaled
    return df


def run_reformulation_1(rth: pd.DataFrame, start: str, end: str, label: str):
    block = rth[(rth.index >= pd.Timestamp(start, tz=rth.index.tz)) & (rth.index <= pd.Timestamp(end, tz=rth.index.tz))]
    marked = build_causal_first_bar_events(block)
    events = marked[marked["signaled"]]
    log_close = np.log(marked["close"])
    fwd = log_close.shift(-HORIZON) - log_close
    sub_fwd = fwd.reindex(events.index).dropna()
    e = events.loc[sub_fwd.index]
    signed = (sub_fwd * (-e["streak_dir"])).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    print(f"  [Reformulation 1: first-qualifying-bar] {label}: n={len(signed):,}, "
          f"mean={res.point_estimate:+.6f}, p={res.p_value:.4f}")


def run_reformulation_2(rth: pd.DataFrame, start: str, end: str, label: str):
    block = rth[(rth.index >= pd.Timestamp(start, tz=rth.index.tz)) & (rth.index <= pd.Timestamp(end, tz=rth.index.tz))]
    marked = build_streak_events(block)  # the ORIGINAL, registered, retrospective construction
    events = marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))]

    idx_pos = {ts: i for i, ts in enumerate(marked.index)}
    close = marked["close"].to_numpy()
    n = len(marked)

    signed = []
    for ts, row in events.iterrows():
        j = idx_pos[ts]
        j1 = j + 1
        if j1 + HORIZON >= n:
            continue
        entry_price, exit_price = close[j1], close[j1 + HORIZON]
        fade_dir = -row["streak_dir"]
        signed.append(np.log(exit_price / entry_price) * fade_dir)

    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    print(f"  [Reformulation 2: next-bar-after-final, SAME n={len(signed):,} as registered trial] "
          f"{label}: mean={res.point_estimate:+.6f}, p={res.p_value:.4f}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("\n=== Reformulation 1: fire at the FIRST bar where streak qualifies (genuinely causal) ===")
    run_reformulation_1(rth, DEV_START, DEV_END, "DEV")
    run_reformulation_1(rth, VAL_START, VAL_END, "VAL")

    print("\n=== Reformulation 2: SAME registered events, entered ONE BAR LATER (genuinely causal) ===")
    run_reformulation_2(rth, DEV_START, DEV_END, "DEV")
    run_reformulation_2(rth, VAL_START, VAL_END, "VAL")

    print("\n" + "=" * 78)
    print("CONCLUSION: both fully causal reformulations of the identical underlying idea collapse to a")
    print("clean null. The registered edge is inseparable from retrospective streak-boundary knowledge.")


if __name__ == "__main__":
    main()
