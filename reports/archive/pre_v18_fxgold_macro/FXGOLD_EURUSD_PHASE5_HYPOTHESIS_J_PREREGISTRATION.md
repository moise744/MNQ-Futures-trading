# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis J Pre-Registration: FOMC-vs-NFP Direct Magnitude Comparison

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 10 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — direct cross-pair replication of USD/JPY-P

USD/JPY Hypothesis P (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_P_RESULTS.md`) tested whether FOMC meeting days
(all tiers) show a larger mean |2-day price reaction| than NFP release days — NOT SUPPORTED under the frozen
two-gate rule, but a genuine power-limited near-miss (dev cleanly significant, p=0.0016; validation correctly
signed with an almost identical point estimate, p=0.2912, limited only by a smaller validation-block sample).
**This hypothesis applies the identical construction to EUR/USD**, a direct, uncomplicated replication (unlike
the equity-selloff family, both event calendars — FOMC and NFP — are entirely US-macro-calendar-based and carry
no pair-specific quoting-convention or mechanism-direction ambiguity, so no sign-flip or mechanism
re-derivation is needed, unlike the earlier equity-selloff/risk-currency replication).

**Mechanism**: identical to USD/JPY-P — an FOMC meeting bundles a live policy decision with, for SEP meetings,
projections and a press conference, genuinely more simultaneous market-relevant information than a single
monthly NFP print — predicted to produce a larger 2-day price reaction in EUR/USD as well as USD/JPY, since
both are majors whose FOMC/NFP reactivity has already been separately confirmed via this track's own FOMC
meeting-tier and gold-lead-lag families.

**Sign, stated in advance**: **positive** — mean |2-day reaction| on FOMC days minus mean |2-day reaction| on
NFP days is greater than zero.

## 2. Data — fully reused, no new acquisition

Identical to USD/JPY-P: `data/external_macro/fomc_meeting_dates.csv` (148 meetings) and `data/external_macro/
nfp_release_dates.csv` (249 releases, 92% validation-block coverage). No new data acquisition.

## 3. Construction — frozen, identical to USD/JPY-P except the FX pair

**Group A = FOMC meeting days**: `|ln(close[d+2]) − ln(open[d])|` for EUR/USD. **Group B = NFP release days**:
identical construction. Overlapping dates (an FOMC meeting and NFP release on the identical calendar day)
excluded from both groups, checked directly. **Statistical tool**: `block_bootstrap_difference`, `block_size=5`.

## 4. Sample period and split

Identical to USD/JPY-P: dev 2008-2021, validation 2022-2024, holdout 2025-present reserved.

## 5. Statistical test and decision rule

Gate 1 (dev block): α=0.05, one-tailed positive (FOMC mean > NFP mean). Gate 2 (validation block): same
construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a magnitude finding only, NOT directional).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_J_fomc_vs_nfp_magnitude"`, phase 5, trial 10 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2), a magnitude comparison, NOT directional. No claim that EUR/USD's own result will match
USD/JPY-P's — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12, despite the identical,
pair-agnostic construction.
