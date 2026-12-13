"""Phase 6 -- Regime/condition discovery on Hypothesis S (already SUPPORTED,
`PHASE5_HYPOTHESIS_S_RESULTS.md`): does a trend-regime conditioning variable
explain the 2022 weakness flagged in both H_R's and H_S's own results docs?

Not a fresh Phase 5 accept/reject test -- H_S is already closed as
SUPPORTED on its own pre-registered terms. This is diagnostic/explanatory
work on WHEN the already-supported mechanism holds (RESEARCH_RULES.md's Phase 6:
"regime/condition discovery -- when does a validated mechanism actually
work"), per RESEARCH_RULES.md 0.19 logged as its own variant since it introduces a
new conceptual conditioning filter, not a parameter tweak.

Stated hypothesis being checked (from H_S's pre-registration §0, not yet
tested until now): 2022 was a sustained, trending bear/rate-hiking regime;
a mechanism premised on downside Value Area breakdowns typically lacking
follow-through participation would be expected to weaken specifically when
the dominant trend genuinely is lower, since downside breakdowns in a real
bear trend are more likely to have genuine follow-through, not less.

Regime measure: trailing 60-trading-day return as of each bet's entry day
(causal, no lookahead) -- a simple, standard, defensible trend proxy.
Classify each of H_S's 171 effective bets as occurring in a "downtrend"
(trailing 60d return < 0) or "non-downtrend" (>= 0) regime, then compare
the 5-day forward return between the two groups.

Exploratory/diagnostic, not a new pre-registered hypothesis with its own
accept/reject decision rule -- reported with appropriate small-subsample
caveats, per RESEARCH_RULES.md 0.20's Discovery/Validation distinction (this sits
downstream of an already-Validated hypothesis, investigating its own
regime structure, which is itself Discovery-phase work in its own right).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean, block_bootstrap_difference
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5
TREND_WINDOW = 60


def main():
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute["date_only"] = minute.index.date

    records = []
    for day, g in minute.groupby("date_only"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1]})
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]

    closes = profile["close"].to_numpy()
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]

    # Causal trailing 60d return as of each day's close (no lookahead: uses only data through day t).
    trailing_60d = np.full(len(closes), np.nan)
    for i in range(TREND_WINDOW, len(closes)):
        trailing_60d[i] = closes[i] - closes[i - TREND_WINDOW]
    profile["trailing_60d_ret"] = trailing_60d

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)

    selected_rows = []
    last_taken_idx = -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff_sample = pd.DataFrame(selected_rows).reset_index(drop=True)
    eff_sample = eff_sample.dropna(subset=["fwd_ret_5d", "trailing_60d_ret"])
    print(f"Effective bets with valid trend-regime measure: {len(eff_sample)}\n")

    downtrend = eff_sample[eff_sample["trailing_60d_ret"] < 0]
    non_downtrend = eff_sample[eff_sample["trailing_60d_ret"] >= 0]
    print(f"Downtrend-regime bets (trailing 60d return < 0): n={len(downtrend)}")
    print(f"Non-downtrend-regime bets (trailing 60d return >= 0): n={len(non_downtrend)}\n")

    res_down = block_bootstrap_mean(downtrend["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    res_non = block_bootstrap_mean(non_downtrend["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"Downtrend regime: mean={res_down.point_estimate:+.2f}, p={res_down.p_value:.4f}, "
          f"CI=[{res_down.ci_low:+.2f},{res_down.ci_high:+.2f}]")
    print(f"Non-downtrend regime: mean={res_non.point_estimate:+.2f}, p={res_non.p_value:.4f}, "
          f"CI=[{res_non.ci_low:+.2f},{res_non.ci_high:+.2f}]")

    res_diff = block_bootstrap_difference(non_downtrend["fwd_ret_5d"].tolist(), downtrend["fwd_ret_5d"].tolist(),
                                           block_size_a=1, block_size_b=1, n_bootstrap=5000, seed=0)
    print(f"\nDifference (non-downtrend minus downtrend): {res_diff.point_estimate:+.2f}, p={res_diff.p_value:.4f}, "
          f"CI=[{res_diff.ci_low:+.2f},{res_diff.ci_high:+.2f}]")

    print("\n=== Cross-check: what fraction of 2022's bets were in a downtrend regime, "
          "vs. other years? (Does 2022's regime composition explain its weak point?) ===")
    eff_sample2 = eff_sample.copy()
    eff_sample2["year"] = pd.to_datetime(eff_sample2["date_only"]).dt.year
    eff_sample2["regime"] = np.where(eff_sample2["trailing_60d_ret"] < 0, "downtrend", "non_downtrend")
    print(eff_sample2.groupby("year")["regime"].value_counts(normalize=True).round(3).to_string())

    print("\nExploratory/diagnostic (Phase 6 regime discovery on an already-SUPPORTED hypothesis). "
          "Not a new accept/reject decision rule. Not logged against the variant budget as a fresh "
          "hypothesis test.")


if __name__ == "__main__":
    main()
