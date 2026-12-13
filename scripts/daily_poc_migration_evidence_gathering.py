"""Discovery-phase evidence-gathering: day-over-day POC (Point of Control)
migration continuation -- a genuinely different Market Profile claim from
everything tested so far. Hypothesis S tests price breaking OUTSIDE the
prior day's Value Area (an unconfirmed-move/reversion story). Intraday POC
migration (already null) tested reversion to the CURRENT session's own
still-forming POC. This tests something distinct from both: whether the
POC ITSELF migrating from one COMPLETE day to the next -- a shift in where
genuine, validated two-sided agreement on value actually sits -- predicts
continuation in that direction over subsequent days.

Mechanism: the POC requires sustained, broad, high-volume agreement, not
just a single closing print -- it is a much higher bar than an ordinary
close-to-close move. A POC that has genuinely migrated from day t-1 to day
t reflects the market re-establishing where real two-sided trading
actually occurred, implying real information has shifted the collective
view. Named loser: participants who fade a genuine POC migration, wrongly
assuming price will revert to the OLD value level, when the market has
already re-established new, validated fair value at the new location.

Data: MNQ's own already-owned 1-minute OHLCV. Reuses compute_value_area
(returns POC as its first element), the exact function behind H_S. Zero
new data cost. Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the variant
budget (RESEARCH_RULES.md 0.20).

Correlation caveat, stated up front per the owner's portfolio-
diversification goal: shares H_S's underlying Value Area construction. If
this survives Discovery-stage testing, its return series must be checked
empirically against H_S's own before being treated as a genuine
diversifier -- not assumed independent just because the specific claim
differs.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

HORIZONS = {"1d": 1, "5d": 5, "20d": 20}


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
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
        records.append({"date_only": day, "poc": poc, "close": g["close"].iloc[-1]})
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)

    # Causal: POC migration measured strictly from PAST closed sessions (yesterday's POC minus the day
    # before's POC), used to predict returns starting from TODAY -- no same-day information involved.
    profile["poc_migration"] = profile["poc"].diff().shift(1)
    profile = profile.dropna(subset=["poc_migration"])
    print(f"  {len(profile)} days with a valid, causal POC-migration measure\n")
    print(f"POC migration distribution:\n{profile['poc_migration'].describe().round(2).to_string()}")

    closes = profile["close"].to_numpy()
    for label, h in HORIZONS.items():
        fwd = np.r_[closes[h:] - closes[:-h], [np.nan] * h]
        profile[f"markout_{label}"] = fwd * np.sign(profile["poc_migration"])  # positive = continuation

    valid_dir = profile[profile["poc_migration"] != 0]
    print(f"\n=== Check 1: does POC migration direction predict CONTINUATION "
          "(positive markout = price continues in the migration's own direction)? ===")
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = valid_dir.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")

    print("\n=== Check 2: large migrations only (top quartile |migration|) -- should show the "
          "STRONGEST continuation if the mechanism is real ===")
    threshold = valid_dir["poc_migration"].abs().quantile(0.75)
    large = valid_dir[valid_dir["poc_migration"].abs() >= threshold]
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = large.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, 5d horizon, large migrations ===")
    large2 = large.dropna(subset=["markout_5d"]).copy()
    large2["year"] = pd.to_datetime(large2["date_only"]).dt.year
    for yr in sorted(large2["year"].unique()):
        sub = large2[large2["year"] == yr]
        if len(sub) < 15:
            continue
        t, p = stats.ttest_1samp(sub["markout_5d"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['markout_5d'].mean():+.2f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
