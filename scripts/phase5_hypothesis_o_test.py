"""Phase 5 — Hypothesis O test. Implements
`reports/PHASE5_HYPOTHESIS_O_PREREGISTRATION.md` EXACTLY as specified --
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
from engine.features.rsi import resample_5min_causal, rsi
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon
from engine.features.structural_breaks import cusum_filter_with_direction
from engine.variant_budget import log_trial

BLOCK_SIZE = 30
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
MATERIALITY_POINTS = 2.0
N_BOOTSTRAP = 5000
RSI_PERIOD = 14
RSI_OVERBOUGHT = 80.0
RSI_OVERSOLD = 20.0
NEWS_EXCLUSION_WINDOW = pd.Timedelta(minutes=10)


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close = df["close"]
    print(f"  {len(close):,} 1-minute bars")

    print("\nStep 1: resampling to causal 5-minute bars and computing RSI(14)...")
    bars_5m = resample_5min_causal(close)
    rsi_5m = rsi(bars_5m, period=RSI_PERIOD)
    print(f"  {len(bars_5m):,} 5-minute bars, {rsi_5m.notna().sum():,} with a valid RSI")

    print("\nStep 2: detecting fresh-crossing RSI(80/20) extremes...")
    rsi_valid = rsi_5m.dropna()
    prev = rsi_valid.shift(1)
    short_fresh = rsi_valid.index[(rsi_valid >= RSI_OVERBOUGHT) & (prev < RSI_OVERBOUGHT)]
    long_fresh = rsi_valid.index[(rsi_valid <= RSI_OVERSOLD) & (prev > RSI_OVERSOLD)]
    print(f"  {len(short_fresh)} fresh overbought crossings (short), "
          f"{len(long_fresh)} fresh oversold crossings (long)")

    print("\nStep 3: computing CUSUM shock events (same threshold convention as Hypothesis G)...")
    log_returns = np.log(close).diff().dropna()
    threshold = float(log_returns.std() * 2)
    print(f"  CUSUM threshold (2 std of 2020-2023 1-minute log returns, this window only): {threshold:.6f}")
    events = cusum_filter_with_direction(log_returns, threshold)
    shock_ts = pd.DatetimeIndex(sorted(ts for ts, _ in events))
    print(f"  {len(shock_ts)} CUSUM shock events detected")

    def has_nearby_shock(signal_ts: pd.Timestamp) -> bool:
        window_start = signal_ts - NEWS_EXCLUSION_WINDOW
        pos_lo = shock_ts.searchsorted(window_start, side="left")
        pos_hi = shock_ts.searchsorted(signal_ts, side="right")
        return pos_hi > pos_lo

    short_clean = [ts for ts in short_fresh if not has_nearby_shock(ts)]
    long_clean = [ts for ts in long_fresh if not has_nearby_shock(ts)]
    print(f"  After news-shock exclusion: {len(short_clean)} short, {len(long_clean)} long "
          f"({len(short_fresh) - len(short_clean)} short and {len(long_fresh) - len(long_clean)} long "
          f"signals dropped)")

    print("\nStep 4: mapping signal timestamps to 1-minute entry bars...")
    close_index = close.index
    signal_ts = list(short_clean) + list(long_clean)
    sides = [-1] * len(short_clean) + [1] * len(long_clean)  # REVERSAL: short after overbought, long after oversold

    entry_ts, entry_side = [], []
    for ts, s in zip(signal_ts, sides):
        pos = close_index.searchsorted(ts, side="left")
        if pos < len(close_index):
            entry_ts.append(close_index[pos])
            entry_side.append(s)
    signal_idx = pd.DatetimeIndex(entry_ts)
    side = pd.Series(entry_side, index=signal_idx)
    print(f"  {len(signal_idx)} signals mapped to 1-minute entry bars")

    pool = compute_bar_markouts(signal_idx, side, close, HORIZONS)
    print(f"  {len(pool)} markouts computed")

    close_arr = close.to_numpy()
    baseline_by_horizon = {label: float(np.mean(close_arr[h:] - close_arr[:-h])) for label, h in HORIZONS.items()}

    print("\n=== Fresh-crossing RSI reversal (news-excluded) vs. unconditional baseline ===")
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
        hypothesis_id="H_O_fresh_crossing_rsi_reversal_news_excluded",
        description="Phase 5 Hypothesis O: fresh-crossing 5-minute RSI(80/20) reversal, excluding bars "
                     "coincident with a 1-minute CUSUM shock (video_transcripts catalog entry 2, FFMA)",
        parameters={"rsi_period": RSI_PERIOD, "cusum_threshold": threshold, "block_size": BLOCK_SIZE,
                    "horizons": HORIZONS, "news_exclusion_window_minutes": 10},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(pool),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool, "30m"),
        return_series_horizon="30m",
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_O_PREREGISTRATION.md Section 6) ===")
    qualifying = []
    for label in HORIZONS:
        res = results[label]
        excess = res.point_estimate - baseline_by_horizon[label]
        if res.significant_at_05 and res.point_estimate > 0 and excess >= MATERIALITY_POINTS:
            qualifying.append(label)
    supported = len(qualifying) >= 2
    print(f"  H_O: qualifying horizons = {qualifying} -> "
          f"{'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
