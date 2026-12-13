"""Shared, budget-free (RESEARCH_RULES.md 0.14/0.20) infrastructure for the
comprehensive decision-support characterization of the 5 executable
MNQ Scalping Edge Discovery candidates (H_DDDDDD, H_EEEEEE, H_FFFFFF,
H_HHHHHH, H_IIIIII) plus the 2 raw-edge signals they derive from
(H_CCCCCC, H_GGGGGG). Does NOT modify any frozen hypothesis's own
construction -- every signal population, stop, and hold parameter below
is reused byte-for-byte from that hypothesis's own already-closed script,
including the DEV/VALIDATION-WINDOW-SEPARATE construction each original
script actually used (build_rth_bars called once per window, never a
single continuous 2020-2024 build) -- this matters because the very start
of each window has no prior-day history from before that window began,
so a continuous rebuild would silently create a handful of extra touches
the original, already-validated trade population never had. Verified:
this module's own n for every candidate now exactly matches each
hypothesis's own already-reported dev+validation trade count.

NOT logged against the MNQ variant budget -- pure characterization,
building toward a candidate-selection decision, not a new trial.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.phase5_hypothesis_aaaaaa_zzzzz_magnitude_filtered_execution import build_daily_atr
from scripts.phase5_hypothesis_iiiiii_top_tercile_overshoot_execution import compute_overshoot
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.prior_day_high_low_reversion_evidence_gathering import build_daily_levels, find_first_touches

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
POINT_VALUE_USD = 2.0  # 1 MNQ point = $2/contract

# Every candidate's own frozen (stop_mult, hold_minutes) design, reused verbatim.
CANDIDATE_PARAMS = {
    "DDDDDD": {"stop_mult": 1.5, "hold_minutes": 30, "signal": "unconditioned"},
    "EEEEEE": {"stop_mult": 0.5, "hold_minutes": 30, "signal": "unconditioned"},
    "FFFFFF": {"stop_mult": 0.5, "hold_minutes": 10, "signal": "unconditioned"},
    "HHHHHH": {"stop_mult": 0.5, "hold_minutes": 10, "signal": "confirmed"},
    "IIIIII": {"stop_mult": 0.5, "hold_minutes": 10, "signal": "top_tercile"},
}


def _load_rth_with_ts(start: date, end: date) -> pd.DataFrame:
    """build_rth_bars, plus the bar's own real UTC timestamp preserved as a
    column (needed once trading_date-grouped frames are reset_index'd)."""
    rth = build_rth_bars(start, end)
    rth = rth.copy()
    rth["ts_utc"] = rth.index
    return rth


def _confirmed_subset(rth: pd.DataFrame, touches: pd.DataFrame) -> pd.DataFrame:
    """H_HHHHHH's own confirmed_touches: restrict to overshoot>0, PRESERVING
    touch_bar/touch_price/level_type/date so build_enriched_trades can use
    them for entry (H_GGGGGG's own characterization-only version drops
    these columns -- this is HHHHHH's own execution-ready version)."""
    rows = []
    for _, touch in touches.iterrows():
        d = touch["date"]
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time").reset_index(drop=True)
        touch_bar = int(touch["touch_bar"])
        if touch_bar >= len(day_bars):
            continue
        direction = 1.0 if touch["level_type"] == "resistance" else -1.0
        touch_close = day_bars.iloc[touch_bar]["close"]
        overshoot = direction * (touch_close - touch["touch_price"])
        if overshoot <= 0:
            continue
        row = touch.to_dict()
        row["overshoot"] = overshoot  # propagate so downstream (e.g. realistic-entry characterization) can use it
        rows.append(row)
    return pd.DataFrame(rows) if rows else touches.iloc[0:0].copy()


def _signal_population_for_window(rth: pd.DataFrame, signal: str, frozen_tercile_threshold=None):
    """Rebuild the exact touch population for ONE already-loaded window's
    RTH bars, matching 'unconditioned' (H_CCCCCC/DDDDDD/EEEEEE/FFFFFF),
    'confirmed' (H_HHHHHH), or 'top_tercile' (H_IIIIII)."""
    daily = build_daily_levels(rth)
    all_touches = find_first_touches(rth, daily)
    if signal == "unconditioned":
        return all_touches
    if signal == "confirmed":
        return _confirmed_subset(rth, all_touches)
    if signal == "top_tercile":
        overshoot_df = compute_overshoot(rth, all_touches)
        if frozen_tercile_threshold is None:
            frozen_tercile_threshold = float(overshoot_df["overshoot"].quantile(2 / 3))
        top = overshoot_df[overshoot_df["overshoot"] >= frozen_tercile_threshold].copy()
        return top, frozen_tercile_threshold
    raise ValueError(signal)


PATH_SNAPSHOT_MINUTES = [1, 2, 3, 5, 10]


def build_enriched_trades(rth: pd.DataFrame, touches: pd.DataFrame, atr_by_date: pd.Series,
                           stop_mult: float, hold_minutes: int, use_confirmation_close: bool = False) -> pd.DataFrame:
    """Reproduces each candidate's own exact entry/stop/exit logic
    (byte-for-byte identical decision rule to H_DDDDDD/H_EEEEEE/H_FFFFFF/
    H_HHHHHH/H_IIIIII's own build_trades), while ADDITIONALLY tracking:
    real entry/exit UTC timestamps, MAE, MFE, time-to-MAE, time-to-MFE,
    touch_bar (for cross-candidate signal-overlap identification), and
    minute-by-minute aligned-path snapshots at PATH_SNAPSHOT_MINUTES
    offsets (for front-loading-of-profit analysis) -- none of which
    affects the trade's own entry/stop/exit decision, only what is
    RECORDED about it.

    use_confirmation_close=True (section-9 execution-realism variant
    ONLY, never used for the primary/frozen reconstruction): entries for
    touches carrying a positive 'overshoot' are shifted to the touch bar's
    OWN CLOSE (the earliest price actually observable in real time once a
    confirmation condition is satisfied) instead of the theoretical
    touch_price -- descriptive only, computed and reported SEPARATELY
    from every frozen hypothesis's own already-closed result."""
    rows = []
    for d, day_touches in touches.groupby("date"):
        atr = atr_by_date.get(d)
        if atr is None or pd.isna(atr) or atr <= 0:
            continue
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time").reset_index(drop=True)
        day_touches = day_touches.sort_values("touch_bar")

        last_exit_bar = -1
        for _, touch in day_touches.iterrows():
            touch_bar = int(touch["touch_bar"])
            if touch_bar <= last_exit_bar:
                continue
            if touch_bar + hold_minutes >= len(day_bars):
                continue

            direction = 1.0 if touch["level_type"] == "resistance" else -1.0
            theoretical_entry = touch["touch_price"]
            entry_price = theoretical_entry
            overshoot_val = touch.get("overshoot", np.nan)
            if use_confirmation_close and pd.notna(overshoot_val) and overshoot_val > 0:
                entry_price = theoretical_entry + direction * overshoot_val
            stop_distance = stop_mult * atr
            stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance

            window = day_bars.iloc[touch_bar:touch_bar + hold_minutes + 1].reset_index(drop=True)
            exit_price, exit_reason, exit_offset = None, None, None
            aligned_path = []
            for i, bar in window.iterrows():
                aligned_close = direction * (bar["close"] - entry_price)
                aligned_path.append(aligned_close)
                if exit_price is None:
                    if direction > 0 and bar["low"] <= stop_level:
                        exit_price, exit_reason, exit_offset = stop_level, "stop", i
                    elif direction < 0 and bar["high"] >= stop_level:
                        exit_price, exit_reason, exit_offset = stop_level, "stop", i
            if exit_price is None:
                exit_offset = hold_minutes
                exit_price, exit_reason = window.iloc[exit_offset]["close"], "time"
            exit_bar = touch_bar + exit_offset

            realized_path = aligned_path[: exit_offset + 1]
            mae = min(realized_path) if realized_path else 0.0
            mfe = max(realized_path) if realized_path else 0.0
            time_to_mae = int(np.argmin(realized_path)) if realized_path else 0
            time_to_mfe = int(np.argmax(realized_path)) if realized_path else 0

            trade_return = direction * (exit_price - entry_price)
            entry_ts = window.iloc[0]["ts_utc"]
            exit_ts = window.iloc[exit_offset]["ts_utc"]

            row = {
                "date": d, "level_type": touch["level_type"], "direction": direction,
                "touch_bar": touch_bar, "theoretical_entry": theoretical_entry, "entry_price": entry_price,
                "stop_distance": stop_distance, "stop_level": stop_level,
                "exit_price": exit_price, "exit_reason": exit_reason, "trade_return": trade_return,
                "entry_ts": entry_ts, "exit_ts": exit_ts, "holding_minutes": exit_offset,
                "mae": mae, "mfe": mfe, "time_to_mae": time_to_mae, "time_to_mfe": time_to_mfe,
                "overshoot": overshoot_val,
            }
            for m in PATH_SNAPSHOT_MINUTES:
                offset = min(m, exit_offset)
                row[f"path_{m}m"] = realized_path[offset]
            rows.append(row)
            last_exit_bar = exit_bar

    trades = pd.DataFrame(rows)
    if len(trades):
        trades = trades.sort_values("entry_ts").reset_index(drop=True)
    return trades


_CANDIDATE_CACHE: dict[str, pd.DataFrame] = {}


def build_candidate(name: str) -> pd.DataFrame:
    """DEV-window and VALIDATION-window built and reconstructed SEPARATELY
    (matching each hypothesis's own main(), which never pools the two
    windows into one continuous build), then concatenated -- the resulting
    n exactly matches each hypothesis's own already-reported dev+validation
    trade count. Cached (this module is reused across ~20 report sections)."""
    if name in _CANDIDATE_CACHE:
        return _CANDIDATE_CACHE[name].copy()

    params = CANDIDATE_PARAMS[name]
    all_trades = []
    frozen_threshold = None
    for label, start, end in [("dev", DEV_START, DEV_END), ("validation", VALID_START, VALID_END)]:
        rth = _load_rth_with_ts(start, end)
        atr = build_daily_atr(rth)
        if params["signal"] == "top_tercile":
            touches, threshold_used = _signal_population_for_window(rth, "top_tercile", frozen_threshold)
            if label == "dev":
                frozen_threshold = threshold_used
        else:
            touches = _signal_population_for_window(rth, params["signal"])
        trades = build_enriched_trades(rth, touches, atr, params["stop_mult"], params["hold_minutes"])
        trades["window"] = label
        all_trades.append(trades)

    out = pd.concat(all_trades, ignore_index=True).sort_values("entry_ts").reset_index(drop=True)
    out["candidate"] = name
    _CANDIDATE_CACHE[name] = out
    return out.copy()


def build_candidate_realistic_entry(name: str) -> pd.DataFrame:
    """Section-9 execution-realism companion to build_candidate: IDENTICAL
    signal population, stop multiple, and hold minutes -- the ONLY change
    is entering confirmed touches (overshoot>0) at the touch bar's own
    close instead of the theoretical touch_price (see
    build_enriched_trades' own use_confirmation_close docstring). Only
    meaningful for 'confirmed' (H_HHHHHH) and 'top_tercile' (H_IIIIII)
    signals -- for 'unconditioned' (H_DDDDDD/EEEEEE/FFFFFF) this returns
    an IDENTICAL result to build_candidate, since there is no confirmation
    delay to begin with (touch_price IS the realistic resting-order fill)."""
    params = CANDIDATE_PARAMS[name]
    all_trades = []
    frozen_threshold = None
    for label, start, end in [("dev", DEV_START, DEV_END), ("validation", VALID_START, VALID_END)]:
        rth = _load_rth_with_ts(start, end)
        atr = build_daily_atr(rth)
        if params["signal"] == "top_tercile":
            touches, threshold_used = _signal_population_for_window(rth, "top_tercile", frozen_threshold)
            if label == "dev":
                frozen_threshold = threshold_used
        else:
            touches = _signal_population_for_window(rth, params["signal"])
        trades = build_enriched_trades(rth, touches, atr, params["stop_mult"], params["hold_minutes"],
                                        use_confirmation_close=True)
        trades["window"] = label
        all_trades.append(trades)
    out = pd.concat(all_trades, ignore_index=True).sort_values("entry_ts").reset_index(drop=True)
    out["candidate"] = name
    return out


_RAW_EDGE_CACHE: dict[str, pd.DataFrame] = {}


def build_raw_edge_series(name: str) -> pd.DataFrame:
    """For H_CCCCCC ('unconditioned') and H_GGGGGG ('confirmed') -- the
    RAW, un-executed 30-minute-forward touch measurement (no stop, no
    early exit, no same-day overlap-skip), for section-10-style
    frequency-vs-edge-strength comparison against the executed designs.
    Also built dev+validation-window-separate, matching each raw
    hypothesis's own construction."""
    if name in _RAW_EDGE_CACHE:
        return _RAW_EDGE_CACHE[name].copy()

    all_out = []
    for label, start, end in [("dev", DEV_START, DEV_END), ("validation", VALID_START, VALID_END)]:
        rth = _load_rth_with_ts(start, end)
        daily = build_daily_levels(rth)
        all_touches = find_first_touches(rth, daily)
        overshoot_df = compute_overshoot(rth, all_touches)
        merged = overshoot_df.merge(
            all_touches[["date", "level_type", "touch_bar", "aligned_move"]],
            on=["date", "level_type", "touch_bar"], how="left",
        )
        merged["continuation_move"] = -merged["aligned_move"]
        if name == "unconditioned":
            out = merged
        elif name == "confirmed":
            out = merged[merged["overshoot"] > 0]
        else:
            raise ValueError(name)
        out = out.copy()
        out["window"] = label
        all_out.append(out)

    combined = pd.concat(all_out, ignore_index=True)
    combined["candidate"] = name
    combined["trade_return"] = combined["continuation_move"]
    combined = combined.sort_values("date").reset_index(drop=True)
    _RAW_EDGE_CACHE[name] = combined
    return combined.copy()


_CALENDAR_CACHE = {}


def full_trading_calendar() -> pd.Series:
    """All distinct RTH trading dates across the dev+validation windows
    (2020-01-01 -> 2024-12-31), sorted. Cached -- this is the universe
    against which 'no-trade day' and 'trades per day' statistics are
    computed (not just days that happen to have a trade)."""
    if "cal" not in _CALENDAR_CACHE:
        dev = _load_rth_with_ts(DEV_START, DEV_END)
        valid = _load_rth_with_ts(VALID_START, VALID_END)
        dates = sorted(set(dev["trading_date"].unique()) | set(valid["trading_date"].unique()))
        _CALENDAR_CACHE["cal"] = pd.Series(dates)
    return _CALENDAR_CACHE["cal"]


VIX_PATH = None  # resolved lazily below to avoid a hard import-order dependency


def load_daily_vix() -> pd.DataFrame:
    """Daily VIX close, reusing H_XXXX's own already-established data path
    (RESEARCH_RULES.md 0.11 -- data reuse, not a new hypothesis). Returned with a
    plain datetime.date 'date' column for merging onto trade dates."""
    global VIX_PATH
    if VIX_PATH is None:
        from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH as _VP
        VIX_PATH = _VP
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix = vix.rename(columns={"observation_date": "date", "VIXCLS": "vix_close"})
    vix["date"] = vix["date"].dt.date
    return vix[["date", "vix_close"]]


if __name__ == "__main__":
    cal = full_trading_calendar()
    print(f"Full trading calendar: {len(cal)} RTH days, {cal.min()} -> {cal.max()}")
    for name in CANDIDATE_PARAMS:
        t = build_candidate(name)
        n_dev = (t["window"] == "dev").sum()
        n_val = (t["window"] == "validation").sum()
        print(f"{name}: n={len(t)} (dev={n_dev}, validation={n_val})  mean={t['trade_return'].mean():+.2f}pt  "
              f"date range {t['date'].min()} -> {t['date'].max()}")
    for name in ["unconditioned", "confirmed"]:
        r = build_raw_edge_series(name)
        n_dev = (r["window"] == "dev").sum()
        n_val = (r["window"] == "validation").sum()
        print(f"RAW-{name}: n={len(r)} (dev={n_dev}, validation={n_val})  mean={r['trade_return'].mean():+.2f}pt")
