"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis HH: CPI release-day
volatility impact, the third and final leg of the replication with
USD/JPY Hypothesis GG and EUR/USD Hypothesis II.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_HH_PREREGISTRATION.md`. Identical
construction (magnitude/impact comparison via block_bootstrap_difference,
no quoting-convention flip needed), reusing the already-extended
`cpi_release_dates.csv` calendar (2008-2024).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample
from engine.fxgold_gbpusd_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "gbpusd"
BLOCK_SIZE = 5
CPI_CSV = "data/external_macro/cpi_release_dates.csv"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def two_day_abs_reaction(daily: pd.DataFrame, event_dates: pd.Series) -> tuple[list, list]:
    """For each event date, the abs log return from that day's open to the
    close 2 trading days later. Returns (event_group, ordinary_group)."""
    dates = daily["date_only"].tolist()
    opens = daily["open"].to_numpy()
    closes = daily["close"].to_numpy()
    n = len(daily)

    event_set = set(pd.to_datetime(event_dates).dt.normalize())
    event_vals, ordinary_vals = [], []
    for i in range(n - 2):
        d0 = pd.Timestamp(dates[i]).normalize()
        reaction = abs(np.log(closes[i + 2]) - np.log(opens[i]))
        if d0 in event_set:
            event_vals.append(reaction)
        else:
            ordinary_vals.append(reaction)
    return event_vals, ordinary_vals


def run_gate(daily: pd.DataFrame, cpi_dates: pd.Series, label: str):
    event_vals, ordinary_vals = two_day_abs_reaction(daily, cpi_dates)
    res = block_bootstrap_difference(
        event_vals, ordinary_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  CPI days: n={len(event_vals)}, mean |2d reaction|={np.mean(event_vals):.6f}")
    print(f"  Ordinary days: n={len(ordinary_vals)}, mean |2d reaction|={np.mean(ordinary_vals):.6f}")
    print(f"  Difference (CPI - ordinary): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")
    return res


def main():
    cpi = pd.read_csv(CPI_CSV)
    cpi["release_date"] = pd.to_datetime(cpi["release_date"])
    print(f"CPI calendar: {len(cpi)} releases, {cpi['release_date'].min().date()} .. "
          f"{cpi['release_date'].max().date()}")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_daily = build_daily(DEV_START, DEV_END)
    dev_cpi = cpi[(cpi["release_date"] >= DEV_START) & (cpi["release_date"] <= DEV_END)]["release_date"]
    dev_res = run_gate(dev_daily, dev_cpi, "Development 2008-2021")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate > 0
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_daily = build_daily(VAL_START, VAL_END)
    val_cpi = cpi[(cpi["release_date"] >= VAL_START) & (cpi["release_date"] <= VAL_END)]["release_date"]
    val_res = run_gate(val_daily, val_cpi, "Validation 2022-2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate > 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_HH RESULT: CPI release-day volatility impact")
    print("=" * 78)
    print(f"Dev:  diff={dev_res.point_estimate:+.6f}, p={dev_res.p_value:.4f}")
    print(f"Val:  diff={val_res.point_estimate:+.6f}, p={val_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_GBPUSD_HH {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    dev_event_vals, dev_ordinary_vals = two_day_abs_reaction(dev_daily, dev_cpi)
    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_HH_cpi_volatility_impact",
        description="CPI release day vs ordinary day, |2-day price reaction|, block_bootstrap_difference -- "
                    "third and final leg of the replication with USDJPY-GG (decisive null) and EURUSD-II "
                    "(genuine split, strong validation-block pass), raw-edge magnitude test",
        parameters={
            "alpha": ALPHA, "predicted_sign": "positive", "block_size": BLOCK_SIZE,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=len(dev_event_vals) + len(dev_ordinary_vals),
        sharpe_ratio=None,
        return_series=dev_event_vals + dev_ordinary_vals,
        return_series_horizon="2d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
