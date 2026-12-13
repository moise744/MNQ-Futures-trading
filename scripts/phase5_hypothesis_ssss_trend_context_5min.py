"""Phase 5 -- Hypothesis SSSS: RRRR's own frozen multi-timeframe trend-
context construction, with a 5-minute forward horizon replacing RRRR's
own 10-minute horizon -- a genuine statistical-power increase (roughly
doubling the number of independent, non-overlapping observations per
day), not a re-specification chasing significance. Implements EXACTLY
the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_SSSS_PREREGISTRATION.md`. RTH-only, same-day
computation, genuinely sequential (non-overlapping) observations.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
TREND_WINDOW = 60
SLOPE_LAG = 10
FORWARD_MINUTES = 5  # the ONLY change from RRRR (was 10)


def build_observations(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        min_required = TREND_WINDOW + SLOPE_LAG + FORWARD_MINUTES + 1
        if n < min_required:
            continue
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()

        sma = pd.Series(closes).rolling(TREND_WINDOW).mean().to_numpy()

        last_kept_i = -1
        for i in range(TREND_WINDOW + SLOPE_LAG, n - FORWARD_MINUTES):
            if i <= last_kept_i:
                continue
            if np.isnan(sma[i]) or np.isnan(sma[i - SLOPE_LAG]):
                continue

            trend_sign = np.sign(sma[i] - sma[i - SLOPE_LAG])
            bar_move = closes[i] - opens[i]
            bar_sign = np.sign(bar_move)
            if trend_sign == 0 or bar_sign == 0:
                continue

            forward_return = closes[i + FORWARD_MINUTES] - closes[i]
            counter_trend = bool(bar_sign != trend_sign)

            rows.append({"trading_date": d, "bar_idx": i, "bar_move": bar_move,
                         "trend_sign": trend_sign, "counter_trend": counter_trend,
                         "forward_return": forward_return})
            last_kept_i = i + FORWARD_MINUTES - 1

    return pd.DataFrame(rows)


def test_group(obs: pd.DataFrame, label: str, predicted_negative: bool):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n={len(obs)}")
    if len(obs) < 30:
        print("  Too few observations to test meaningfully.")
        return None, False

    result = block_bootstrap_correlation(
        obs["bar_move"].tolist(), obs["forward_return"].tolist(),
        block_size=5, n_bootstrap=5000, seed=0,
    )
    print(f"  r={result.point_estimate:+.4f}  CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  "
          f"p={result.p_value:.4f}")
    significant = result.p_value < 0.05
    correctly_signed = (result.point_estimate < 0) if predicted_negative else True
    print(f"  significant={significant}, correctly_signed={correctly_signed}")
    return result, significant and correctly_signed


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    print("Loading RTH-only 1-minute bars...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    print("Building observations (60-min trend context + 5-min forward return)...")
    dev_obs = build_observations(dev_rth)
    dev_counter = dev_obs[dev_obs["counter_trend"]]
    dev_aligned = dev_obs[~dev_obs["counter_trend"]]

    print("\n" + "=" * 70)
    print("GATE 1 -- DEV BLOCK -- PRIMARY CLAIM: counter-trend bars, predicted NEGATIVE (reversion)")
    print("=" * 70)
    dev_counter_result, gate1_pass = test_group(dev_counter, "Counter-trend group (PRIMARY)", predicted_negative=True)
    print("\n(For context only, not a gate) Trend-aligned group:")
    test_group(dev_aligned, "Trend-aligned group (context)", predicted_negative=False)

    print(f"\nGate 1: {'PASS' if gate1_pass else 'FAIL'}")

    valid_counter = None
    gate2_pass = False
    if gate1_pass:
        print("\n" + "=" * 70)
        print("GATE 2 -- VALIDATION BLOCK (2024) -- counter-trend group")
        print("=" * 70)
        valid_rth = build_rth_bars(VALID_START, VALID_END)
        valid_obs = build_observations(valid_rth)
        valid_counter = valid_obs[valid_obs["counter_trend"]]
        valid_counter_result, gate2_pass = test_group(valid_counter, "Counter-trend group (validation)", predicted_negative=True)
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED (raw edge)" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_pnl = (-np.sign(dev_counter["bar_move"]) * dev_counter["forward_return"]).tolist()
    valid_pnl = (-np.sign(valid_counter["bar_move"]) * valid_counter["forward_return"]).tolist() if valid_counter is not None else None
    logged_series = valid_pnl if valid_pnl is not None else dev_pnl

    trial = log_trial(
        hypothesis_id="H_SSSS_trend_context_reversion_5min_mnq",
        description="RRRR's own frozen multi-timeframe (60-min) trend-context reversion construction, "
                    "with a 5-minute forward horizon replacing RRRR's own 10-minute horizon -- a genuine "
                    "statistical-power increase (roughly doubling non-overlapping observations per day), "
                    "not a re-specification chasing significance, disclosed explicitly in advance. "
                    "Eleventh hypothesis under the MNQ Scalping Edge Discovery sub-direction "
                    "(RESEARCH_RULES.md 0.25).",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "trend_window": TREND_WINDOW, "slope_lag": SLOPE_LAG,
                    "forward_minutes": FORWARD_MINUTES, "block_size": 5},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_counter) if valid_counter is None else len(dev_counter) + len(valid_counter),
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="5min_counter_trend_reversion",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
