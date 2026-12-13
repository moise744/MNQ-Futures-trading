"""Phase 5 -- Hypothesis T: Lunch-effect continuation, 2024 validation-block
test. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_T_PREREGISTRATION.md`. Reuses the exact
construction already specified in
`scripts/lunch_effect_interaction_evidence_gathering.py` (Discovery phase,
2020-2023), applied here to the previously-untouched 2024 validation block.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd
import statsmodels.api as sm

from engine.corpus import load_continuous_front_month
from engine.variant_budget import log_trial

MORNING_START = time(9, 30)
MORNING_END = time(11, 30)
LUNCH_END = time(13, 30)
AFTERNOON_END = time(16, 0)
N_BOOTSTRAP = 5000
BLOCK_SIZE = 5
ALPHA = 0.05


def build_days(start: date, end: date) -> pd.DataFrame:
    df = load_continuous_front_month(start=start, end=end)
    ny_index = df.index.tz_convert("America/New_York")
    frame = pd.DataFrame({"close": df["close"].to_numpy(), "high": df["high"].to_numpy(),
                          "low": df["low"].to_numpy(), "ny_time": ny_index.time, "ny_date": ny_index.date},
                         index=df.index)
    rows = []
    for ny_date, day_df in frame.groupby("ny_date"):
        morning = day_df[(day_df["ny_time"] >= MORNING_START) & (day_df["ny_time"] < MORNING_END)]
        lunch = day_df[(day_df["ny_time"] >= MORNING_END) & (day_df["ny_time"] < LUNCH_END)]
        afternoon = day_df[(day_df["ny_time"] >= LUNCH_END) & (day_df["ny_time"] <= AFTERNOON_END)]
        if len(morning) == 0 or len(lunch) == 0 or len(afternoon) == 0:
            continue
        rows.append({
            "date": ny_date,
            "morning_ret": morning["close"].iloc[-1] - morning["close"].iloc[0],
            "lunch_range": lunch["high"].max() - lunch["low"].min(),
            "afternoon_ret": afternoon["close"].iloc[-1] - afternoon["close"].iloc[0],
        })
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def main():
    print("=== Phase 5 -- Hypothesis T: lunch-effect continuation, 2024 VALIDATION BLOCK (out-of-sample) ===")
    days = build_days(date(2024, 1, 1), date(2024, 12, 31))
    print(f"  {len(days)} usable 2024 trading days")

    days["lunch_range_z"] = (days["lunch_range"] - days["lunch_range"].mean()) / days["lunch_range"].std()
    days["interaction"] = days["morning_ret"] * days["lunch_range_z"]

    X = sm.add_constant(days[["morning_ret", "lunch_range_z", "interaction"]])
    model = sm.OLS(days["afternoon_ret"], X).fit()
    point = model.params["interaction"]
    print("\nOLS point estimate:")
    print(model.summary().tables[1])

    print("\n=== Block-bootstrap significance on the interaction coefficient (frozen decision statistic) ===")
    rng = np.random.default_rng(0)
    n = len(days)
    n_blocks = int(np.ceil(n / BLOCK_SIZE))
    boot_coefs = []
    arr_morning = days["morning_ret"].to_numpy()
    arr_lunch = days["lunch_range_z"].to_numpy()
    arr_aft = days["afternoon_ret"].to_numpy()
    starts = np.arange(0, n - BLOCK_SIZE + 1)
    for _ in range(N_BOOTSTRAP):
        block_starts = rng.choice(starts, size=n_blocks, replace=True)
        idx = np.concatenate([np.arange(s, s + BLOCK_SIZE) for s in block_starts])[:n]
        m, l, a = arr_morning[idx], arr_lunch[idx], arr_aft[idx]
        inter = m * l
        Xb = sm.add_constant(np.column_stack([m, l, inter]))
        try:
            coefs = np.linalg.lstsq(Xb, a, rcond=None)[0]
            boot_coefs.append(coefs[3])
        except Exception:
            continue
    boot_coefs = np.array(boot_coefs)
    p_value = 2 * min((boot_coefs >= 0).mean(), (boot_coefs <= 0).mean())
    ci_low, ci_high = np.percentile(boot_coefs, [2.5, 97.5])
    print(f"  Interaction coefficient: {point:+.4f}, block-bootstrap p={p_value:.4f}, "
          f"CI=[{ci_low:+.4f},{ci_high:+.4f}]")

    significant = p_value < ALPHA
    correctly_signed = point < 0
    supported = significant and correctly_signed
    if not significant:
        decision, reason = "NOT SUPPORTED", f"p={p_value:.4f} >= {ALPHA}"
    elif not correctly_signed:
        decision, reason = "NOT SUPPORTED (wrong-signed)", f"p={p_value:.4f} < {ALPHA} but coefficient is positive, not negative"
    else:
        decision, reason = "SUPPORTED", f"p={p_value:.4f} < {ALPHA} and coefficient is negative, as predicted"

    print(f"\n=== DECISION: H_T {decision} ===")
    print(f"  Reason: {reason}")

    trial = log_trial(
        hypothesis_id="H_T_lunch_effect_continuation_2024_validation",
        description="Lunch-effect continuation (quiet-lunch-conditioned morning-to-afternoon trend resumption), "
                    "interaction regression, tested for the first time as a frozen Phase 5 decision rule on the "
                    "2024 validation block (out-of-sample from all prior Discovery-phase exploration on 2020-2023)",
        parameters={"morning_window": "9:30-11:30 ET", "lunch_window": "11:30-13:30 ET",
                    "afternoon_window": "13:30-16:00 ET", "block_size": BLOCK_SIZE, "alpha": ALPHA},
        fold_or_split="2024 validation block",
        phase="5",
        n_bets=len(days),
        sharpe_ratio=None,
        return_series=days["afternoon_ret"].tolist(),
        return_series_horizon="afternoon_session",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
