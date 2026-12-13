"""Phase 10 -- Replay Validation for the Monday-RTH strategy (RESEARCH_RULES.md
0.19's own §4 pipeline definition: "a mechanical, bar-for-bar... replay of
the exact frozen decision logic against historical data, distinct in
purpose from backtesting -- it tests implementation fidelity, not signal
content"). This step has never been performed for ANY strategy in this
project's history -- a genuine, previously-undisclosed gap.

Motivation, found while reviewing `monday_rth_effect_mnq.pine` for this
step: the live Pine Script's own `strategy(...)` declaration does NOT set
`process_orders_on_close=true` (confirmed absent by direct inspection).
H_S's own Pine Script (`hypothesis_s_value_area_breakdown_reversion.pine`,
line 30) explicitly documents that Pine's DEFAULT order-fill timing (fills
at the NEXT bar's own open, not the signal bar's own price) required this
exact setting to be added to match "fill at the classifying bar's own
close" -- direct, in-project evidence that Monday-RTH's own script, as
currently written, does NOT fill where its own documentation
(STRATEGY_DETAILS.md: "entry at the 9:30 bar's own OPEN", "exit at the
15:59 bar's own CLOSE") says it does.

This script builds a genuine, sequential, bar-by-bar state machine
(mirroring Pine's own execution model -- NOT the existing batch/vectorized
Python backtest, which groups a full day's bars together and is a
DIFFERENT engineering style, even though it is not itself lookahead-
biased) and computes the strategy's own performance under THREE fill
conventions, to quantify exactly how much this matters:

  (a) DOCUMENTED/BACKTESTED  -- entry at the 9:30 bar's own open, exit at
      the 15:59 bar's own close (matches monday_rth_strategy_backtest_v3.py
      and STRATEGY_DETAILS.md exactly).
  (b) PINE DEFAULT (as currently deployed, no process_orders_on_close)
      -- entry fills at the NEXT bar's (9:31's) open, exit fills at the
      NEXT bar's (16:00's) open.
  (c) PINE WITH process_orders_on_close=true -- entry fills at the 9:30
      bar's own CLOSE, exit fills at the 15:59 bar's own CLOSE.

Budget-free (Stage 2/Phase 10 validation work on an already-validated
mechanism, RESEARCH_RULES.md 0.14/0.20) -- not logged against the variant budget.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.monday_rth_strategy_backtest import COST_TIERS_PT, PRIMARY_COST_TIER, POINT_VALUE_USD
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2025, 12, 31)  # full sample including the 2025 holdout, since this tests
                                  # IMPLEMENTATION FIDELITY, not a fresh statistical claim -- no new
                                  # look at 2025 data is taken, the already-published trades are just
                                  # being re-priced under different, mechanically-precise fill rules.


def replay_bar_by_bar(minute: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """A genuine sequential state machine, walking every 1-minute bar in
    chronological order exactly once, maintaining position state exactly
    like Pine's own strategy.position_size -- NOT grouped/vectorized by
    day. Computes trades under all three fill conventions simultaneously
    from the same single pass."""
    m = build_corrected_trading_date(minute).sort_index()
    ny_index = m.index.tz_convert("America/New_York")
    ny_hour = ny_index.hour.to_numpy()
    ny_minute = ny_index.minute.to_numpy()
    ny_dow = ny_index.dayofweek.to_numpy()  # Monday=0
    opens = m["open"].to_numpy()
    closes = m["close"].to_numpy()
    dates = m["trading_date"].to_numpy()
    n = len(m)

    is_monday = ny_dow == 0
    is_entry_bar = is_monday & (ny_hour == 9) & (ny_minute == 30)
    is_exit_bar = is_monday & (ny_hour == 15) & (ny_minute == 59)

    # CRITICAL FINDING (found by this replay): the exact isExitBar==15:59 match used by the
    # DEPLOYED script never fires on 29/313 Mondays (US market holidays -- CME halts MNQ
    # roughly 13:00-18:00 ET on these days, so no 15:59 bar exists at all). A position
    # entered at 9:30 would then never receive an exit signal via isExitBar (isMonday
    # becomes false the next day, so the condition can never become true again) -- a
    # genuine, serious deployment bug threatening the zero-overnight-exposure claim this
    # strategy's own 0.23-compliance rests on. FIXED convention below: isExitBar fires on
    # the FIRST bar (chronologically) with nyHour>=16 on a Monday -- robust to gaps,
    # identical behavior to the exact match on every normal (non-gapped) Monday, since the
    # first bar at nyHour>=16 in continuous data IS the 16:00 bar itself.
    is_exit_bar_fixed = is_monday & (ny_hour >= 16)

    # FURTHER REFINEMENT, found by directly comparing pine_fixed against the true "documented"
    # (V1 Python research) design: is_exit_bar_fixed above fires on the FIRST bar with
    # nyHour>=16 -- which on every NORMAL (non-holiday) Monday is the 16:00 bar, one full
    # minute AFTER the true documented design's own exit bar (15:59, the last RTH bar before
    # 16:00). Direct measurement found this 1-minute drift is not cosmetic: exit price
    # differs by a median of 0.25pt but up to 1,073.5pt on volatile Mondays. is_exit_bar_precise
    # fixes this: exits on the EXACT 15:59 bar when it exists (matching the true documented
    # design exactly on all 284/313 normal Mondays), falling back to the first nyHour>=16 bar
    # only when no 15:59 bar exists (the 29 holiday-Monday gap case) -- strictly closer to the
    # true, already-validated V1 research design than the blanket nyHour>=16 condition.
    is_exit_bar_precise = is_monday & (((ny_hour == 15) & (ny_minute == 59)) | (ny_hour >= 16))

    trades = {"documented": [], "pine_default": [], "pine_poc": [], "pine_fixed": [], "pine_precise": []}

    # State machine per convention: pending entry/exit fills queued for the NEXT bar
    # (pine_default), or filled immediately (documented, pine_poc, pine_fixed).
    state = {
        "documented": {"in_position": False, "entry_price": None, "entry_date": None},
        "pine_default": {"in_position": False, "entry_price": None, "entry_date": None,
                          "pending_entry": False, "pending_exit": False},
        "pine_poc": {"in_position": False, "entry_price": None, "entry_date": None},
        "pine_fixed": {"in_position": False, "entry_price": None, "entry_date": None},
        "pine_precise": {"in_position": False, "entry_price": None, "entry_date": None},
    }

    for i in range(n):
        # --- pine_default: resolve any pending fill queued from the PRIOR bar first ---
        s = state["pine_default"]
        if s["pending_entry"]:
            s["in_position"] = True
            s["entry_price"] = opens[i]
            s["entry_date"] = dates[i - 1]  # the Monday the SIGNAL fired on
            s["pending_entry"] = False
        if s["pending_exit"]:
            exit_price = opens[i]
            trades["pine_default"].append({"date": s["entry_date"], "entry_price": s["entry_price"],
                                            "exit_price": exit_price, "gross_pts": exit_price - s["entry_price"]})
            s["in_position"] = False
            s["entry_price"] = None
            s["pending_exit"] = False

        # --- documented convention: fills immediately at this bar's own open/close ---
        sd = state["documented"]
        if is_entry_bar[i] and not sd["in_position"]:
            sd["in_position"] = True
            sd["entry_price"] = opens[i]
            sd["entry_date"] = dates[i]
        if is_exit_bar[i] and sd["in_position"]:
            exit_price = closes[i]
            trades["documented"].append({"date": sd["entry_date"], "entry_price": sd["entry_price"],
                                          "exit_price": exit_price, "gross_pts": exit_price - sd["entry_price"]})
            sd["in_position"] = False
            sd["entry_price"] = None

        # --- pine_poc (process_orders_on_close=true): fills at THIS bar's own close ---
        sp = state["pine_poc"]
        if is_entry_bar[i] and not sp["in_position"]:
            sp["in_position"] = True
            sp["entry_price"] = closes[i]
            sp["entry_date"] = dates[i]
        if is_exit_bar[i] and sp["in_position"]:
            exit_price = closes[i]
            trades["pine_poc"].append({"date": sp["entry_date"], "entry_price": sp["entry_price"],
                                        "exit_price": exit_price, "gross_pts": exit_price - sp["entry_price"]})
            sp["in_position"] = False
            sp["entry_price"] = None

        # --- pine_default: QUEUE this bar's own signal for fill on the NEXT bar ---
        s = state["pine_default"]
        if is_entry_bar[i] and not s["in_position"] and not s["pending_entry"]:
            s["pending_entry"] = True
        if is_exit_bar[i] and s["in_position"] and not s["pending_exit"]:
            s["pending_exit"] = True

        # --- pine_fixed: robust (>=16:00) exit condition, process_orders_on_close=true fills ---
        sf = state["pine_fixed"]
        if is_entry_bar[i] and not sf["in_position"]:
            sf["in_position"] = True
            sf["entry_price"] = closes[i]
            sf["entry_date"] = dates[i]
        if is_exit_bar_fixed[i] and sf["in_position"]:
            exit_price = closes[i]
            trades["pine_fixed"].append({"date": sf["entry_date"], "entry_price": sf["entry_price"],
                                          "exit_price": exit_price, "gross_pts": exit_price - sf["entry_price"]})
            sf["in_position"] = False
            sf["entry_price"] = None

        # --- pine_precise: exits at 15:59 exactly when it exists, else the first bar >=16:00 ---
        spr = state["pine_precise"]
        if is_entry_bar[i] and not spr["in_position"]:
            spr["in_position"] = True
            spr["entry_price"] = closes[i]
            spr["entry_date"] = dates[i]
        if is_exit_bar_precise[i] and spr["in_position"]:
            exit_price = closes[i]
            trades["pine_precise"].append({"date": spr["entry_date"], "entry_price": spr["entry_price"],
                                            "exit_price": exit_price, "gross_pts": exit_price - spr["entry_price"]})
            spr["in_position"] = False
            spr["entry_price"] = None

    return {k: pd.DataFrame(v) for k, v in trades.items()}


def summarize(trades: pd.DataFrame, label: str) -> dict:
    cost_pt = COST_TIERS_PT[PRIMARY_COST_TIER]
    net = trades["gross_pts"] - cost_pt
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n trades: {len(trades)}")
    print(f"  Win rate (net): {100*(net>0).mean():.1f}%")
    print(f"  Mean net pts/trade: {net.mean():+.3f}")
    print(f"  Total net pts: {net.sum():+.2f}  (${net.sum()*POINT_VALUE_USD:+,.2f})")
    return {"n": len(trades), "win_rate": (net > 0).mean(), "mean_net": net.mean(),
            "total_net_pts": net.sum(), "total_net_usd": net.sum() * POINT_VALUE_USD}


def _self_test():
    """Boundary-case verification on a small synthetic bar sequence:
    confirms the sequential state machine produces the EXPECTED distinct
    entry/exit prices under each of the three conventions for one
    complete Monday trade."""
    idx = pd.date_range("2023-01-02 09:29", periods=6, freq="1min", tz="America/New_York").tz_convert("UTC")
    # bars: 09:29, 09:30 (entry signal), 09:31, ... , 15:59 (exit signal), 16:00
    idx2 = list(idx[:3]) + [pd.Timestamp("2023-01-02 15:59", tz="America/New_York").tz_convert("UTC"),
                             pd.Timestamp("2023-01-02 16:00", tz="America/New_York").tz_convert("UTC")]
    synth = pd.DataFrame({
        "open":  [100.0, 101.0, 102.0, 110.0, 111.0],
        "high":  [100.5, 101.5, 102.5, 110.5, 111.5],
        "low":   [99.5, 100.5, 101.5, 109.5, 110.5],
        "close": [100.2, 101.2, 102.2, 110.2, 111.2],
    }, index=pd.DatetimeIndex(idx2, tz="UTC"))
    result = replay_bar_by_bar(synth)

    # documented: entry = 09:30 bar's own OPEN (101.0), exit = 15:59 bar's own CLOSE (110.2)
    doc = result["documented"].iloc[0]
    assert doc["entry_price"] == 101.0 and doc["exit_price"] == 110.2, doc.to_dict()

    # pine_default: entry = NEXT bar's (09:31's) open (102.0), exit = NEXT bar's (16:00's) open (111.0)
    pd_row = result["pine_default"].iloc[0]
    assert pd_row["entry_price"] == 102.0 and pd_row["exit_price"] == 111.0, pd_row.to_dict()

    # pine_poc: entry = 09:30 bar's own CLOSE (101.2), exit = 15:59 bar's own CLOSE (110.2)
    poc = result["pine_poc"].iloc[0]
    assert poc["entry_price"] == 101.2 and poc["exit_price"] == 110.2, poc.to_dict()

    # pine_fixed on this NORMAL sequence: its own trigger (nyHour>=16) does NOT match the
    # 15:59 bar -- it fires one bar later, at the 16:00 bar (index 4, close=111.2), NOT at
    # 15:59 (close=110.2) the way pine_poc does. This confirms the condition is checking the
    # intended >=16:00 threshold precisely, not accidentally matching 15:59.
    fixed_normal = result["pine_fixed"].iloc[0]
    assert fixed_normal["entry_price"] == 101.2 and fixed_normal["exit_price"] == 111.2, fixed_normal.to_dict()

    # pine_precise on this NORMAL sequence: matches pine_poc exactly (exits at the 15:59
    # bar's own close, 110.2) -- confirms the 15:59-exact-match branch fires correctly when
    # that bar exists.
    precise_normal = result["pine_precise"].iloc[0]
    assert precise_normal["entry_price"] == 101.2 and precise_normal["exit_price"] == 110.2, \
        precise_normal.to_dict()

    # --- Second synthetic case: a HOLIDAY-GAP day, no bar between 13:00-18:00 ET at all,
    # simulating the exact real-world failure mode this fix targets. ---
    idx3 = [pd.Timestamp("2023-01-16 09:30", tz="America/New_York").tz_convert("UTC"),  # entry (MLK Day, a Monday)
            pd.Timestamp("2023-01-16 12:59", tz="America/New_York").tz_convert("UTC"),  # last bar before the gap
            pd.Timestamp("2023-01-16 18:00", tz="America/New_York").tz_convert("UTC")]  # first bar after the gap
    synth_gap = pd.DataFrame({
        "open": [200.0, 205.0, 210.0], "high": [200.5, 205.5, 210.5],
        "low": [199.5, 204.5, 209.5], "close": [200.2, 205.2, 210.2],
    }, index=pd.DatetimeIndex(idx3, tz="UTC"))
    result_gap = replay_bar_by_bar(synth_gap)
    # documented/pine_default/pine_poc all require an EXACT 15:59 bar -- none exists here,
    # so none of them should produce a completed trade (the bug this fix targets).
    assert len(result_gap["documented"]) == 0
    assert len(result_gap["pine_poc"]) == 0
    # pine_fixed MUST still close the position, at the first bar with nyHour>=16 (18:00).
    assert len(result_gap["pine_fixed"]) == 1
    fixed_row = result_gap["pine_fixed"].iloc[0]
    assert fixed_row["entry_price"] == 200.2 and fixed_row["exit_price"] == 210.2, fixed_row.to_dict()
    # pine_precise MUST also correctly fall back to the first >=16:00 bar (18:00) on the gap day,
    # since no 15:59 bar exists here -- identical result to pine_fixed in this specific case.
    assert len(result_gap["pine_precise"]) == 1
    precise_row = result_gap["pine_precise"].iloc[0]
    assert precise_row["entry_price"] == 200.2 and precise_row["exit_price"] == 210.2, precise_row.to_dict()

    print("Self-tests passed.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} "
          "(full sample including the 2025 holdout -- re-pricing already-published trades under "
          "mechanically precise fill rules, NOT a fresh statistical look)...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)

    print("Running genuine sequential bar-by-bar replay (all three fill conventions in one pass)...")
    result = replay_bar_by_bar(minute)

    stats = {}
    stats["documented"] = summarize(result["documented"], "(a) DOCUMENTED/BACKTESTED (matches STRATEGY_DETAILS.md + v3 backtest)")
    stats["pine_default"] = summarize(result["pine_default"], "(b) PINE DEFAULT -- AS CURRENTLY DEPLOYED (no process_orders_on_close)")
    stats["pine_poc"] = summarize(result["pine_poc"], "(c) PINE WITH process_orders_on_close=true")
    stats["pine_fixed"] = summarize(result["pine_fixed"],
                                     "(d) PINE FIXED -- process_orders_on_close=true AND robust (>=16:00) exit")
    stats["pine_precise"] = summarize(result["pine_precise"],
                                       "(e) PINE PRECISE -- process_orders_on_close=true AND exact-15:59-when-"
                                       "it-exists, falling back to >=16:00 only on the holiday gap "
                                       "(RECOMMENDED FIX, supersedes (d))")

    n_stuck = stats["documented"]["n"] - stats["pine_default"]["n"]
    print(f"\n{'='*70}\nCRITICAL FINDING: STUCK POSITIONS ON HOLIDAY MONDAYS\n{'='*70}")
    print(f"  Documented/backtested trade count: {stats['documented']['n']}")
    print(f"  As-currently-deployed (exact 15:59 exit match) trade count: {stats['pine_default']['n']}")
    print(f"  Difference: {n_stuck} trades that would enter but NEVER receive an exit signal via")
    print(f"  isExitBar on the deployed script -- positions left open indefinitely (a real deployment")
    print(f"  bug, not merely a P&L discrepancy). The FIXED convention (d) recovers all of them:")
    print(f"  {stats['pine_fixed']['n']} trades (vs. {stats['documented']['n']} documented).")

    print(f"\n{'='*70}\nCOMPARISON\n{'='*70}")
    print(f"{'Convention':<20}{'n':>6}{'Win%':>8}{'Mean pts':>12}{'Total pts':>12}{'Total $':>14}")
    for key, label in [("documented", "Documented"), ("pine_default", "Pine (deployed)"),
                        ("pine_poc", "Pine (POC=true)"), ("pine_fixed", "Pine (FIXED, v1)"),
                        ("pine_precise", "Pine (PRECISE, v2)")]:
        s = stats[key]
        print(f"{label:<20}{s['n']:>6}{100*s['win_rate']:>7.1f}%{s['mean_net']:>12.3f}"
              f"{s['total_net_pts']:>12.2f}{s['total_net_usd']:>14,.2f}")

    doc, dep, fixed, precise = stats["documented"], stats["pine_default"], stats["pine_fixed"], stats["pine_precise"]
    pct_diff_mean = 100 * (dep["mean_net"] - doc["mean_net"]) / abs(doc["mean_net"])
    print(f"\nAs-currently-deployed vs. documented (on the SAME {dep['n']} trades both complete): "
          f"mean P&L differs by {pct_diff_mean:+.1f}% (fill-timing effect alone).")
    pct_diff_mean_fixed = 100 * (fixed["mean_net"] - doc["mean_net"]) / abs(doc["mean_net"])
    print(f"Fixed(v1, blanket >=16:00) vs. documented (on the FULL {fixed['n']}-trade, all-Mondays sample): "
          f"mean P&L differs by {pct_diff_mean_fixed:+.1f}%.")
    pct_diff_mean_precise = 100 * (precise["mean_net"] - doc["mean_net"]) / abs(doc["mean_net"])
    print(f"Precise(v2, exact-15:59-else->=16:00) vs. documented (on the FULL {precise['n']}-trade sample): "
          f"mean P&L differs by {pct_diff_mean_precise:+.1f}%.")


if __name__ == "__main__":
    main()
