"""Phase 5 -- Hypothesis HHHH: MBO large single-trade ("block")
continuation. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_HHHH_PREREGISTRATION.md`. Reuses the
already-verified trade-tape extraction and side-mapping from
`mbo_order_flow_imbalance_evidence_gathering.py`, and the MBO
file-discovery / block-building scaffolding from
`phase5_hypothesis_uuu_mbo_short_horizon_ofi.py` -- no re-derivation of
either already-verified piece. Dev block = full-year 2020 MBO;
validation block = 2026 Jan-May MBO. Genuinely sequential trade
construction from the start. Nothing here may be adjusted based on the
result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.mbo_order_flow_imbalance_evidence_gathering import (
    dominant_outright_instrument,
    extract_trade_tape_with_side,
)
from scripts.phase5_hypothesis_uuu_mbo_short_horizon_ofi import files_for_range

RTH_START = time(9, 30)
RTH_END = time(16, 0)
HOLD_MINUTES = 10
MATERIALITY_FLOOR = 0.5


def build_day_candidates(mbo_path: Path, ohlcv_day: pd.DataFrame) -> list[dict]:
    """Every individual RTH trade this day, with its own size/side/entry-bar
    context resolved -- threshold filtering happens later, at test time,
    matching this project's own established freeze-then-filter convention
    (SSS/GGGG/UUU)."""
    dominant = dominant_outright_instrument(mbo_path)
    trades = extract_trade_tape_with_side(mbo_path, dominant)
    if not trades:
        return []
    tdf = pd.DataFrame(trades, columns=["ts_event", "price", "size", "side"])
    tdf["ts"] = pd.to_datetime(tdf["ts_event"], unit="ns", utc=True).dt.tz_convert("America/New_York")
    tdf["ny_time"] = tdf["ts"].dt.time
    tdf = tdf[(tdf["ny_time"] >= RTH_START) & (tdf["ny_time"] < RTH_END)]
    tdf = tdf[tdf["side"].isin(["BID", "ASK"])]
    if tdf.empty:
        return []

    rth = ohlcv_day[(ohlcv_day["ny_time"] >= RTH_START) & (ohlcv_day["ny_time"] < RTH_END)].sort_index().reset_index()
    rth = rth.rename(columns={rth.columns[0]: "ts"})
    if len(rth) < HOLD_MINUTES + 2:
        return []
    rth["ts"] = rth["ts"].dt.tz_convert("America/New_York")

    candidates = []
    last_exit_ts = None
    for _, tr in tdf.sort_values("ts").iterrows():
        if last_exit_ts is not None and tr["ts"] <= last_exit_ts:
            continue
        # Locate the 1-minute bar containing this trade, and the next bar for entry.
        containing = rth[rth["ts"] <= tr["ts"]]
        if containing.empty:
            continue
        bar_idx = containing.index[-1]
        entry_idx = bar_idx + 1
        if entry_idx + HOLD_MINUTES >= len(rth):
            continue

        direction = 1.0 if tr["side"] == "BID" else -1.0  # BID=buy-initiated, ASK=sell-initiated (verified mapping)
        signal_bar = rth.loc[bar_idx]
        entry_price = rth.loc[entry_idx, "open"]
        stop_level = signal_bar["low"] if direction > 0 else signal_bar["high"]

        if (direction > 0 and entry_price <= stop_level) or (direction < 0 and entry_price >= stop_level):
            continue

        exit_price, exit_reason, exit_ts = None, None, None
        for k in range(HOLD_MINUTES):
            row = rth.loc[entry_idx + k]
            if direction > 0 and row["low"] <= stop_level:
                exit_price, exit_reason, exit_ts = stop_level, "stop", row["ts"]
                break
            if direction < 0 and row["high"] >= stop_level:
                exit_price, exit_reason, exit_ts = stop_level, "stop", row["ts"]
                break
        if exit_price is None:
            last_row = rth.loc[entry_idx + HOLD_MINUTES - 1]
            exit_price, exit_reason, exit_ts = last_row["close"], "time", last_row["ts"]

        trade_return = direction * (exit_price - entry_price)
        candidates.append({"trade_ts": tr["ts"], "size": tr["size"], "direction": direction,
                            "entry_price": entry_price, "exit_price": exit_price,
                            "exit_reason": exit_reason, "trade_return": trade_return})
        last_exit_ts = exit_ts

    return candidates


def build_block(start: date, end: date, label: str) -> pd.DataFrame:
    print(f"Loading MNQ 1-minute OHLCV for {label} ({start} -> {end})...")
    minute = load_continuous_front_month(start=start, end=end)
    minute = minute.copy()
    minute["ny_time"] = minute.index.tz_convert("America/New_York").time
    minute["ny_date"] = minute.index.tz_convert("America/New_York").date

    mbo_files = files_for_range(start, end)
    print(f"  {len(mbo_files)} MBO daily files available for {label}")

    all_candidates = []
    for i, (d, path) in enumerate(sorted(mbo_files.items())):
        day_ohlcv = minute[minute["ny_date"] == d]
        if day_ohlcv.empty:
            continue
        try:
            day_candidates = build_day_candidates(path, day_ohlcv)
            all_candidates.extend(day_candidates)
        except Exception as e:
            print(f"  {d}: ERROR ({e}), skipped")
        if (i + 1) % 50 == 0:
            print(f"  ...processed {i+1}/{len(mbo_files)} days, {len(all_candidates)} candidates so far")

    df = pd.DataFrame(all_candidates)
    print(f"  {label}: {len(df)} total RTH trade candidates")
    return df


def test_block(candidates: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    if candidates.empty:
        print("  No candidates at all.")
        return None, []
    subset = candidates[candidates["size"] >= threshold].reset_index(drop=True)
    print(f"  Qualifying (sequential, large-trade) trades: n={len(subset)} (of {len(candidates)} total), "
          f"threshold={threshold:.1f} contracts")
    if len(subset) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None, []

    gate = block_bootstrap_mean(subset["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate (mean, predicted POSITIVE): mean={gate.point_estimate:+.4f}  p={gate.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate.point_estimate > MATERIALITY_FLOOR else 'short'}")
    print(f"  Stop-hit rate: {(subset['exit_reason']=='stop').mean()*100:.1f}%")
    return gate, subset["trade_return"].tolist()


def main():
    dev = build_block(date(2020, 1, 1), date(2020, 12, 31), "DEV BLOCK (2020 full year)")
    threshold = dev["size"].quantile(0.99)
    print(f"\nFrozen 99th-percentile RTH trade-size threshold (dev block): {threshold:.1f} contracts")

    dev_gate, dev_trades = test_block(dev, threshold, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_gate is not None and dev_gate.significant_at_05 and dev_gate.point_estimate > 0
    gate2_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean, predicted POSITIVE, p<0.05): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, 2026 Jan-May, frozen threshold)")
        validation = build_block(date(2026, 1, 1), date(2026, 5, 31), "VALIDATION BLOCK (2026 Jan-May)")
        valid_gate, valid_trades = test_block(validation, threshold, "GATE 3 -- VALIDATION BLOCK")
        gate3_pass = valid_gate is not None and valid_gate.significant_at_05 and valid_gate.point_estimate > 0
        print(f"\nGate 3 (validation mean, predicted POSITIVE, p<0.05): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_HHHH_mbo_large_trade_continuation_mnq",
        description="MBO large single-trade ('block') continuation for MNQ -- individual-event signal (top 1% "
                    "RTH trade size, dev-block-frozen threshold), genuinely distinct from UUU's own windowed "
                    "5-minute OFI aggregate. Predicted POSITIVE (continuation in the trade's own aggressor "
                    "direction), bar-derived tight stop, dev=2020 MBO full year, validation=2026 Jan-May MBO, "
                    "genuinely sequential from the start.",
        parameters={"dev_start": "2020-01-01", "dev_end": "2020-12-31", "valid_start": "2026-01-01",
                    "valid_end": "2026-05-31", "frozen_size_threshold": float(threshold),
                    "hold_minutes": HOLD_MINUTES, "materiality_floor": MATERIALITY_FLOOR},
        fold_or_split="mbo_dev_2020_then_validation_2026_jan_may",
        phase="5",
        n_bets=len(dev_trades) if valid_trades is None else len(dev_trades) + len(valid_trades),
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="10_minute_sequential",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
