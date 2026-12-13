"""Phase 7 -- Monday-RTH-effect transaction-cost viability.

NOT a new hypothesis test. Resolves the "no cost model has been applied"
open item flagged in `reports/MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`
Section 3, for the RTH component found in Hypothesis UU. Reuses this
project's own established LOW/MEDIUM/HIGH round-trip cost convention
(0.5/1.0/2.0 MNQ points at $2.00/point), first set in Phase 4's H16
cost-viability work and already applied to H_S in
`reports/PHASE7_HYPOTHESIS_S_COST_VIABILITY.md` -- not a fresh number
invented for this check. Diagnostic, not logged against the variant budget.
"""
from __future__ import annotations

from datetime import date

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import decompose

COST_TIERS = {"LOW": 0.5, "MEDIUM": 1.0, "HIGH": 2.0}


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (H_S/UU's own corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    dev = decompose(minute)
    print(f"Monday trading days (UU's own RTH-component sample, reused exactly): {len(dev)}")

    gross = dev["rth_component"].tolist()
    res_gross = block_bootstrap_mean(gross, block_size=1, n_bootstrap=5000, seed=0)
    print("\n" + "=" * 78)
    print("MONDAY-RTH-EFFECT COST VIABILITY (UU's dev-block RTH component, gross reproduced first)")
    print("=" * 78)
    print(f"Gross: n={res_gross.n_observations}, mean={res_gross.point_estimate:+.4f} pts, p={res_gross.p_value:.4f}")

    print(f"\n{'Cost level':<12}{'Net mean':>12}{'p':>10}{'Sig?':>8}{'Material?':>12}{'Cost % of gross':>18}")
    for label, cost_pts in COST_TIERS.items():
        net = [r - cost_pts for r in gross]
        res = block_bootstrap_mean(net, block_size=1, n_bootstrap=5000, seed=0)
        sig = res.p_value < 0.05 and res.point_estimate > 0
        material = res.point_estimate > 2.0
        pct = 100 * cost_pts / res_gross.point_estimate
        print(f"{label:<12}{res.point_estimate:>+12.4f}{res.p_value:>10.4f}{str(sig):>8}{str(material):>12}{pct:>17.2f}%")


if __name__ == "__main__":
    main()
