"""Phase 10 -- H_S (Value Area Breakdown Reversion): Replay Validation,
applying the same rigor as `monday_rth_replay_validation.py` (RESEARCH_RULES.md
v17.304-17.309) to this project's other live MNQ strategy, per the
owner's own explicit instruction to apply the same completion standard
to H_S and "all findings we have so far for MNQ."

Tests whether the DEPLOYED Pine Script's own execution model (a manual
`low <= entryStopLevel` check, evaluated once per completed daily bar,
combined with `process_orders_on_close=true`) actually reproduces the
DOCUMENTED/Python research's own stop-fill assumption (an exact fill at
the computed stop level, `scripts/hs_corrected_tradelevel_stats.py`'s own
`pnl = -stop_dist` convention) -- or whether it introduces a fill-price
discrepancy on stopped-out trades, analogous in kind (though a different
mechanism) to Monday-RTH's own two Pine-deployment bugs.

The time-exit path (5 trading days, exit at that day's own close) is NOT
in question here -- both conventions agree exactly on that path, verified
below, since Pine's process_orders_on_close=true genuinely achieves a
same-bar-close fill for a bar-close-evaluated condition (unlike Monday-
RTH's own clock-triggered entry, which Pine's strategy() framework could
never achieve exactly). Only the STOP-EXIT fill price is in question.

Budget-free Stage 2/Phase 10 diagnostic/correction work -- not logged
against the (already exhausted) MNQ variant budget.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.phase8_hypothesis_s_atr_stop_comparison import wilder_atr, ATR_PERIOD, ATR_MULTIPLE, \
    STOP_BUFFER_POINTS, POINT_VALUE_USD
from scripts.phase8_hypothesis_s_full_correction_retest import MIN_GAP

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2023, 12, 31)
HOLD_BARS = 5


def build_signals(profile: pd.DataFrame) -> pd.DataFrame:
    profile = profile.copy()
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    closes, highs, lows = profile["close"].to_numpy(), profile["high"].to_numpy(), profile["low"].to_numpy()
    profile["atr"] = wilder_atr(highs, lows, closes, ATR_PERIOD)

    raw = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw["row_idx"] = raw["date_only"].map(idx_by_date)
    sel, last = [], -np.inf
    for _, row in raw.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            sel.append(row)
            last = row["row_idx"]
    eff = pd.DataFrame(sel).reset_index(drop=True).dropna(subset=["atr"])
    return eff, profile


def replay(eff: pd.DataFrame, profile: pd.DataFrame, stop_col: str) -> pd.DataFrame:
    """A genuine sequential replay: for each entry, walk forward day-by-day
    (mirroring how Pine actually processes bars one at a time) through the
    holding window, checking the stop on each subsequent day in order,
    computing fill prices under THREE conventions simultaneously:
      - documented: stop hit -> exit exactly at entryStopLevel (the Python
        research's own assumption); else day-5 close.
      - pine_manual: stop hit (checked once per completed bar) -> exit at
        THAT bar's own close (matching process_orders_on_close=true
        applied to a manual strategy.close() call -- the CURRENTLY
        DEPLOYED Pine logic); else day-5 close.
      - pine_stop_order: stop hit -> exit at the WORSE of entryStopLevel or
        that day's own open (a gap-through-the-stop is filled at the open,
        not magically at the stop level -- matching a genuine Pine
        strategy.exit(stop=...) order's own real-world semantics); else
        day-5 close. This is the PROPOSED FIX's own expected behavior.
    """
    highs = profile["high"].to_numpy()
    lows = profile["low"].to_numpy()
    closes = profile["close"].to_numpy()
    opens = profile["open"].to_numpy() if "open" in profile.columns else None
    n_days = len(profile)

    rows = []
    for _, bet in eff.iterrows():
        i0 = int(bet["row_idx"])
        stop_level = float(bet[stop_col])
        entry_close = float(bet["close"])
        exit_doc = exit_manual = exit_stoporder = None
        exit_day_offset = None
        for offset in range(1, HOLD_BARS + 1):
            i = i0 + offset
            if i >= n_days:
                break
            if lows[i] <= stop_level:
                exit_doc = stop_level
                exit_manual = closes[i]
                if opens is not None and opens[i] <= stop_level:
                    exit_stoporder = opens[i]
                else:
                    exit_stoporder = stop_level
                exit_day_offset = offset
                break
        if exit_doc is None:
            i = i0 + HOLD_BARS
            if i >= n_days:
                continue  # insufficient forward data, matches eff's own dropna(fwd_ret_5d) exclusion
            exit_doc = exit_manual = exit_stoporder = closes[i]
            exit_day_offset = HOLD_BARS

        rows.append({
            "date": bet["date_only"], "entry_close": entry_close, "stop_level": stop_level,
            "exit_day_offset": exit_day_offset, "was_stopped": exit_day_offset < HOLD_BARS,
            "gross_documented": exit_doc - entry_close,
            "gross_pine_manual": exit_manual - entry_close,
            "gross_pine_stoporder": exit_stoporder - entry_close,
        })
    return pd.DataFrame(rows)


def summarize(trades: pd.DataFrame, col: str, label: str) -> dict:
    net = trades[col]  # gross only here -- costs applied separately where needed
    print(f"\n{'='*74}\n{label}\n{'='*74}")
    print(f"  n trades: {len(trades)}   Stopped out: {trades['was_stopped'].sum()} "
          f"({100*trades['was_stopped'].mean():.1f}%)")
    print(f"  Win rate: {100*(net>0).mean():.1f}%")
    print(f"  Mean gross pts/trade: {net.mean():+.3f}")
    print(f"  Total gross pts: {net.sum():+.2f}  (${net.sum()*POINT_VALUE_USD:+,.2f})")
    return {"n": len(trades), "mean": net.mean(), "total_pts": net.sum(),
            "total_usd": net.sum() * POINT_VALUE_USD}


def _self_test():
    """Boundary-case verification with a small synthetic day-by-day sequence."""
    profile = pd.DataFrame({
        "date_only": pd.date_range("2023-01-02", periods=8, freq="B"),
        "open":  [100, 99, 90, 70, 71, 72, 73, 74],
        "high":  [101, 100, 91, 71, 72, 73, 74, 75],
        "low":   [99, 88, 60, 69, 70, 71, 72, 73],
        "close": [100, 89, 65, 70, 71, 72, 73, 74],
        "val":   [95, 94, 93, 92, 91, 90, 89, 88],
        "row_idx": range(8),
    })
    # Case A: entry on day 0 (close=100), stop_level=85. Day 1 (idx 1) low=88 > 85: no stop.
    # Day 2 (idx 2) low=60 <= 85: STOPPED. open[2]=90 > 85 (no gap through) -> stoporder fills at 85 (the stop
    # level itself); manual fills at close[2]=65 (much worse); documented fills at exactly 85.
    eff_a = pd.DataFrame([{"date_only": "case_a", "row_idx": 0, "close": 100, "stop_col_test": 85}])
    result_a = replay(eff_a, profile, "stop_col_test")
    row = result_a.iloc[0]
    assert row["exit_day_offset"] == 2, row.to_dict()
    assert row["was_stopped"] == True
    assert row["gross_documented"] == 85 - 100 == -15, row.to_dict()
    assert row["gross_pine_manual"] == 65 - 100 == -35, row.to_dict()
    assert row["gross_pine_stoporder"] == 85 - 100 == -15, row.to_dict()

    # Case B: entry on day 0 (close=100), stop_level=95. Day 1 (idx 1) low=88 <= 95: STOPPED immediately.
    # open[1]=99 > 95 (no gap through) -> stoporder fills at 95; manual fills at close[1]=89.
    eff_b = pd.DataFrame([{"date_only": "case_b", "row_idx": 0, "close": 100, "stop_col_test": 95}])
    result_b = replay(eff_b, profile, "stop_col_test")
    row = result_b.iloc[0]
    assert row["exit_day_offset"] == 1, row.to_dict()
    assert row["gross_documented"] == 95 - 100 == -5, row.to_dict()
    assert row["gross_pine_manual"] == 89 - 100 == -11, row.to_dict()
    assert row["gross_pine_stoporder"] == 95 - 100 == -5, row.to_dict()

    # Case C: entry on day 3 (close=70), stop_level=71 -- a GAP-THROUGH case: day 4 (idx 4) open=71,
    # low=70 <= 71: stopped. open[4]=71 <= 71 (gapped through, technically at-the-level not below) ->
    # stoporder fills at open=71 (the worse-of-open-or-stop rule; here open==stop so identical either way).
    eff_c = pd.DataFrame([{"date_only": "case_c", "row_idx": 3, "close": 70, "stop_col_test": 71}])
    result_c = replay(eff_c, profile, "stop_col_test")
    row = result_c.iloc[0]
    assert row["exit_day_offset"] == 1, row.to_dict()
    assert row["gross_pine_stoporder"] == 71 - 70 == 1, row.to_dict()

    # Case D: no stop hit at all in 5 days -> time exit at day 5's own close.
    profile_d = pd.DataFrame({
        "date_only": pd.date_range("2023-02-01", periods=8, freq="B"),
        "open": [200]*8, "high": [205]*8, "low": [195]*8, "close": [201, 202, 203, 204, 205, 206, 207, 208],
        "val": [190]*8, "row_idx": range(8),
    })
    eff_d = pd.DataFrame([{"date_only": "case_d", "row_idx": 0, "close": 201, "stop_col_test": 100}])
    result_d = replay(eff_d, profile_d, "stop_col_test")
    row = result_d.iloc[0]
    assert row["exit_day_offset"] == 5, row.to_dict()
    assert row["was_stopped"] == False
    assert row["gross_documented"] == 206 - 201 == 5, row.to_dict()
    assert row["gross_documented"] == row["gross_pine_manual"] == row["gross_pine_stoporder"], row.to_dict()

    print("Self-tests passed.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END}, "
          "rebuilding the daily Value Area profile (corrected construction)...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    # build_corrected_ohlc_profile doesn't capture "open" -- add it directly for the stop-order convention.
    m = minute.copy()
    ny_date = m.index.tz_convert("America/New_York").date
    from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile as _b  # noqa
    # Recompute trading_date the same way build_corrected_ohlc_profile does, to attach "open".
    from scripts.phase8_hypothesis_s_full_correction_retest import HOLIDAY_MERGE_DATES
    ny_weekday = m.index.tz_convert("America/New_York").to_series(index=m.index).dt.weekday.to_numpy()
    adjusted_date = np.array(ny_date, dtype=object).copy()
    for i in np.where(ny_weekday == 6)[0]:
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adjusted_date)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date
    opens_by_date = m.groupby("trading_date")["open"].first()
    profile["open"] = profile["date_only"].map(opens_by_date)

    eff, profile = build_signals(profile)
    print(f"Effective bets: {len(eff)}")

    print("\n" + "#" * 74)
    print("ATR STOP (the only viable design, per STRATEGY_DETAILS.md section 5)")
    print("#" * 74)
    eff_atr = eff.copy()
    eff_atr["stop_atr"] = eff_atr["close"] - ATR_MULTIPLE * eff_atr["atr"]
    tr_atr = replay(eff_atr, profile, "stop_atr")

    stats = {}
    stats["documented"] = summarize(tr_atr, "gross_documented",
                                     "(a) DOCUMENTED -- Python research's own assumption "
                                     "(exact fill at the computed stop level)")
    stats["pine_manual"] = summarize(tr_atr, "gross_pine_manual",
                                      "(b) PINE AS CURRENTLY DEPLOYED -- manual close-check, "
                                      "fills at the STOPPED DAY's own close")
    stats["pine_stoporder"] = summarize(tr_atr, "gross_pine_stoporder",
                                         "(c) PINE WITH A REAL STOP ORDER (proposed fix) -- fills at the "
                                         "stop level, or the day's own open if it gapped through")

    print(f"\n{'='*74}\nCOMPARISON (ATR stop, gross, n={len(tr_atr)})\n{'='*74}")
    for key, label in [("documented", "Documented"), ("pine_manual", "Pine (deployed, manual)"),
                        ("pine_stoporder", "Pine (stop order, proposed)")]:
        s = stats[key]
        print(f"{label:<32}{s['n']:>6}{s['mean']:>12.3f}{s['total_pts']:>12.2f}{s['total_usd']:>14,.2f}")

    doc_mean, manual_mean, sto_mean = stats["documented"]["mean"], stats["pine_manual"]["mean"], \
        stats["pine_stoporder"]["mean"]
    print(f"\nPine (deployed) vs. documented: mean differs by "
          f"{100*(manual_mean-doc_mean)/abs(doc_mean):+.1f}% "
          f"({(manual_mean-doc_mean)*POINT_VALUE_USD:+,.2f}$/trade)")
    print(f"Pine (stop order, proposed fix) vs. documented: mean differs by "
          f"{100*(sto_mean-doc_mean)/abs(doc_mean):+.1f}% "
          f"({(sto_mean-doc_mean)*POINT_VALUE_USD:+,.2f}$/trade)")

    stopped = tr_atr[tr_atr["was_stopped"]]
    print(f"\nOn STOPPED trades only (n={len(stopped)}):")
    doc_s = stopped["gross_documented"].mean()
    man_s = stopped["gross_pine_manual"].mean()
    sto_s = stopped["gross_pine_stoporder"].mean()
    print(f"  documented mean: {doc_s:+.2f}pt   pine_manual mean: {man_s:+.2f}pt   "
          f"pine_stoporder mean: {sto_s:+.2f}pt")
    gap_through = (stopped["gross_pine_stoporder"] != (stopped["stop_level"] - stopped["entry_close"])).sum() \
        if "stop_level" in stopped.columns else None
    print(f"  Trades where the day gapped through the stop at the open (worse fill even under the "
          f"proposed fix): {gap_through} of {len(stopped)}")


if __name__ == "__main__":
    main()
