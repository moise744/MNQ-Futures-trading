# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis J Pre-Registration: FOMC-vs-NFP Direct Magnitude Comparison

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 10 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — third and final leg of the FOMC-vs-NFP replication with USD/JPY-P and EUR/USD-J

USD/JPY Hypothesis P found FOMC meeting days show a larger |2-day price reaction| than NFP release days — NOT
SUPPORTED under the frozen rule, but a genuine power-limited near-miss with an almost identical point estimate
across dev and validation blocks. EUR/USD Hypothesis J replicated the dev-block finding closely, but its own
validation-block relationship collapsed to essentially zero — a materially different, non-power-limited failure
shape, speculatively (not established) linked to 2022-2024's own already-confirmed USD/JPY-specific anomalous
character. **This hypothesis completes the three-pair picture**, testing whether GBP/USD's own validation-block
behavior more closely resembles USD/JPY-P's own consistency or EUR/USD-J's own collapse — directly informative
for the speculative "USD/JPY is the 2022-2024 outlier" explanation offered in EUR/USD-J's own results.

**Mechanism**: identical to USD/JPY-P and EUR/USD-J — FOMC meetings bundle more simultaneous market-relevant
information than a single monthly NFP print, predicted to produce a larger 2-day price reaction in GBP/USD as
well.

**Sign, stated in advance**: **positive** — mean |2-day reaction| on FOMC days minus mean |2-day reaction| on
NFP days is greater than zero.

## 2. Data — fully reused, no new acquisition

Identical to USD/JPY-P and EUR/USD-J: `data/external_macro/fomc_meeting_dates.csv` (148 meetings) and
`data/external_macro/nfp_release_dates.csv` (249 releases). No new data acquisition.

## 3. Construction — frozen, identical to USD/JPY-P and EUR/USD-J except the FX pair

**Group A = FOMC meeting days**: `|ln(close[d+2]) − ln(open[d])|` for GBP/USD. **Group B = NFP release days**:
identical construction. Overlapping dates excluded from both groups, checked directly. **Statistical tool**:
`block_bootstrap_difference`, `block_size=5`.

## 4. Sample period and split

Identical to the prior two legs: dev 2008-2021, validation 2022-2024, holdout 2025-present reserved.

## 5. Statistical test and decision rule

Gate 1 (dev block): α=0.05, one-tailed positive (FOMC mean > NFP mean). Gate 2 (validation block): same
construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a magnitude finding only, NOT directional).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_J_fomc_vs_nfp_magnitude"`, phase 5, trial 10 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2), a magnitude comparison, NOT directional. No claim that GBP/USD's own result will match
either prior pair's own — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12. The
"USD/JPY is the outlier" explanation offered in EUR/USD-J's own results is explicitly speculative and not
established by this hypothesis alone, regardless of its own outcome.
