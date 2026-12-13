# MNQ — RTH Gap on CPI/NFP Release Days vs. Ordinary Days

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.45)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_cpi_nfp_gap_evidence_gathering.py`

## 1. Motivation

A genuinely fresh, economically-motivated conditioning of the already-tested gap-fill construction (v22.26/v22.43): does the RTH gap behave differently on CPI or Non-Farm-Payrolls (NFP) release days than on ordinary trading days? Distinct from the already-tested FOMC screen (v22.37, NULL, power-limited) — CPI/NFP are different scheduled releases (inflation/employment data, not a monetary-policy decision), released pre-market (8:30am ET, before MNQ's own 09:30am RTH open) rather than mid-session — a structurally different timing relationship to the RTH session entirely.

## 2. Mechanism and named loser (Part II §II.6)

By RTH open, roughly an hour has passed since a CPI/NFP release. **Continuation account**: if that hour is not enough for comparatively thin premarket liquidity to fully digest a large or complex surprise, the RTH gap should continue resolving in the same direction. **Reversion account**: premarket reactions to headline releases are frequently emotional/overextended (rapid moves on thin volume), with the more liquid RTH session correcting the excess. Both tested with equal seriousness.

## 3. Construction and disclosed limitation

Reuses `build_daily_gaps` and the vectorized forward-return lookup from v22.43 verbatim. Days classified as CPI/NFP release days (120 unique dates, 60 CPI + 60 NFP, 2020–2024) vs. all other trading days. Disclosed coverage limitation: the calendar only covers 2020–2024 (no 2025), so a narrower within-window split is used (dev 2020-2022, validation 2023-2024 — 2 years, not 3).

## 4. Results

| Subset | Block | n | mean\|gap\| | 5m | 10m | 15m | 30m | 60m |
|---|---|---|---|---|---|---|---|---|
| CPI/NFP | Dev | 70 | 122.5pt | −0.000941 (**0.0073**) | −0.000803 (0.081) | −0.000662 (0.094) | −0.000449 (0.43) | −0.001017 (0.25) |
| CPI/NFP | Val | 47 | 99.2pt | +0.000329 (0.30) | −0.000118 (0.92) | −0.000594 (0.52) | −0.000333 (0.70) | −0.000055 (0.85) |
| Ordinary | Dev | 703 | 82.0pt | −0.000217 (**0.0473**) | −0.000118 (0.37) | −0.000089 (0.52) | −0.000054 (0.76) | +0.000011 (0.92) |
| Ordinary | Val | 469 | 77.4pt | −0.000022 (0.79) | −0.000049 (0.59) | +0.000017 (0.91) | −0.000061 (0.71) | −0.000063 (0.84) |

## 5. Interpretation

**A real, notably distinctive development-block effect, economically sensible in shape but unconfirmed in validation.** CPI/NFP release-day gaps average 122.5 points in development — roughly 1.5× the size of ordinary-day gaps (82.0 points), sensible given these are known high-impact scheduled releases. The 5-minute reversion effect on release days is also roughly 4× larger in magnitude than on ordinary days (−0.000941 vs. −0.000217) and more significant (p=0.0073 vs. p=0.047) — consistent with a "bigger scheduled-event gap → bigger corrective reversion" story that would be genuinely interesting if it replicated.

**It does not replicate.** Validation shows no significant cell anywhere on the release-day subset, and the sign even flips at 5 minutes (+0.000329, continuation-leaning) before drifting back toward reversion at longer horizons (none significant). The ordinary-day subset also fails to replicate its own weak development significance in validation, consistent with the already-established MARGINAL status of the pooled gap-fill candidate (v22.26/v22.43).

**Classified MARGINAL** — a real, economically-sensible, larger-magnitude development effect specific to CPI/NFP days, but it does not survive validation and is disclosed honestly as such rather than treated as confirming evidence. This is a distinctive variant worth noting (the release-day subset shows the *strongest* single development-block effect size found across this entire gap-fill family — original, weekday, and now release-day cuts), but per this program's own two-gate standard, distinctive is not the same as validated.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
