"""Phase 7 -- re-run of the transaction-cost-viability check
(`phase7_hypothesis_s_cost_viability.py`) under the FULLY CORRECTED
trading-day construction (`phase8_hypothesis_s_full_correction_retest.py`),
now that the Sunday/holiday session-boundary bug fix is complete and
verified (`reports/PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`).

The original cost check ran on the buggy n=171 construction and found
costs immaterial at every level (gross +84.96pt -> HIGH-cost net +82.96pt,
p unchanged at 0.0044 throughout). That result no longer applies as-is
since the underlying construction changed -- this re-runs the identical
cost convention (LOW/MEDIUM/HIGH = $1.00/$2.00/$4.00 round trip =
0.5/1.0/2.0 MNQ points) on the corrected n=141 signal-event list to see
whether the conclusion (costs are immaterial relative to the trade's own
scale) still holds now that the baseline itself is only marginally
significant (p=0.0560, not 0.0044).

Diagnostic, downstream robustness check on Phase 8's own corrected
re-validation, not a new pre-registered hypothesis. Not logged against
the variant budget.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile
from scripts.phase8_hypothesis_s_intraday_characterization import build_signal_events

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
COST_LEVELS_POINTS = {"LOW ($1.00 RT)": 0.5, "MEDIUM ($2.00 RT)": 1.0, "HIGH ($4.00 RT)": 2.0}


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))

    profile = build_fully_corrected_profile(minute)
    eff_sample = build_signal_events(profile)

    closes = profile["close"].to_numpy()
    n = len(closes)
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]
    idx = eff_sample["signal_row_idx"].to_numpy()
    eff_sample["fwd_ret_5d"] = [profile["fwd_ret_5d"].iloc[i] if i + 5 < n else np.nan for i in idx]
    eff_sample = eff_sample.dropna(subset=["fwd_ret_5d"])
    print(f"Effective bets (FULLY CORRECTED construction): {len(eff_sample)}\n")

    gross = eff_sample["fwd_ret_5d"].to_numpy()
    res_gross = block_bootstrap_mean(gross.tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant_gross = res_gross.p_value < ALPHA and res_gross.point_estimate > 0
    print(f"GROSS (no costs): mean={res_gross.point_estimate:+.2f} pts, p={res_gross.p_value:.4f}, "
          f"CI=[{res_gross.ci_low:+.2f},{res_gross.ci_high:+.2f}], significant={significant_gross}\n")

    print(f"{'Cost level':<20} {'Net mean':>10} {'p':>8} {'Significant':>12} {'Material':>10} {'Cost as % of gross':>20}")
    for label, cost_pts in COST_LEVELS_POINTS.items():
        net = gross - cost_pts
        res_net = block_bootstrap_mean(net.tolist(), block_size=1, n_bootstrap=5000, seed=0)
        significant = res_net.p_value < ALPHA and res_net.point_estimate > 0
        material = res_net.point_estimate > MATERIALITY_FLOOR
        cost_pct_of_gross = 100 * cost_pts / res_gross.point_estimate
        print(f"{label:<20} {res_net.point_estimate:>+10.2f} {res_net.p_value:>8.4f} {str(significant):>12} "
              f"{str(material):>10} {cost_pct_of_gross:>19.2f}%")

    print("\nDollar terms (MNQ = $2.00/point): gross mean = "
          f"${res_gross.point_estimate * 2:.2f}/contract; HIGH-level round-trip cost = "
          f"${COST_LEVELS_POINTS['HIGH ($4.00 RT)'] * 2:.2f}/contract "
          f"({100 * (COST_LEVELS_POINTS['HIGH ($4.00 RT)'] * 2) / (res_gross.point_estimate * 2):.2f}% of gross mean)")

    print("\nComparison to original (buggy, n=171) cost check: gross was +84.96pt/p=0.0044, "
          "HIGH-cost net +82.96pt/p=0.0044 -- costs were immaterial to the DECISION either way there. "
          "Here, gross is already only marginal (p=0.0560); the question is whether costs push it "
          "meaningfully further from the bar, not whether they flip a clearly-significant result.")

    print("\nDiagnostic/exploratory (Phase 7 downstream re-check on Phase 8's corrected re-validation). "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
