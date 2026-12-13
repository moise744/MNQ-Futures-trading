"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis S: FOMC decision-vs-
minutes magnitude comparison.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_S_PREREGISTRATION.md`. Minutes
release dates computed as meeting_date + 21 days (the Fed's own modern
3-week-fixed release policy, spot-verified once this session), restricted
to 2011-01-01 onward per the disclosed pre-2011 schedule incompatibility.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample
from engine.fxgold_usdjpy_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "usdjpy"
BLOCK_SIZE = 5
FOMC_CSV = "data/external_macro/fomc_meeting_dates.csv"
MINUTES_LAG_DAYS = 21

DEV_START, DEV_END = "2011-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def two_day_reactions_for_dates(daily: pd.DataFrame, event_dates: set) -> list:
    dates = daily["date_only"].tolist()
    opens = daily["open"].to_numpy()
    closes = daily["close"].to_numpy()
    n = len(daily)
    vals = []
    for i in range(n - 2):
        d0 = pd.Timestamp(dates[i]).normalize()
        if d0 in event_dates:
            vals.append(abs(np.log(closes[i + 2]) - np.log(opens[i])))
    return vals


def run_gate(daily: pd.DataFrame, decision_dates: set, minutes_dates: set, label: str):
    decision_vals = two_day_reactions_for_dates(daily, decision_dates)
    minutes_vals = two_day_reactions_for_dates(daily, minutes_dates)

    res = block_bootstrap_difference(
        decision_vals, minutes_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  FOMC decision days: n={len(decision_vals)}, mean |2d reaction|={np.mean(decision_vals):.6f}")
    print(f"  FOMC minutes days: n={len(minutes_vals)}, mean |2d reaction|={np.mean(minutes_vals):.6f}")
    print(f"  Difference (decision - minutes): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")
    return res


def main():
    fomc = pd.read_csv(FOMC_CSV)
    fomc["decision_date"] = pd.to_datetime(fomc["fomc_statement_date"]).dt.normalize()
    fomc["minutes_date"] = fomc["decision_date"] + pd.Timedelta(days=MINUTES_LAG_DAYS)
    print(f"FOMC calendar: {len(fomc)} meetings total. Minutes dates computed as decision + "
          f"{MINUTES_LAG_DAYS} days.")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2011-2021)")
    print("=" * 78)
    dev_daily = build_daily(DEV_START, DEV_END)
    dev_fomc = fomc[(fomc["decision_date"] >= DEV_START) & (fomc["decision_date"] <= DEV_END)]
    dev_decision = set(dev_fomc["decision_date"])
    dev_minutes = set(dev_fomc["minutes_date"])
    dev_res = run_gate(dev_daily, dev_decision, dev_minutes, "Development 2011-2021")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate > 0
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_daily = build_daily(VAL_START, VAL_END)
    val_fomc = fomc[(fomc["decision_date"] >= VAL_START) & (fomc["decision_date"] <= VAL_END)]
    val_decision = set(val_fomc["decision_date"])
    val_minutes = set(val_fomc["minutes_date"])
    val_res = run_gate(val_daily, val_decision, val_minutes, "Validation 2022-2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate > 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_USDJPY_S RESULT: FOMC decision-vs-minutes magnitude comparison")
    print("=" * 78)
    print(f"Dev:  diff={dev_res.point_estimate:+.6f}, p={dev_res.p_value:.4f}")
    print(f"Val:  diff={val_res.point_estimate:+.6f}, p={val_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_USDJPY_S {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    dev_decision_vals = two_day_reactions_for_dates(dev_daily, dev_decision)
    dev_minutes_vals = two_day_reactions_for_dates(dev_daily, dev_minutes)
    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_S_fomc_decision_vs_minutes_magnitude",
        description="FOMC decision day vs corresponding minutes-release day (computed as decision+21 days, "
                    "the Fed's own modern 3-week-fixed release policy), |2-day price reaction|, "
                    "block_bootstrap_difference -- first central-bank-communication-TYPE hypothesis in this "
                    "track (staleness/information-content, not meeting tier), raw-edge test",
        parameters={
            "alpha": ALPHA, "predicted_sign": "positive", "block_size": BLOCK_SIZE,
            "minutes_lag_days": MINUTES_LAG_DAYS,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2011-2021 development block (Fed 3-week-release-policy-era-driven, disclosed departure)",
        phase="5",
        n_bets=len(dev_decision_vals) + len(dev_minutes_vals),
        sharpe_ratio=None,
        return_series=dev_decision_vals + dev_minutes_vals,
        return_series_horizon="2d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
