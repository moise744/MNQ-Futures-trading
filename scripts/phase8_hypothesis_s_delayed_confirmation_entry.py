"""Phase 8 follow-up: does a lower-timeframe (next-session) confirmation
filter improve H_S's entry, vs. the already-validated immediate-entry-at-
signal-close rule?

A genuine higher-timeframe-mechanism/lower-timeframe-execution test on an
ALREADY-VALIDATED mechanism (RESEARCH_RULES.md 0.16's multi-timeframe design,
explicitly encouraged by the owner's own standing directive): H_S's own
signal (Value Area breakdown) is a daily/multi-day mechanism. This asks
whether waiting one extra session for confirmation that the breakdown
isn't simply continuing to fall (a common practitioner "don't catch a
falling knife" concern with mean-reversion entries) improves outcomes,
at the cost of entering one day later and giving up whatever move already
happened on the confirmation day itself.

Design: for every H_S signal day t (identical breakout_down + effective-
bet-independence construction as the original Hypothesis S trial),
classify day t+1 as CONFIRMED if close(t+1) > close(t) (price did not
continue falling the day right after the signal) or UNCONFIRMED
otherwise. Compare:
  (a) Baseline (already-validated): enter close(t), exit close(t+5).
  (b) Confirmed-only, delayed entry: enter close(t+1) [skip UNCONFIRMED
      signals entirely], exit close(t+6) -- 5 trading days from the
      ACTUAL entry, matching the mechanism's own "5 trading days is the
      natural holding horizon" logic regardless of entry timing.

Diagnostic Stage 2 engineering on an already-validated mechanism, not a
new Phase 5 hypothesis -- not logged against the variant budget, same
convention as the stop-comparison follow-ups this project has already run.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5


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
    n = len(profile)
    # Forward closes at +1..+6 trading days from the SIGNAL day (t), so both the
    # baseline (t+5) and the delayed-entry (entry at t+1, exit at t+6) windows
    # are available from the same signal-day row without re-indexing later.
    fwd = {k: np.r_[closes[k:], [np.nan] * k] for k in (1, 5, 6)}
    for k, arr in fwd.items():
        profile[f"close_t{k}"] = arr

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
    eff_sample = eff_sample.dropna(subset=["close_t1", "close_t5", "close_t6"]).reset_index(drop=True)
    print(f"Effective bets with full forward data: {len(eff_sample)}\n")

    eff_sample["baseline_ret"] = eff_sample["close_t5"] - eff_sample["close"]
    eff_sample["confirmed"] = eff_sample["close_t1"] > eff_sample["close"]
    eff_sample["delayed_ret"] = eff_sample["close_t6"] - eff_sample["close_t1"]

    n_confirmed = eff_sample["confirmed"].sum()
    n_unconfirmed = (~eff_sample["confirmed"]).sum()
    print(f"CONFIRMED (close(t+1) > close(t)): {n_confirmed}/{len(eff_sample)} ({n_confirmed/len(eff_sample):.1%})")
    print(f"UNCONFIRMED (price kept falling on t+1): {n_unconfirmed}/{len(eff_sample)}\n")

    print("=== (a) BASELINE: enter close(t), exit close(t+5) -- ALL signals, already-validated H_S rule ===")
    r_all = block_bootstrap_mean(eff_sample["baseline_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  n={r_all.n_observations}  mean={r_all.point_estimate:+.2f}  p={r_all.p_value:.4f}  "
          f"CI=[{r_all.ci_low:+.2f},{r_all.ci_high:+.2f}]\n")

    print("=== (a2) BASELINE, but only on the days that WOULD have confirmed (matched subset, for a fair comparison) ===")
    conf_subset = eff_sample[eff_sample["confirmed"]]
    r_matched_baseline = block_bootstrap_mean(conf_subset["baseline_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  n={r_matched_baseline.n_observations}  mean={r_matched_baseline.point_estimate:+.2f}  "
          f"p={r_matched_baseline.p_value:.4f}  CI=[{r_matched_baseline.ci_low:+.2f},{r_matched_baseline.ci_high:+.2f}]\n")

    print("=== (b) DELAYED-CONFIRMED: skip UNCONFIRMED signals, enter close(t+1), exit close(t+6) ===")
    r_delayed = block_bootstrap_mean(conf_subset["delayed_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  n={r_delayed.n_observations}  mean={r_delayed.point_estimate:+.2f}  p={r_delayed.p_value:.4f}  "
          f"CI=[{r_delayed.ci_low:+.2f},{r_delayed.ci_high:+.2f}]\n")

    print("=== (c) UNCONFIRMED subset under the BASELINE rule (what we'd be giving up by skipping them) ===")
    unconf_subset = eff_sample[~eff_sample["confirmed"]]
    if len(unconf_subset) >= 5:
        r_unconf = block_bootstrap_mean(unconf_subset["baseline_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
        print(f"  n={r_unconf.n_observations}  mean={r_unconf.point_estimate:+.2f}  p={r_unconf.p_value:.4f}  "
              f"CI=[{r_unconf.ci_low:+.2f},{r_unconf.ci_high:+.2f}]\n")

    print("=== Direct comparison: matched-subset baseline (a2) vs delayed-confirmed entry (b) ===")
    print(f"  Immediate entry on confirmed-subset days: mean={r_matched_baseline.point_estimate:+.2f}")
    print(f"  Delayed entry on the SAME days:           mean={r_delayed.point_estimate:+.2f}")
    print(f"  Change from delaying entry one session:   {r_delayed.point_estimate - r_matched_baseline.point_estimate:+.2f} pts")

    print("\nDiagnostic (Phase 8 follow-up, Stage 2 execution-structure engineering on an already-validated "
          "mechanism). Not logged against the variant budget.")


if __name__ == "__main__":
    main()
