"""Phase 5 — Hypothesis L test. Implements
`reports/PHASE5_HYPOTHESIS_L_PREREGISTRATION.md` EXACTLY as specified —
every definition, threshold, and decision rule was fixed before this script
was written or run. Do not adjust anything here based on the results it
produces; a change after seeing output requires a new, separately logged
trial per the pre-registration's own terms.

2020-2023 development block ONLY. 2024/2025 are not touched.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.bar_markout import compute_bar_markouts
from engine.features.session_vwap import session_cumulative_vwap, session_id
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon
from engine.variant_budget import log_trial

BLOCK_SIZE = 30
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
MAX_HORIZON = max(HORIZONS.values())
MATERIALITY_POINTS = 2.0
N_BOOTSTRAP = 5000
ATR_MULTIPLE = 0.5
ATR_WINDOW = 20
WARMUP_MINUTES = 30


def build_session_daily_bars(df: pd.DataFrame, sid: pd.Series) -> pd.DataFrame:
    """Daily OHLC grouped by the SAME 23:00 UTC session boundary as the VWAP
    calculation -- not naive calendar-date resampling, which would split
    sessions at midnight UTC instead of the corpus's actual, Phase-2-audited
    reopen instant."""
    g = df.groupby(sid)
    return pd.DataFrame({
        "open": g["open"].first(),
        "high": g["high"].max(),
        "low": g["low"].min(),
        "close": g["close"].last(),
    })


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close = df["close"]
    print(f"  {len(close):,} bars")

    sid = session_id(close.index)
    vwap = session_cumulative_vwap(df["high"], df["low"], df["close"], df["volume"])
    deviation = close - vwap

    daily = build_session_daily_bars(df, sid)
    prev_close = daily["close"].shift(1)
    true_range = pd.concat([
        daily["high"] - daily["low"],
        (daily["high"] - prev_close).abs(),
        (daily["low"] - prev_close).abs(),
    ], axis=1).max(axis=1)
    atr20 = true_range.rolling(ATR_WINDOW).mean().shift(1)  # prior completed day's ATR(20), causal
    threshold_by_session = (ATR_MULTIPLE * atr20).to_dict()
    threshold = sid.map(threshold_by_session)
    print(f"  ATR(20) computed on {len(daily)} session-bounded daily bars; "
          f"{threshold.isna().sum()} bars without a valid threshold (warmup) excluded")

    session_start_ts = close.index.to_series().groupby(sid).transform("first")
    elapsed = close.index.to_series() - session_start_ts
    warmup_ok = elapsed >= pd.Timedelta(minutes=WARMUP_MINUTES)

    extended = deviation.abs() > threshold
    was_inside = (~extended).shift(1).fillna(False)
    fresh_cross = extended & was_inside & warmup_ok & threshold.notna()
    print(f"  {int(fresh_cross.sum())} fresh threshold-crossing signals detected")

    signal_idx = close.index[fresh_cross.to_numpy()]
    side = pd.Series(np.where(deviation.loc[signal_idx] > 0, -1, 1), index=signal_idx)  # reversion direction

    pool = compute_bar_markouts(signal_idx, side, close, HORIZONS)

    sid_arr = sid.to_numpy()
    idx_pos = {ts: i for i, ts in enumerate(close.index)}
    dropped_cross_session = 0
    for pm in pool:
        i = idx_pos[pm.fill_ts]
        for label, h in HORIZONS.items():
            j = i + h
            if pm.results.get(label) is not None and j < len(sid_arr) and sid_arr[j] != sid_arr[i]:
                pm.results[label] = None
                dropped_cross_session += 1
    print(f"  {len(pool)} markouts computed; {dropped_cross_session} horizon-observations dropped "
          f"(crossed a session boundary)")

    close_arr = close.to_numpy()
    baseline_by_horizon = {label: float(np.mean(close_arr[h:] - close_arr[:-h])) for label, h in HORIZONS.items()}

    print("\n=== VWAP-deviation reversion arm vs. unconditional baseline ===")
    results = {}
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        results[label] = res
        base = baseline_by_horizon[label]
        print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.4f} "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}] p={res.p_value:.3f} "
              f"baseline={base:+.4f} excess={res.point_estimate-base:+.4f}")

    log_trial(
        hypothesis_id="H_L_intraday_vwap_deviation_reversion",
        description="Phase 5 Hypothesis L: intraday reversion toward session cumulative VWAP after a "
                     "0.5xATR(20) threshold crossing (new candidate, execution-benchmark mechanism)",
        parameters={"atr_multiple": ATR_MULTIPLE, "atr_window": ATR_WINDOW, "warmup_minutes": WARMUP_MINUTES,
                    "block_size": BLOCK_SIZE, "horizons": HORIZONS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(pool),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool, "30m"),
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_L_PREREGISTRATION.md Section 5) ===")
    qualifying = []
    for label in HORIZONS:
        res = results[label]
        excess = res.point_estimate - baseline_by_horizon[label]
        if res.significant_at_05 and res.point_estimate > 0 and excess >= MATERIALITY_POINTS:
            qualifying.append(label)
    supported = len(qualifying) >= 2
    print(f"  H_L: qualifying horizons = {qualifying} -> "
          f"{'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
