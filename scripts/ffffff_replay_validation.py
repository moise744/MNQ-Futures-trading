"""Phase 10 Replay Validation for H_FFFFFF (Prior-Day-Level Continuation, MNQ).

RESEARCH_RULES.md 0.16/Phase 10 -- budget-free Stage 2 diagnostic/correction work on
an already-validated mechanism, not a new Stage 1 hypothesis, not logged
against the (already exhausted) MNQ variant budget. Matches the established
methodology already used for Monday-RTH (PHASE10_MONDAY_RTH_REPLAY_
VALIDATION.md) and H_S (PHASE10_HS_REPLAY_VALIDATION.md) -- both of those
passes found REAL execution-fidelity bugs; this project has never before
formally replay-validated H_FFFFFF's own deployed Pine Script, only
"mirrored" it during construction.

WHY THIS EXISTS: the deployed Pine Script's own header (lines 84-123)
QUALITATIVELY discloses three execution nuances versus the idealized Python
research -- (1) a fresh stop order can only fill starting the bar AFTER it
is submitted, so a touch on the day's very first RTH bar (09:30) may fill
one minute late; (2) the protective stop is submitted reactively on the
entry-fill bar, so it too can only begin firing the FOLLOWING bar --
disclosed as "an extremely rare event", not previously QUANTIFIED against
the real 1,198-trade population; (3) a genuine overnight gap through a
level fills at that bar's own open, not the exact level. This script
computes the PINE-EMULATED outcome precisely, trade by trade, and compares
it directly to the DOCUMENTED (Python research) convention already used
throughout reports/PHASE5_HYPOTHESIS_FFFFFF_RESULTS.md and
strategies/FFFFFF_prior_day_level_continuation_mnq/STRATEGY_DETAILS.md.

Reuses the already-verified signal population, ATR, and window-building
machinery from scripts/characterize_decision_common.py UNCHANGED for the
"documented" convention -- this script adds only the "pine_emulated"
convention as a genuinely independent second computation over the identical
touch population, so any discrepancy is attributable to execution-timing
semantics alone, not to a different signal set.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.characterize_decision_common import (
    DEV_START, DEV_END, VALID_START, VALID_END,
    _load_rth_with_ts, _signal_population_for_window,
)
from scripts.phase5_hypothesis_aaaaaa_zzzzz_magnitude_filtered_execution import build_daily_atr

ATR_MULT = 0.5
HOLD_MINUTES = 10


def documented_outcome(day_bars: pd.DataFrame, touch_bar: int, direction: float,
                        entry_price: float, stop_distance: float) -> tuple[float, str, int]:
    """The Python research's own convention (characterize_decision_common.py's
    build_enriched_trades, reproduced independently here): the resting order
    fills instantly AT the touch bar, and the protective stop can fire
    starting on that SAME bar (same-bar entry-and-stop is possible)."""
    stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance
    window = day_bars.iloc[touch_bar:touch_bar + HOLD_MINUTES + 1].reset_index(drop=True)
    for i, bar in window.iterrows():
        if direction > 0 and bar["low"] <= stop_level:
            return stop_level, "stop", i
        if direction < 0 and bar["high"] >= stop_level:
            return stop_level, "stop", i
    exit_offset = min(HOLD_MINUTES, len(window) - 1)
    return window.iloc[exit_offset]["close"], "time", exit_offset


def pine_emulated_outcome(day_bars: pd.DataFrame, touch_bar: int, direction: float,
                          level_price: float, atr: float) -> tuple[float, float, str, int] | None:
    """Pine's own genuine order-fill semantics, reproduced independently:

    - The resting entry order is submitted fresh starting the day's very
      first eligible RTH bar (bar 0) and stays pending every bar thereafter
      (re-issuing strategy.entry with the same ID keeps ONE pending order
      alive, it does not reset it) -- so if touch_bar >= 1, the order was
      ALREADY resting before that bar began and can fill ON that bar,
      exactly like the documented convention. Only touch_bar == 0 is
      different: the order becomes pending only AFTER bar 0's own script
      execution, so the earliest possible fill is bar 1.
    - A genuine overnight gap through the level (this day's own first bar
      opens already beyond it) fills at that bar's own OPEN, not the exact
      level -- Pine's Broker Emulator convention for a stop order whose
      trigger price is already breached at the bar's open.
    - The protective stop is submitted reactively on the SAME bar the entry
      fills, so it too cannot act until the FOLLOWING bar at the earliest.
    - The time exit fires exactly HOLD_MINUTES bars after the (possibly
      shifted) entry-fill bar, at that bar's own close
      (process_orders_on_close=true).

    Returns (entry_price, exit_price, exit_reason, holding_minutes), or None
    if there isn't enough of the day left to resolve the trade.
    """
    # --- Entry fill ---
    if touch_bar == 0:
        entry_fill_bar = 1
        if entry_fill_bar >= len(day_bars):
            return None
        open_price = day_bars.iloc[entry_fill_bar]["open"]
        # Gap check: did the order's own trigger level already lie beyond
        # this bar's own open (a gap-through), or does the bar's own range
        # still need to be crossed intrabar?
        if (direction > 0 and open_price >= level_price) or (direction < 0 and open_price <= level_price):
            entry_price = open_price
        else:
            # Must still cross the level intrabar on entry_fill_bar itself
            # (or a later bar, if it somehow doesn't -- vanishingly rare
            # given the touch was already detected on bar 0's own high/low,
            # but checked properly rather than assumed).
            found = False
            for j in range(entry_fill_bar, len(day_bars)):
                bar = day_bars.iloc[j]
                if (direction > 0 and bar["high"] >= level_price) or (direction < 0 and bar["low"] <= level_price):
                    entry_fill_bar = j
                    entry_price = level_price
                    found = True
                    break
            if not found:
                return None
    else:
        entry_fill_bar = touch_bar
        entry_price = level_price

    if entry_fill_bar >= len(day_bars):
        return None

    stop_distance = ATR_MULT * atr
    stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance

    # --- Protective stop: earliest possible fill is entry_fill_bar + 1 ---
    stop_active_from = entry_fill_bar + 1
    time_exit_bar = entry_fill_bar + HOLD_MINUTES

    exit_bar, exit_price, exit_reason = None, None, None
    for j in range(stop_active_from, min(time_exit_bar, len(day_bars) - 1) + 1):
        bar = day_bars.iloc[j]
        breached = (direction > 0 and bar["low"] <= stop_level) or (direction < 0 and bar["high"] >= stop_level)
        if breached:
            gapped = (direction > 0 and bar["open"] <= stop_level) or (direction < 0 and bar["open"] >= stop_level)
            exit_price = bar["open"] if gapped else stop_level
            exit_bar, exit_reason = j, "stop"
            break
    if exit_bar is None:
        if time_exit_bar >= len(day_bars):
            return None
        exit_bar = time_exit_bar
        exit_price = day_bars.iloc[exit_bar]["close"]
        exit_reason = "time"

    holding_minutes = exit_bar - entry_fill_bar
    return entry_price, exit_price, exit_reason, holding_minutes


def run_replay(rth: pd.DataFrame, touches: pd.DataFrame, atr_by_date: pd.Series) -> pd.DataFrame:
    rows = []
    for d, day_touches in touches.groupby("date"):
        atr = atr_by_date.get(d)
        if atr is None or pd.isna(atr) or atr <= 0:
            continue
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time").reset_index(drop=True)
        day_touches = day_touches.sort_values("touch_bar")

        last_exit_bar_doc = -1
        for _, touch in day_touches.iterrows():
            touch_bar = int(touch["touch_bar"])
            if touch_bar <= last_exit_bar_doc:
                continue
            if touch_bar + HOLD_MINUTES >= len(day_bars):
                continue

            direction = 1.0 if touch["level_type"] == "resistance" else -1.0
            level_price = touch["touch_price"]
            stop_distance = ATR_MULT * atr

            doc_exit_price, doc_reason, doc_offset = documented_outcome(
                day_bars, touch_bar, direction, level_price, stop_distance)
            doc_return = direction * (doc_exit_price - level_price)

            pine_result = pine_emulated_outcome(day_bars, touch_bar, direction, level_price, atr)
            if pine_result is None:
                pine_return, pine_reason, pine_entry, pine_hold = np.nan, "insufficient_data", np.nan, np.nan
            else:
                pine_entry, pine_exit_price, pine_reason, pine_hold = pine_result
                pine_return = direction * (pine_exit_price - pine_entry)

            rows.append({
                "date": d, "level_type": touch["level_type"], "direction": direction,
                "touch_bar": touch_bar,
                "documented_return": doc_return, "documented_reason": doc_reason, "documented_hold": doc_offset,
                "pine_entry": pine_entry, "pine_return": pine_return, "pine_reason": pine_reason, "pine_hold": pine_hold,
                "delta": (pine_return - doc_return) if pine_result is not None else np.nan,
            })
            last_exit_bar_doc = touch_bar + doc_offset

    return pd.DataFrame(rows)


def _self_test():
    """Four synthetic boundary cases, verifying documented_outcome and
    pine_emulated_outcome independently against known hand-worked answers."""
    def mkbars(schedule: dict[time, float]) -> pd.DataFrame:
        rows = []
        for t, price in schedule.items():
            rows.append({"ny_time": t, "open": price, "high": price + 0.25, "low": price - 0.25, "close": price})
        return pd.DataFrame(rows)

    # Case A: touch NOT on bar 0, no same-bar stop -- documented and pine
    # should match EXACTLY (the ordinary, non-edge-case scenario).
    sched = {}
    t0 = 9 * 60 + 30
    for m in range(30):
        hh, mm = divmod(t0 + m, 60)
        sched[time(hh, mm)] = 100.0
    # bar index 5 is the touch (price crosses 100 -> up to 102), stays flat, no stop hit
    day = mkbars(sched)
    day.loc[5, ["open", "high", "low", "close"]] = [100.0, 102.5, 99.9, 102.0]
    doc = documented_outcome(day, touch_bar=5, direction=1.0, entry_price=100.0, stop_distance=20.0)
    assert doc[1] == "time" and doc[2] == 10, doc
    pine = pine_emulated_outcome(day, touch_bar=5, direction=1.0, level_price=100.0, atr=40.0)
    assert pine is not None
    pine_entry, pine_exit, pine_reason, pine_hold = pine
    assert pine_entry == 100.0 and pine_reason == "time" and pine_hold == 10, pine
    assert abs(pine_exit - doc[0]) < 1e-9, (pine_exit, doc[0])

    # Case B: touch ON bar 0 -- pine should fill 1 bar late (bar 1), documented at bar 0.
    day2 = mkbars(sched)
    day2.loc[0, ["open", "high", "low", "close"]] = [99.5, 100.5, 99.0, 100.2]  # crosses 100 on bar 0
    day2.loc[1, ["open", "high", "low", "close"]] = [100.2, 100.3, 100.1, 100.2]
    doc2 = documented_outcome(day2, touch_bar=0, direction=1.0, entry_price=100.0, stop_distance=20.0)
    pine2 = pine_emulated_outcome(day2, touch_bar=0, direction=1.0, level_price=100.0, atr=40.0)
    assert pine2 is not None
    p2_entry, p2_exit, p2_reason, p2_hold = pine2
    assert p2_entry == 100.2, p2_entry  # fills at bar 1's own OPEN (order pending only from bar 1)
    assert p2_reason == "time" and p2_hold == 10, pine2  # exit shifted 1 bar later than doc's own bar-0-based window

    # Case C: a genuine same-bar entry-AND-stop (like the real 2024-09-18 case)
    # -- documented stops out immediately on the touch bar; pine's own stop
    # cannot act until the FOLLOWING bar, so if price has recovered by then,
    # pine does NOT stop out on this scenario.
    day3 = mkbars(sched)
    day3.loc[3, ["open", "high", "low", "close"]] = [100.0, 130.0, 40.0, 100.0]  # touch+stop breach, same bar
    day3.loc[4, ["open", "high", "low", "close"]] = [100.0, 100.5, 99.5, 100.0]  # fully recovered next bar
    doc3 = documented_outcome(day3, touch_bar=3, direction=1.0, entry_price=100.0, stop_distance=20.0)
    assert doc3[1] == "stop" and doc3[2] == 0, doc3  # documented: stopped out same-bar
    pine3 = pine_emulated_outcome(day3, touch_bar=3, direction=1.0, level_price=100.0, atr=40.0)
    assert pine3 is not None
    p3_entry, p3_exit, p3_reason, p3_hold = pine3
    assert p3_reason == "time", pine3  # pine: stop not live on bar 3, bar 4 already recovered -> rides to time exit

    # Case D: an overnight gap-through on bar 0 -- pine fills at that bar's
    # own open (nuance #3), one bar later than the touch itself (bar 1, since
    # the order can't act on bar 0), not at the exact level.
    day4 = mkbars(sched)
    day4.loc[0, ["open", "high", "low", "close"]] = [105.0, 106.0, 104.5, 105.5]  # opens ABOVE level already
    day4.loc[1, ["open", "high", "low", "close"]] = [105.5, 106.0, 105.0, 105.5]
    pine4 = pine_emulated_outcome(day4, touch_bar=0, direction=1.0, level_price=100.0, atr=40.0)
    assert pine4 is not None
    p4_entry, p4_exit, p4_reason, p4_hold = pine4
    assert p4_entry == 105.5, p4_entry  # bar 1's own open (order only pending from bar 1), NOT bar 0's open (105.0)

    print("Self-test passed: all 4 boundary cases (ordinary, bar-0 touch, same-bar entry+stop, gap-through) verified.")


def main():
    _self_test()

    all_replays = []
    for label, start, end in [("dev", DEV_START, DEV_END), ("validation", VALID_START, VALID_END)]:
        print(f"\nLoading MNQ 1-minute RTH bars for the {label} window {start} -> {end}...")
        rth = _load_rth_with_ts(start, end)
        atr = build_daily_atr(rth)
        touches = _signal_population_for_window(rth, "unconditioned")
        replay = run_replay(rth, touches, atr)
        replay["window"] = label
        all_replays.append(replay)
        print(f"  n = {len(replay)} touches replayed")

    out = pd.concat(all_replays, ignore_index=True)
    resolved = out.dropna(subset=["pine_return"])
    print(f"\n{'='*90}\nTotal touches: {len(out)}  |  Resolvable under Pine's own semantics: {len(resolved)}\n{'='*90}")

    print("\nDocumented (Python research) convention:")
    print(f"  mean={out['documented_return'].mean():+.4f}pt  total={out['documented_return'].sum():+.2f}pt")
    print(f"  exit reasons: {out['documented_reason'].value_counts().to_dict()}")

    print("\nPine-emulated convention (this replay):")
    print(f"  mean={resolved['pine_return'].mean():+.4f}pt  total={resolved['pine_return'].sum():+.2f}pt")
    print(f"  exit reasons: {resolved['pine_reason'].value_counts().to_dict()}")

    print(f"\nMean per-trade delta (pine - documented): {resolved['delta'].mean():+.4f}pt")
    print(f"Total delta across all resolved trades: {resolved['delta'].sum():+.2f}pt (${resolved['delta'].sum()*2:+.2f})")

    changed = resolved[resolved["delta"].abs() > 1e-6]
    print(f"\nTrades where Pine's own semantics change the outcome at all: {len(changed)} of {len(resolved)} ({100*len(changed)/len(resolved):.2f}%)")

    bar0_touches = out[out["touch_bar"] == 0]
    print(f"\nTouches occurring on the day's very first RTH bar (09:30, nuance #1's trigger condition): {len(bar0_touches)} of {len(out)}")

    same_bar_stops = out[(out["documented_reason"] == "stop") & (out["documented_hold"] == 0)]
    print(f"Documented same-bar entry-AND-stop cases (nuance #2's trigger condition): {len(same_bar_stops)} of {len(out)}")
    if len(same_bar_stops):
        print(same_bar_stops[["date", "direction", "documented_return", "pine_reason", "pine_return", "delta"]])

    print(f"\n{'='*90}\nPer-window summary\n{'='*90}")
    for label, grp in resolved.groupby("window"):
        print(f"  {label}: n={len(grp)}  documented_mean={out[out['window']==label]['documented_return'].mean():+.4f}pt  "
              f"pine_mean={grp['pine_return'].mean():+.4f}pt  delta={grp['delta'].mean():+.4f}pt")

    out.to_csv("reports/ffffff_replay_validation_trades.csv", index=False)
    print("\nFull per-trade replay saved to reports/ffffff_replay_validation_trades.csv")


if __name__ == "__main__":
    main()
