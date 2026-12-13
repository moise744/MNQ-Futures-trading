"""Phase 5 -- Hypothesis JJJJ: MBO large-trade CLUSTER continuation.
Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_JJJJ_PREREGISTRATION.md`. Reuses the
already-verified trade-tape extraction and side-mapping from
`mbo_order_flow_imbalance_evidence_gathering.py`, the MBO file-discovery
scaffolding from `phase5_hypothesis_uuu_mbo_short_horizon_ofi.py`, and
HHHH's own frozen-threshold/entry/stop/hold conventions (RESEARCH_RULES.md 0.11
reuse) -- but tests a genuinely distinct signal: a RUN of 3+ same-side
large trades within a 3-minute chain, not a single large trade (HHHH),
directly addressing HHHH's own disclosed outlier-fragility
(PHASE10_HYPOTHESIS_HHHH_CPCV_ROBUSTNESS.md).

ENGINEERING NOTE: each day's raw MBO file is parsed EXACTLY ONCE (its
lightweight ts/size/side trade tape is cached in memory) -- the global
99th-percentile threshold and the cluster-signal/candidate construction
are both derived from that single cached pass, never re-reading a file.
An earlier draft of this script re-parsed every file twice (once for
threshold discovery, once for signal construction) and took ~50+ minutes
without finishing a full year; this single-pass-then-cache design is a
pure implementation optimization, not a change to the frozen construction
(RESEARCH_RULES.md 0.20 -- the threshold definition, cluster rule, entry/stop/hold
logic, and decision rule are all byte-for-byte identical to the frozen
pre-registration).

Dev block = full-year 2020 MBO; validation block = 2026 Jan-May MBO.
Genuinely sequential trade construction from the start. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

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
CLUSTER_SIZE = 3
MAX_GAP_MINUTES = 3.0


def find_cluster_signals(large_trades: pd.DataFrame) -> pd.DataFrame:
    """Scan a day's own chronologically-sorted large-trade subset for runs
    of CLUSTER_SIZE consecutive same-side trades, each within
    MAX_GAP_MINUTES of the previous one in the run. Returns one row per
    triggered cluster (at the moment the Nth trade completes it), never
    re-triggering on later trades of the same already-completed cluster."""
    large_trades = large_trades.sort_values("ts").reset_index(drop=True)
    signals = []
    run_side, run_len, last_ts = None, 0, None
    for _, row in large_trades.iterrows():
        gap_ok = last_ts is None or (row["ts"] - last_ts).total_seconds() / 60.0 <= MAX_GAP_MINUTES
        if row["side"] == run_side and gap_ok:
            run_len += 1
        else:
            run_side, run_len = row["side"], 1
        last_ts = row["ts"]
        if run_len == CLUSTER_SIZE:
            signals.append(row)
            run_side, run_len, last_ts = None, 0, None
    return pd.DataFrame(signals) if signals else pd.DataFrame(columns=large_trades.columns)


def load_day_trade_tape(mbo_path: Path) -> pd.DataFrame | None:
    """Parse a day's raw MBO file EXACTLY ONCE, returning its lightweight
    RTH ts/size/side trade tape (or None if empty). Cached by the caller
    so this is never invoked twice for the same file."""
    dominant = dominant_outright_instrument(mbo_path)
    trades = extract_trade_tape_with_side(mbo_path, dominant)
    if not trades:
        return None
    tdf = pd.DataFrame(trades, columns=["ts_event", "price", "size", "side"])
    tdf["ts"] = pd.to_datetime(tdf["ts_event"], unit="ns", utc=True).dt.tz_convert("America/New_York")
    tdf["ny_time"] = tdf["ts"].dt.time
    tdf = tdf[(tdf["ny_time"] >= RTH_START) & (tdf["ny_time"] < RTH_END)]
    tdf = tdf[tdf["side"].isin(["BID", "ASK"])]
    return tdf[["ts", "size", "side"]] if not tdf.empty else None


def build_candidates_from_cached_day(tdf: pd.DataFrame, threshold: float, ohlcv_day: pd.DataFrame) -> list[dict]:
    """Cluster-signal + entry/stop/hold simulation from an already-cached
    day's own trade tape -- no file I/O here."""
    large = tdf[tdf["size"] >= threshold]
    if large.empty:
        return []
    cluster_signals = find_cluster_signals(large)
    if cluster_signals.empty:
        return []

    rth = ohlcv_day[(ohlcv_day["ny_time"] >= RTH_START) & (ohlcv_day["ny_time"] < RTH_END)].sort_index().reset_index()
    rth = rth.rename(columns={rth.columns[0]: "ts"})
    if len(rth) < HOLD_MINUTES + 2:
        return []
    rth["ts"] = rth["ts"].dt.tz_convert("America/New_York")

    candidates = []
    last_exit_ts = None
    for _, tr in cluster_signals.sort_values("ts").iterrows():
        if last_exit_ts is not None and tr["ts"] <= last_exit_ts:
            continue
        containing = rth[rth["ts"] <= tr["ts"]]
        if containing.empty:
            continue
        bar_idx = containing.index[-1]
        entry_idx = bar_idx + 1
        if entry_idx + HOLD_MINUTES >= len(rth):
            continue

        direction = 1.0 if tr["side"] == "BID" else -1.0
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


