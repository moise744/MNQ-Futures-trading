"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis MM: EUR/USD vs
GBP/USD cross-pair relative-value mean reversion.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_MM_PREREGISTRATION.md`. A
genuinely new mechanism CLASS for this track -- every prior hypothesis
tested a single pair against an external or within-pair predictor; this
tests the relationship BETWEEN two pairs directly (a classic pairs-
trading/statistical-arbitrage construction), never tested on this track
before. No new data needed -- both EUR/USD and GBP/USD are already-owned
Dukascopy corpora.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample
from engine.fxgold_gbpusd_variant_budget import log_trial

ALPHA = 0.05
LOOKBACK_DAYS = 20
ZSCORE_WINDOW_DAYS = 252
FORWARD_DAYS = 20

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_daily_returns(symbol: str, load_start: str, load_end: str) -> pd.DataFrame:
    minute = load_range(symbol, load_start, load_end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["close"]).reset_index(drop=True)
    log_close = np.log(daily["close"].to_numpy())
    daily["ret"] = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    return daily[["date_only", "ret"]].dropna().reset_index(drop=True)


def build_dataset(start: str, end: str) -> pd.DataFrame:
    load_start = str(max(pd.to_datetime(start) - pd.Timedelta(days=420), pd.Timestamp("2008-01-01")))  # burn-in for 252d z-score + 20d lookback, clamped to corpus start
    load_end = str(pd.to_datetime(end) + pd.Timedelta(days=40))       # room for 20d forward window

    eur = build_daily_returns("eurusd", load_start, load_end).rename(columns={"ret": "eur_ret"})
    gbp = build_daily_returns("gbpusd", load_start, load_end).rename(columns={"ret": "gbp_ret"})
    merged = eur.merge(gbp, on="date_only", how="inner").sort_values("date_only").reset_index(drop=True)

    merged["rel_ret"] = merged["eur_ret"] - merged["gbp_ret"]

    # Trailing 20-day rolling SUM of relative return (causal).
    merged["rel_perf_20d"] = merged["rel_ret"].rolling(LOOKBACK_DAYS, min_periods=LOOKBACK_DAYS).sum()

    # 252-day rolling z-score of that trailing relative-performance measure (causal).
    roll_mean = merged["rel_perf_20d"].rolling(ZSCORE_WINDOW_DAYS, min_periods=ZSCORE_WINDOW_DAYS).mean()
    roll_std = merged["rel_perf_20d"].rolling(ZSCORE_WINDOW_DAYS, min_periods=ZSCORE_WINDOW_DAYS).std()
    merged["z"] = (merged["rel_perf_20d"] - roll_mean) / roll_std

    # Forward 20-day relative return (the target).
    fwd_rel = merged["rel_ret"][::-1].rolling(FORWARD_DAYS, min_periods=FORWARD_DAYS).sum()[::-1]
    merged["fwd_rel_ret"] = fwd_rel.shift(-1)  # forward window starts the day AFTER the z-score is known

    merged = merged[(merged["date_only"] >= pd.Timestamp(start)) & (merged["date_only"] <= pd.Timestamp(end))]
    return merged.dropna(subset=["z", "fwd_rel_ret"]).reset_index(drop=True)


def run_gate(df: pd.DataFrame, label: str):
    res = block_bootstrap_correlation(
        df["z"].tolist(), df["fwd_rel_ret"].tolist(), block_size=5, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  n={res.n_observations}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    return res


def main():
    print("Loading EUR/USD and GBP/USD daily returns for cross-pair relative-value mean-reversion test...")
    print(f"Predictor: {LOOKBACK_DAYS}d trailing relative return (EUR-GBP), {ZSCORE_WINDOW_DAYS}d rolling z-score")
    print(f"Target: {FORWARD_DAYS}d forward relative return (EUR-GBP)")

    print("\n" + "=" * 78)
    print(f"GATE 1 -- Development block ({DEV_START} to {DEV_END})")
    print("=" * 78)
    dev_df = build_dataset(DEV_START, DEV_END)
    dev_res = run_gate(dev_df, "Development 2008-2021")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate < 0  # predicted NEGATIVE (mean reversion)
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print(f"GATE 2 -- Validation block ({VAL_START} to {VAL_END}), reported for transparency")
    print("=" * 78)
    val_df = build_dataset(VAL_START, VAL_END)
    val_res = run_gate(val_df, "Validation 2022-2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate < 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_MM RESULT: EUR/USD vs GBP/USD relative-value mean reversion")
    print("=" * 78)
    print(f"Dev:  n={dev_res.n_observations}, r={dev_res.point_estimate:+.4f}, p={dev_res.p_value:.4f}")
    print(f"Val:  n={val_res.n_observations}, r={val_res.point_estimate:+.4f}, p={val_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_GBPUSD_MM {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_MM_eurgbp_relative_value",
        description="EUR/USD vs GBP/USD cross-pair relative-value mean reversion -- a genuinely new mechanism "
                    "CLASS for this track (pairs-trading/statistical-arbitrage, testing the relationship "
                    "BETWEEN two pairs directly, not a single pair vs an external/within-pair predictor), "
                    "20d trailing relative performance z-scored over 252d vs 20d forward relative return, "
                    "raw-edge test, no new data",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative", "lookback_days": LOOKBACK_DAYS,
            "zscore_window_days": ZSCORE_WINDOW_DAYS, "forward_days": FORWARD_DAYS,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split=f"{DEV_START}..{DEV_END} development block",
        phase="5",
        n_bets=dev_res.n_observations,
        sharpe_ratio=None,
        return_series=dev_df["fwd_rel_ret"].tolist(),
        return_series_horizon="20d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
