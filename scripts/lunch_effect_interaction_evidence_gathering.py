"""Follow-up refinement of the still-open "lunch effect" candidate
(`LUNCH_EFFECT_EVIDENCE_GATHERING.md`, disposition: suggestive-not-
significant, possibly underpowered by the median-split construction).
NOT a new hypothesis, NOT a reopening of a closed candidate (0.22 doesn't
apply -- the original was never closed as falsified, it was left flagged
as possibly underpowered) -- a more statistically efficient test of the
EXACT SAME claim, replacing an arbitrary median split (which discards
information about how extreme the lunch range is) with a continuous
interaction term.

Claim (unchanged): does morning-trend's predictive power for the
afternoon session DECREASE as lunch range increases (quiet lunch = trend
resumes; volatile lunch = trend has broken down)? Tested via OLS:
afternoon_ret ~ morning_ret + lunch_range + morning_ret*lunch_range. A
negative, significant interaction coefficient supports the claim.

Data: MNQ 1-minute OHLCV, 2020-2023 development block, cash session
(09:30-16:00 ET) -- same construction as the original lunch-effect script.
Not a pre-registered hypothesis test. Block-bootstrap on the interaction
coefficient. No decision rule. Not logged against the variant budget
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from engine.corpus import load_continuous_front_month

MORNING_START = time(9, 30)
MORNING_END = time(11, 30)
LUNCH_END = time(13, 30)
AFTERNOON_END = time(16, 0)
N_BOOTSTRAP = 5000


def build_days():
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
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
    print("Loading MNQ 1-minute continuous front-month series, 2020-2023...")
    days = build_days()
    print(f"  {len(days)} usable trading days")

    # Standardize lunch_range so the interaction coefficient is interpretable (z-scored range).
    days["lunch_range_z"] = (days["lunch_range"] - days["lunch_range"].mean()) / days["lunch_range"].std()
    days["interaction"] = days["morning_ret"] * days["lunch_range_z"]

    print("\n=== OLS: afternoon_ret ~ morning_ret + lunch_range_z + morning_ret*lunch_range_z ===")
    X = sm.add_constant(days[["morning_ret", "lunch_range_z", "interaction"]])
    model = sm.OLS(days["afternoon_ret"], X).fit()
    print(model.summary().tables[1])

    print("\n=== Block-bootstrap significance on the interaction coefficient specifically "
          "(theory predicts NEGATIVE -- higher lunch range weakens the morning-afternoon link) ===")
    rng = np.random.default_rng(0)
    n = len(days)
    block_size = 5
    n_blocks = int(np.ceil(n / block_size))
    boot_coefs = []
    arr_morning = days["morning_ret"].to_numpy()
    arr_lunch = days["lunch_range_z"].to_numpy()
    arr_aft = days["afternoon_ret"].to_numpy()
    starts = np.arange(0, n - block_size + 1)
    for _ in range(N_BOOTSTRAP):
        block_starts = rng.choice(starts, size=n_blocks, replace=True)
        idx = np.concatenate([np.arange(s, s + block_size) for s in block_starts])[:n]
        m, l, a = arr_morning[idx], arr_lunch[idx], arr_aft[idx]
        inter = m * l
        Xb = sm.add_constant(np.column_stack([m, l, inter]))
        try:
            coefs = np.linalg.lstsq(Xb, a, rcond=None)[0]
            boot_coefs.append(coefs[3])
        except Exception:
            continue
    boot_coefs = np.array(boot_coefs)
    point = model.params["interaction"]
    p_value = 2 * min((boot_coefs >= 0).mean(), (boot_coefs <= 0).mean())
    ci_low, ci_high = np.percentile(boot_coefs, [2.5, 97.5])
    print(f"  Interaction coefficient: {point:+.4f}, block-bootstrap p={p_value:.4f}, "
          f"CI=[{ci_low:+.4f},{ci_high:+.4f}]")

    print("\n=== Regime breakdown by year (same OLS, per year) ===")
    days2 = days.copy()
    days2["year"] = pd.to_datetime(days2["date"]).dt.year
    for yr, sub in days2.groupby("year"):
        if len(sub) < 100:
            continue
        Xy = sm.add_constant(sub[["morning_ret", "lunch_range_z", "interaction"]])
        my = sm.OLS(sub["afternoon_ret"], Xy).fit()
        print(f"  {yr}: n={len(sub)}, interaction coef={my.params['interaction']:+.4f}, "
              f"p={my.pvalues['interaction']:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
