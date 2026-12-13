"""Phase 5 -- Hypothesis UUU: short-horizon (5-minute) MBO order-flow
imbalance momentum. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_UUU_PREREGISTRATION.md`. Reuses the
already-verified trade-tape extraction and side-mapping from
`mbo_order_flow_imbalance_evidence_gathering.py` (empirically confirmed
correct via that script's own same-day premise check) -- no
re-derivation of that specific methodology risk. Dev block = full-year
2020 MBO; validation block = 2026 Jan-May MBO (the only two periods this
project's MBO corpus actually covers). Genuinely sequential trade
construction from the start. Nothing here may be adjusted based on the
result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.mbo_order_flow_imbalance_evidence_gathering import (
    dominant_outright_instrument,
    extract_trade_tape_with_side,
)

DATA_DIR = Path(__file__).resolve().parent / ".." / "data" / "mbo"
RTH_START = time(9, 30)
RTH_END = time(16, 0)
BIN_MINUTES = 5
HOLD_MINUTES = 10
MATERIALITY_FLOOR = 0.5


def files_for_range(start: date, end: date) -> dict[date, Path]:
    out = {}
    for f in sorted(DATA_DIR.glob("glbx-mdp3-mnq-mbo-*.dbn.zst")):
        d_str = f.stem.split("mbo-")[1].replace(".dbn", "")
        d = date.fromisoformat(d_str)
        if start <= d <= end:
            out[d] = f
    return out


def build_day_signals(mbo_path: Path, ohlcv_day: pd.DataFrame) -> list[dict]:
    """ohlcv_day: this trading day's own 1-minute bars (NY-time indexed columns
    already present: ny_time), sorted, RTH-filterable."""
    dominant = dominant_outright_instrument(mbo_path)
    trades = extract_trade_tape_with_side(mbo_path, dominant)
    if not trades:
        return []
    tdf = pd.DataFrame(trades, columns=["ts_event", "price", "size", "side"])
    tdf["ts"] = pd.to_datetime(tdf["ts_event"], unit="ns", utc=True).dt.tz_convert("America/New_York")
    tdf["ny_time"] = tdf["ts"].dt.time
    tdf = tdf[(tdf["ny_time"] >= RTH_START) & (tdf["ny_time"] < RTH_END)]
    if tdf.empty:
        return []
    tdf["bin"] = tdf["ts"].dt.floor(f"{BIN_MINUTES}min")

    rth = ohlcv_day[(ohlcv_day["ny_time"] >= RTH_START) & (ohlcv_day["ny_time"] < RTH_END)].sort_index().reset_index()
    rth = rth.rename(columns={rth.columns[0]: "ts"})
    rth["bin"] = rth["ts"].dt.tz_convert("America/New_York").dt.floor(f"{BIN_MINUTES}min")
    if len(rth) < BIN_MINUTES + HOLD_MINUTES + 2:
        return []

    signals = []
    last_exit_ny_ts = None
    bin_groups = tdf.groupby("bin")
    for bin_start, bin_trades in bin_groups:
        buy_vol = bin_trades.loc[bin_trades["side"] == "BID", "size"].sum()
        sell_vol = bin_trades.loc[bin_trades["side"] == "ASK", "size"].sum()
        total = buy_vol + sell_vol
        if total == 0:
            continue
        ofi = (buy_vol - sell_vol) / total

        window_bars = rth[rth["bin"] == bin_start]
        if len(window_bars) < BIN_MINUTES:
            continue
        window_end_ts = window_bars["ts"].max()
        window_low = window_bars["low"].min()
        window_high = window_bars["high"].max()

        after = rth[rth["ts"] > window_end_ts].reset_index(drop=True)
        if len(after) < HOLD_MINUTES + 1:
            continue
        if last_exit_ny_ts is not None and window_end_ts <= last_exit_ny_ts:
            continue

        direction = np.sign(ofi)
        entry_price = after.loc[0, "open"]
        stop_level = window_low if direction > 0 else window_high

        exit_price, exit_reason = None, None
        for k in range(HOLD_MINUTES):
            row = after.loc[k]
            if direction > 0 and row["low"] <= stop_level:
                exit_price, exit_reason = stop_level, "stop"
                break
            if direction < 0 and row["high"] >= stop_level:
                exit_price, exit_reason = stop_level, "stop"
                break
        if exit_price is None:
            exit_price, exit_reason = after.loc[HOLD_MINUTES - 1, "close"], "time"
            exit_ts = after.loc[HOLD_MINUTES - 1, "ts"]
        else:
            exit_ts = after.loc[k, "ts"]

        trade_return = direction * (exit_price - entry_price)
        signals.append({"bin_start": bin_start, "ofi": ofi, "abs_ofi": abs(ofi), "direction": direction,
                         "entry_price": entry_price, "exit_price": exit_price, "exit_reason": exit_reason,
                         "trade_return": trade_return})
        last_exit_ny_ts = exit_ts

    return signals


def build_block(start: date, end: date, label: str) -> pd.DataFrame:
    print(f"Loading MNQ 1-minute OHLCV for {label} ({start} -> {end})...")
    minute = load_continuous_front_month(start=start, end=end)
    minute = minute.copy()
    minute["ny_time"] = minute.index.tz_convert("America/New_York").time
    minute["ny_date"] = minute.index.tz_convert("America/New_York").date

    mbo_files = files_for_range(start, end)
    print(f"  {len(mbo_files)} MBO daily files available for {label}")

    all_signals = []
    for i, (d, path) in enumerate(sorted(mbo_files.items())):
        day_ohlcv = minute[minute["ny_date"] == d]
        if day_ohlcv.empty:
            continue
        try:
            day_signals = build_day_signals(path, day_ohlcv)
            all_signals.extend(day_signals)
        except Exception as e:
            print(f"  {d}: ERROR ({e}), skipped")
        if (i + 1) % 50 == 0:
            print(f"  ...processed {i+1}/{len(mbo_files)} days, {len(all_signals)} signals so far")

    df = pd.DataFrame(all_signals)
    print(f"  {label}: {len(df)} total qualifying-window signals")
    return df


def test_block(signals: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    subset = signals[signals["abs_ofi"] >= threshold].reset_index(drop=True)
    print(f"  Qualifying (sequential) trades: n={len(subset)} (of {len(signals)} total), threshold={threshold:.4f}")
    if len(subset) < 5:
        print("  Too few qualifying trades to test meaningfully.")
        return None, None, []

    corr = block_bootstrap_correlation(subset["abs_ofi"].tolist(), subset["trade_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 1 correlation (abs_ofi vs. trade_return): r={corr.point_estimate:+.4f}  p={corr.p_value:.4f}")

    gate2 = block_bootstrap_mean(subset["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 2 (n={len(subset)}): mean={gate2.point_estimate:+.4f}  p={gate2.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    print(f"  Stop-hit rate: {(subset['exit_reason']=='stop').mean()*100:.1f}%")
    return corr, gate2, subset["trade_return"].tolist()


def main():
    dev = build_block(date(2020, 1, 1), date(2020, 12, 31), "DEV BLOCK (2020 full year)")
    threshold = dev["abs_ofi"].quantile(0.90)
    print(f"\nFrozen top-decile |ofi| threshold (dev block): {threshold:.4f}")

    dev_corr, dev_gate2, dev_trades = test_block(dev, threshold, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr is not None and dev_corr.significant_at_05 and dev_corr.point_estimate > 0
    gate2_pass = dev_gate2 is not None and dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation, predicted POSITIVE): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev sequential cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, 2026 Jan-May, frozen threshold)")
        validation = build_block(date(2026, 1, 1), date(2026, 5, 31), "VALIDATION BLOCK (2026 Jan-May)")
        valid_corr, valid_gate2, valid_trades = test_block(validation, threshold, "GATE 3 -- VALIDATION BLOCK")
        gate3_pass = valid_corr is not None and valid_corr.significant_at_05 and valid_corr.point_estimate > 0
        print(f"\nGate 3 (validation correlation, predicted POSITIVE): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_UUU_mbo_short_horizon_ofi_mnq",
        description="Short-horizon (5-minute) MBO order-flow imbalance momentum for MNQ, small window-derived "
                    "stop -- predicted POSITIVE correlation, dev=2020 MBO full year, validation=2026 Jan-May "
                    "MBO, genuinely sequential from the start.",
        parameters={"dev_start": "2020-01-01", "dev_end": "2020-12-31", "valid_start": "2026-01-01",
                    "valid_end": "2026-05-31", "frozen_threshold": float(threshold),
                    "bin_minutes": BIN_MINUTES, "hold_minutes": HOLD_MINUTES,
                    "materiality_floor": MATERIALITY_FLOOR},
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
