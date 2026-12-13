"""Discovery-phase evidence-gathering: intraday POC (Point of Control)
migration/reversion -- a Market Profile claim genuinely distinct from
Hypothesis S (which tests closing BELOW the PRIOR day's Value Area Low,
a breakout-rejection story). This tests whether price far from the
CURRENT, still-developing session's own POC tends to gravitate back
toward it -- a "fair value magnet" mean-reversion story, the more basic
auction-theory tenet underlying Market Profile itself.

Correlation caveat, stated up front per the owner's explicit portfolio-
diversification goal: this shares its underlying data construction
(session volume-at-price profile) with H_S. If this candidate survives
Discovery-stage testing, its RETURN SERIES must be checked empirically
against H_S's own before being treated as a genuine diversifier -- not
assumed independent just because the specific claim differs.

Mechanism: the POC is where the most volume traded -- the price level
with the broadest two-sided agreement on value. Price that moves away
from the developing POC into thinner-volume territory, without the POC
itself migrating to follow it, reflects a less-agreed-upon price level;
the classic Market Profile expectation is reversion toward the
still-dominant high-volume node. Named loser: participants who chase
price extensions away from the session's own volume center without
checking whether the POC itself is migrating to confirm the move.

Data: MNQ's own already-owned 1-minute OHLCV. Zero new data cost, reuses
`compute_value_area` from the H_S research (returns POC as its first
element). Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the
variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_MINUTES_FOR_POC = 60  # require at least an hour of data before trusting the developing POC
DIST_THRESHOLD_PCT = 0.90  # "far from POC" = top decile of |price - running POC|
HORIZONS = {"15m": 15, "30m": 30, "60m": 60}
SAMPLE_EVERY_MIN = 15  # recompute the running POC every 15 minutes, not every single minute


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute["date_only"] = minute.index.date

    print("Computing each session's RUNNING (causal, intraday-developing) POC, sampled every "
          f"{SAMPLE_EVERY_MIN} minutes for tractability (recomputing the full volume profile from "
          "scratch every single minute would be O(session_length^2) per session -- far too slow "
          "across ~1000 sessions)...")
    all_records = []
    for day, g in minute.groupby("date_only"):
        if len(g) < MIN_MINUTES_FOR_POC + 30:
            continue
        g = g.sort_index().reset_index()
        closes = g["close"].to_numpy()
        volumes = g["volume"].to_numpy()
        running_poc = np.full(len(g), np.nan)
        sample_points = range(MIN_MINUTES_FOR_POC, len(g), SAMPLE_EVERY_MIN)
        for i in sample_points:
            poc, _, _ = compute_value_area(closes[:i], volumes[:i], BUCKET_SIZE, VALUE_AREA_PCT)
            running_poc[i] = poc
        g["running_poc"] = pd.Series(running_poc).ffill()  # hold the last-computed POC between samples
        g.loc[:MIN_MINUTES_FOR_POC - 1, "running_poc"] = np.nan
        g["dist_from_poc"] = g["close"] - g["running_poc"]
        # Only keep rows AT the sampled minutes as trigger candidates (avoids treating every
        # forward-filled minute as an independent, highly-overlapping observation).
        g["is_sample_point"] = False
        g.loc[list(sample_points), "is_sample_point"] = True
        all_records.append(g)

    full = pd.concat(all_records, ignore_index=True)
    full = full.dropna(subset=["running_poc"])
    print(f"  {len(full)} minute-bars with a valid running POC\n")

    closes_by_day = {}
    for day, g in full.groupby("date_only"):
        closes_by_day[day] = g["close"].to_numpy()

    # Forward markout toward the POC: positive = price moved toward the POC (reversion), computed
    # within the SAME session only (a session-crossing markout would mix in the next day's own dynamics).
    for label, h in HORIZONS.items():
        full[f"markout_{label}"] = np.nan
    for day, g in full.groupby("date_only"):
        idx = g.index
        c = g["close"].to_numpy()
        dist = g["dist_from_poc"].to_numpy()
        for label, h in HORIZONS.items():
            fwd = np.full(len(g), np.nan)
            valid_len = len(g) - h
            if valid_len > 0:
                fwd[:valid_len] = (c[h:] - c[:valid_len]) * -np.sign(dist[:valid_len])  # positive = toward POC
            full.loc[idx, f"markout_{label}"] = fwd

    sampled = full[full["is_sample_point"]].copy()
    threshold = sampled["dist_from_poc"].abs().quantile(DIST_THRESHOLD_PCT)
    far = sampled[(sampled["dist_from_poc"].abs() >= threshold) & (sampled["dist_from_poc"] != 0)]
    print(f"  {len(far)} 'far from POC' bars (threshold={threshold:.2f} pts, top "
          f"{100*(1-DIST_THRESHOLD_PCT):.0f}% by distance)\n")

    print("=== Check 1: does price far from the developing POC move BACK TOWARD it "
          "(positive markout = reversion)? ===")
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = far.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean markout={res.point_estimate:+.3f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}]")

    print("\n=== Check 2: most extreme distance only (top 1% of sample points) -- should strengthen if real ===")
    extreme_threshold = sampled["dist_from_poc"].abs().quantile(0.99)
    extreme = sampled[(sampled["dist_from_poc"].abs() >= extreme_threshold) & (sampled["dist_from_poc"] != 0)]
    for label, h in HORIZONS.items():
        col = f"markout_{label}"
        sub = extreme.dropna(subset=[col])
        res = block_bootstrap_mean(sub[col].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, mean markout={res.point_estimate:+.3f} pts, p={res.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, 30-minute horizon ===")
    far2 = far.dropna(subset=["markout_30m"]).copy()
    far2["year"] = pd.to_datetime(far2["date_only"]).dt.year
    for yr in sorted(far2["year"].unique()):
        sub = far2[far2["year"] == yr]
        if len(sub) < 100:
            continue
        t, p = stats.ttest_1samp(sub["markout_30m"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['markout_30m'].mean():+.3f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
