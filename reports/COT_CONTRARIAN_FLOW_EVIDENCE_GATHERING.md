# Evidence-Gathering: Retail/Non-Reportable Contrarian Flow Candidate — Disconfirmed at Discovery Stage

**Not a pre-registered hypothesis test.** Follows this project's own established two-stage precedent for
Hypothesis M (`CAPITULATION_CANDIDATE_COT_EVIDENCE_AND_STATUS.md` gathered evidence and explicitly deferred
pre-registration to a distinct next step) — this document does the same for the candidate identified in
`MNQ_MECHANISM_DISCOVERY_DEEP_WEB_SWEEP_2026-08-06.md` §5. **Result: the candidate does not survive this
evidence-gathering check and is not carried forward to pre-registration.** No variant-budget trial was
consumed — this is design-stage evidence-gathering, exactly like `CAPITULATION_THRESHOLD_POWER_ANALYSIS.md`
and `PHASE5_POWER_ANALYSIS.md`, not a trial.

## 1. New infrastructure built and verified

A full weekly CFTC Traders in Financial Futures (Futures Only) history for the Micro E-mini Nasdaq-100
(MNQ) was downloaded and assembled — the data-acquisition step flagged as the prerequisite in the prior
session's Discovery report. Source: `cftc.gov/MarketReports/CommitmentsofTraders/HistoricalCompressed/`,
years 2020–2025, freely downloadable (confirmed no access restriction, unlike the still-blocked BLS/FRED/DOL
domains for the unrelated Category 6 CPI/NFP candidate). Raw yearly zips kept in `data/cot/` as the source of
truth, matching this project's existing convention for `data/ohlcv-1m/` and `data/mbo/`.
`scripts/build_mnq_cot_dataset.py` reproducibly extracts and combines them into `data/cot/mnq_cot_2020_2025.csv`
— re-run and verified to produce an identical, correct row count (268 weekly observations, 2020-08-04 through
2025-12-30) before being trusted. MNQ is confirmed to be a separately-reported market in this CFTC report
("MICRO E-MINI NASDAQ-100 INDEX — CHICAGO MERCANTILE EXCHANGE"), distinct from "NASDAQ-100 STOCK INDEX
(MINI)" (NQ) and "NASDAQ-100 Consolidated" — resolving the ambiguity flagged in the prior session's report
and confirming Hypothesis M's own two-snapshot pull was reading the correct, MNQ-specific line.

This dataset is a durable, reusable project asset regardless of this candidate's outcome — the first full
COT time series (rather than point-in-time snapshots) this project has ever assembled.

## 2. Checks performed (`scripts/cot_contrarian_flow_evidence_gathering.py`)

Non-reportable net position (`long − short`) as a percentage of open interest was computed for each week,
along with its week-over-week change, and mapped against MNQ's own end-of-Tuesday close (the COT report's
as-of date) using the already-owned, already-audited 1-minute continuous front-month series.

### Check 1 — does MNQ's own data replicate CFTC's documented population-level contrarian finding?

**Yes, clearly.** Correlation between this week's non-reportable position change and this week's own price
return: **r = −0.318, p < 0.0001, n = 267.** This is a genuine, newly-verified, MNQ-specific confirmation of
the CFTC OCE staff paper's broader finding (Ferko, Mixon & Onur 2024) — non-reportable traders in MNQ
specifically do trade contrarian to the contemporaneous price move, strongly and significantly. This is worth
recording as new, disclosed evidence in its own right, independent of what follows.

### Check 2 — does this week's contrarian flow predict the FOLLOWING week's return? (the actual candidate mechanism)

**No.** Correlation between this week's non-reportable position change and next week's return: **r = −0.010,
p = 0.870, n = 266.** This is a clean null, not a near-miss — the coefficient is an order of magnitude smaller
than Check 1's and statistically indistinguishable from zero.

### Check 3 — does high-intensity contrarian flow specifically predict subsequent trend continuation?

Restricting to the top quartile of "contrarian intensity" (weeks where non-reportable positioning moved most
strongly against that week's own price direction, n = 67): the following week continued the same direction
as the contrarian week only **50.7%** of the time (a coin flip), and the mean next-week return was **−43.79
points** (the *wrong* sign relative to the "absorption-then-release, trend resumes" mechanism), not
statistically distinguishable from zero (t = −0.650, p = 0.518).

## 3. Interpretation and disposition

The mechanism's first premise — that MNQ's own retail/non-reportable population trades contrarian to price —
is **confirmed, strongly and specifically**, extending CFTC's general population-level finding to this
specific contract. But the mechanism's actual tradable claim — that this contrarian flow creates measurable,
forward-looking predictive information about subsequent price behavior, whether tested as a raw one-week
lead-lag relationship or conditioned on the most extreme contrarian weeks — **is not supported.** Both
directional tests (Check 2 unconditional, Check 3 conditional) return null or wrong-signed results.

**This candidate is not carried forward to pre-registration.** Per RESEARCH_RULES.md §0.7's discipline against
revisiting a null result by searching for a different specification until something passes, no further
horizon, threshold, or conditioning variant is tried here — the weekly frequency is the mechanism's own
natural granularity (COT reports are inherently weekly; there is no finer resolution to fall back to for this
specific data source), so this is a fair, mechanism-appropriate test of the claim as stated, not an
underpowered or mis-specified one. Consistent with RESEARCH_RULES.md §0.21, this closes the specific candidate
identified in the prior session's deep sweep, without closing the broader "retail/behavioral flow" mechanism
category (§0.7's "rejected individually, not by category" is unchanged) and without retracting the deep
sweep's own sourcing/screening work, which was performed correctly and in good faith — an evidence-gathering
step returning a negative result is exactly what that step is for.

## 4. What is preserved for future use

- `data/cot/` — the full raw weekly COT history for MNQ (2020–2025), a new, reusable, freely-licensed
  project asset, independent of this candidate's outcome.
- `scripts/build_mnq_cot_dataset.py` — reproducible extraction/combination, verified to regenerate an
  identical dataset.
- **Check 1's finding** (MNQ's own non-reportable flow is contrarian, r=−0.318, p<0.0001) is new, disclosed,
  project-specific evidence reinforcing the participant-composition backdrop already used for Hypothesis M —
  worth citing if a future, differently-constructed candidate involving MNQ's retail positioning is proposed,
  though on its own it does not constitute a directional trading signal.

## 5. Variant budget

**Not logged.** This is Discovery-stage evidence-gathering, not a pre-registered trial, per the same
treatment already established for `PHASE5_POWER_ANALYSIS.md` and `CAPITULATION_THRESHOLD_POWER_ANALYSIS.md`.
Cumulative genuine trial count remains 37/45, 8 remaining.
