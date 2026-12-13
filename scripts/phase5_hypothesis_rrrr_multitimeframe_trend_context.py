"""Phase 5 -- Hypothesis RRRR: multi-timeframe trend-context reversion. A
genuinely fresh raw-edge test (RESEARCH_RULES.md 0.16's A/B/C layering) -- does a
1-minute bar's own directional move, when it runs COUNTER to the
prevailing 60-minute trend, predict reversion more strongly than an
equivalent move running WITH that trend? Standalone test, not a wrapper
around the now-closed Bollinger-touch or efficiency-ratio signals.
Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_RRRR_PREREGISTRATION.md`. RTH-only, same-day
computation (60-minute trend resets each day), genuinely sequential
(non-overlapping) trade construction. Nothing here may be adjusted based
on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
TREND_WINDOW = 60
SLOPE_LAG = 10
FORWARD_MINUTES = 10


def build_observations(rth: pd.DataFrame) -> pd.DataFrame:
    """One row per RTH bar with a valid trend reading and forward return,
    genuinely sequential -- non-overlapping 10-minute forward windows
    within each day (skip ahead FORWARD_MINUTES bars after each kept
    observation, matching this family's own established convention)."""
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
            last_kept_i = i + FORWARD_MINUTES - 1  # sequential, non-overlapping

    return pd.DataFrame(rows)


def test_group(obs: pd.DataFrame, label: str, predicted_negative: bool):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n={len(obs)}")
    if len(obs) < 30:
        print("  Too few observations to test meaningfully.")
        return None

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
    print("Building observations (60-min trend context + 10-min forward return)...")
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

    valid_counter_result = None
    gate2_pass = False
    if gate1_pass:
        print("\n" + "=" * 70)
        print("GATE 2 -- VALIDATION BLOCK (2024) -- counter-trend group")
        print("=" * 70)
        valid_rth = build_rth_bars(VALID_START, VALID_END)
        valid_obs = build_observations(valid_rth)
        valid_counter = valid_obs[valid_obs["counter_trend"]]
        valid_counter_result, gate2_pass = test_group(valid_counter, "Counter-trend group (validation)", predicted_negative=True)
        print(f"\nGate 2: {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED (raw edge)" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    # Not logged via log_trial's own return_series mechanism until confirmed importable in this
    # environment -- see note below main() invocation.
    return dev_counter_result, valid_counter_result, gate1_pass, gate2_pass, dev_counter, valid_obs if gate1_pass else None


if __name__ == "__main__":
    from engine.variant_budget import log_trial

    dev_counter_result, valid_counter_result, gate1_pass, gate2_pass, dev_counter, valid_data = main()

    decision = "SUPPORTED (raw edge)" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    # return_series is the reversion-trade P&L: fade the bar's own direction, signed so a genuine
    # reversion shows up as a positive value (-sign(bar_move) * forward_return).
    dev_pnl = (-np.sign(dev_counter["bar_move"]) * dev_counter["forward_return"]).tolist()

    trial = log_trial(
        hypothesis_id="H_RRRR_multitimeframe_trend_context_reversion_mnq",
        description="Multi-timeframe trend-context reversion for MNQ -- a genuinely fresh raw-edge test "
                    "(RESEARCH_RULES.md 0.16 A/B/C layering, never before tried in this family): does a 1-minute "
                    "bar's own move, when counter to the prevailing 60-minute trend, predict reversion more "
                    "strongly than a trend-aligned move? Standalone test, not a wrapper around the "
                    "now-closed Bollinger-touch or efficiency-ratio signals. Tenth hypothesis under the MNQ "
                    "Scalping Edge Discovery sub-direction (RESEARCH_RULES.md 0.25). Three other candidates were "
                    "explicitly considered and rejected this same round for overlapping already-closed "
                    "work (late-session persistence vs QQQQ; liquidity-thinness vs DDDD/H_X; alternating-"
                    "bar exhaustion vs the already-4-times-attempted VVV/YYY/CCCC reversal-after-momentum "
                    "theme).",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "trend_window": TREND_WINDOW, "slope_lag": SLOPE_LAG,
                    "forward_minutes": FORWARD_MINUTES, "block_size": 5},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_counter),
        sharpe_ratio=None,
        return_series=dev_pnl,
        return_series_horizon="10min_counter_trend_reversion",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")