def load_and_cache_block(start: date, end: date, label: str) -> tuple[dict, pd.DataFrame, np.ndarray]:
    """Single pass: parse every day's raw MBO file exactly once, caching
    its lightweight trade tape, and load the matching 1-minute OHLCV.
    Returns (cache dict of date->trade_tape, ohlcv frame, array of all
    trade sizes for threshold computation)."""
    print(f"Loading MNQ 1-minute OHLCV for {label} ({start} -> {end})...")
    minute = load_continuous_front_month(start=start, end=end)
    minute = minute.copy()
    minute["ny_time"] = minute.index.tz_convert("America/New_York").time
    minute["ny_date"] = minute.index.tz_convert("America/New_York").date

    mbo_files = files_for_range(start, end)
    print(f"  {len(mbo_files)} MBO daily files available for {label} -- parsing each exactly once...")

    cache = {}
    all_sizes = []
    for i, (d, path) in enumerate(sorted(mbo_files.items())):
        try:
            tdf = load_day_trade_tape(path)
        except Exception as e:
            print(f"  {d}: ERROR ({e}), skipped")
            tdf = None
        if tdf is not None:
            cache[d] = tdf
            all_sizes.append(tdf["size"].to_numpy())
        if (i + 1) % 50 == 0:
            print(f"  ...parsed {i+1}/{len(mbo_files)} days")

    sizes = np.concatenate(all_sizes) if all_sizes else np.array([])
    print(f"  {label}: {len(cache)} days cached, {len(sizes):,} total RTH trades")
    return cache, minute, sizes


def run_block(cache: dict, minute: pd.DataFrame, threshold: float, label: str):
    all_candidates = []
    for i, (d, tdf) in enumerate(sorted(cache.items())):
        day_ohlcv = minute[minute["ny_date"] == d]
        if day_ohlcv.empty:
            continue
        all_candidates.extend(build_candidates_from_cached_day(tdf, threshold, day_ohlcv))

    df = pd.DataFrame(all_candidates)
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    if df.empty or "trade_return" not in df.columns:
        print("  No qualifying cluster signals.")
        return None, []
    print(f"  Qualifying cluster-signal trades: n={len(df)}")
    gate = block_bootstrap_mean(df["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate (mean, predicted POSITIVE): mean={gate.point_estimate:+.4f}  p={gate.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate.point_estimate > MATERIALITY_FLOOR else 'short'}")
    print(f"  Stop-hit rate: {(df['exit_reason']=='stop').mean()*100:.1f}%")
    return gate, df["trade_return"].tolist()


def main():
    dev_cache, dev_minute, dev_sizes = load_and_cache_block(date(2020, 1, 1), date(2020, 12, 31), "DEV BLOCK (2020 full year)")
    threshold = float(np.quantile(dev_sizes, 0.99))
    print(f"\nFrozen 99th-percentile RTH trade-size threshold (dev block): {threshold:.1f} contracts")

    dev_gate, dev_trades = run_block(dev_cache, dev_minute, threshold, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_gate is not None and dev_gate.significant_at_05 and dev_gate.point_estimate > 0
    gate2_pass = dev_gate is not None and dev_gate.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev mean, predicted POSITIVE, p<0.05): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, 2026 Jan-May, frozen threshold)")
        val_cache, val_minute, _ = load_and_cache_block(date(2026, 1, 1), date(2026, 5, 31), "VALIDATION BLOCK (2026 Jan-May)")
        valid_gate, valid_trades = run_block(val_cache, val_minute, threshold, "GATE 3 -- VALIDATION BLOCK")
        gate3_pass = valid_gate is not None and valid_gate.significant_at_05 and valid_gate.point_estimate > 0
        print(f"\nGate 3 (validation mean, predicted POSITIVE, p<0.05): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_JJJJ_mbo_large_trade_cluster_continuation_mnq",
        description="MBO large-trade CLUSTER continuation for MNQ -- requires 3+ same-side large trades "
                    "(99th-pctile dev-frozen threshold) within a 3-minute chain before triggering, directly "
                    "addressing HHHH's own disclosed CPCV outlier-fragility (a single large trade's own "
                    "predictive content is noisy/outlier-sensitive) with a structurally more robust "
                    "multi-trade reconfirmation requirement. First hypothesis under the MNQ Scalping Edge "
                    "Discovery sub-direction (RESEARCH_RULES.md 0.25) -- Boris/Kathy-informed (reconfirmation/'double "
                    "zip'/pyramiding-into-continuity themes) but an original, independently-specified "
                    "construction, not a reimplementation of any named BK system. Predicted POSITIVE "
                    "(continuation in the cluster's own shared direction), bar-derived tight stop, dev=2020 "
                    "MBO full year, validation=2026 Jan-May MBO, genuinely sequential from the start.",
        parameters={"dev_start": "2020-01-01", "dev_end": "2020-12-31", "valid_start": "2026-01-01",
                    "valid_end": "2026-05-31", "frozen_size_threshold": float(threshold),
                    "cluster_size": CLUSTER_SIZE, "max_gap_minutes": MAX_GAP_MINUTES,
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
