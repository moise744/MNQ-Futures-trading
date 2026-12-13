# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis Q Pre-Registration: NFP Release-Day Volatility Impact

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 17 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg of the NFP release-day volatility-impact replication

USD/JPY Hypothesis O and EUR/USD Hypothesis Q both tested whether NFP release days show a larger 2-day price
reaction than ordinary days — a magnitude/impact-comparison design mirroring this track's own only SUPPORTED
hypothesis (I, FOMC meeting-tier). USD/JPY-O found a decisive, uninformative null on both gates; EUR/USD-Q
found a materially more borderline result (a wrong-signed near-miss on development, a correctly-signed
near-miss on validation) — both NOT SUPPORTED. **GBP/USD has never been tested for NFP's own scheduled-event
magnitude** — its own FOMC-family hypotheses (E/F/J/M) all used FOMC dates, never NFP. This hypothesis
completes the replication across all three pairs.

**Mechanism**: identical to USD/JPY-O and EUR/USD-Q's own — NFP is the single most closely-watched monthly US
macro release, carrying more genuine new information than an ordinary trading day, expected to produce a
measurably larger short-horizon price reaction. Directly relevant to GBP/USD given the corpus's own repeated
demonstration of the two-branch conditional reactive-trading process around NFP releases (sessions covering
GBP/USD alongside EUR/USD and USD/JPY together).

**Named participant**: not applicable — a magnitude/impact claim, not a directional one, matching both prior
legs' own explicit non-directional framing.

**Sign, stated in advance**: **positive** — mean absolute 2-day price reaction is larger on NFP release days
than on ordinary (non-NFP) days. No quoting-convention flip is needed, exactly as for USD/JPY-O and EUR/USD-Q
— this compares the *magnitude* of |log return|, not its signed direction, matching the identical positive-sign
convention already used across all three pairs in the FOMC meeting-tier family (Hypotheses I/E/E, J/F/F) with
no flip needed there either.

## 2. Data — reused, already extended, no new download

`data/external_macro/nfp_release_dates.csv`, already extended through 2024-12 (`scripts/extend_nfp_calendar_
2024.py`, run for USD/JPY-O) — covers this track's own standard 2022-2024 validation block in full. No new
data acquisition.

## 3. Construction — frozen, identical to USD/JPY-O and EUR/USD-Q except the FX pair

For each NFP release date `d` (2008-2024), compute the 2-day absolute log return from `d`'s own market open
through the close 2 trading days later, `|ln(close[d+2]) − ln(open[d])|`. **Group A = NFP release days.**
**Group B = ordinary days**: identical construction for every non-NFP trading day. **Statistical tool**:
`block_bootstrap_difference` (mean Group A − mean Group B), `block_size=5`.

## 4. Sample period and split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-present,
reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed positive (Group A mean > Group B mean).
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only
if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_Q_nfp_volatility_impact"`, phase 5, trial 17 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that GBP/USD's own result will match USD/JPY-O's own decisive null or EUR/USD-Q's
own more borderline near-miss pattern — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12.
Given the two already-tested pairs show genuinely different failure shapes for the identical construction, no
assumption is made about which pattern (if either) GBP/USD will resemble — this is exactly the open question
this hypothesis is designed to answer.
