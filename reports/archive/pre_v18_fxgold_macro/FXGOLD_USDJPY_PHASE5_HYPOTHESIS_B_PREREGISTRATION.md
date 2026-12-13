# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis B Pre-Registration: 2-Year Treasury Yield Changes (Near-Term Fed-Policy-Expectations Channel) as a Leading Indicator for USD/JPY

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 2 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to Hypothesis A

Hypothesis A (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_A_RESULTS.md`) tested the 10-year Treasury yield
(DGS10) as a leading indicator for USD/JPY and found NOT SUPPORTED over the full development block (an
essentially exact null), with a disclosed, deliberately-not-chased observation that the relationship looked
real specifically within the 2022-2024 validation block.

**This is a genuinely distinct hypothesis, not a variant of Hypothesis A** (RESEARCH_RULES.md 0.19): the 2-Year
Treasury yield (DGS2) reflects near-term Fed-policy-rate expectations specifically (it moves primarily on
shifts in the expected path of the next several FOMC decisions), whereas the 10-year yield blends near-term
policy expectations with longer-run growth/inflation/term-premium content. Per this track's own Kathy Lien
Phase 1 corpus, central-bank policy divergence and meeting-by-meeting rate-expectation shifts are repeatedly
named as the single most central FX-driving mechanism (seed #1, and the entire "two-branch conditional plan"
reactive-trading process built around central-bank decisions) — a short-end-specific test isolates that
mechanism more directly than DGS10's blended signal does. This exact "short end vs. long end, distinct
channels" logic mirrors, and reuses without modification, the MNQ track's own precedent (Hypothesis ZZ, tested
explicitly as "near-term Fed policy-rate-expectations channel, distinct from the already-tested 10yr real-yield
candidates" — `reports/PHASE5_HYPOTHESIS_ZZ_2YR_YIELD_RESULTS.md`), reused per RESEARCH_RULES.md 0.11/0.12: the
*methodology* (test the short end as a separate channel) transfers as a reasonable research design choice; the
*result* on MNQ is never assumed to predict this pair's own result.

## 2. Mechanism, named participant, and sign

**Mechanism**: a rise in the 2-year Treasury yield reflects the market pricing in a more hawkish near-term Fed
path (fewer/later cuts, or more/sooner hikes) relative to the Bank of Japan's own policy stance, which the
market has historically been very slow to shift from ultra-accommodative. A widening near-term policy-rate
expectation gap should draw short-term capital toward dollar-denominated instruments, predicting USD/JPY
appreciation.

**Named participant**: the same broad carry-trade/JPY-funded-position counterparty already named in Hypothesis
A, here specifically the segment reacting to *near-term* policy repricing (rate-sensitive short-duration
positioning) rather than long-run term-premium repricing.

**Sign, stated in advance**: **positive** (same direction as Hypothesis A, different predictor).

## 3. Construction — frozen, structurally identical to Hypothesis A except the predictor series

`yield_change[t] = DGS2[t] - DGS2[t-1]` (FRED series DGS2, already downloaded,
`data/external_macro/fred_dgs2.csv`, reused from the MNQ track's own already-verified fetch — RESEARCH_RULES.md 0.11).
`fwd_return[t+1] = ln(USDJPY_close[t+1]) - ln(USDJPY_close[t])`, identical to Hypothesis A. Same one-day-lag,
no-lookahead reasoning as Hypothesis A §3 (DGS2's own close is known before the FX day's own close).

## 4. Sample period and split — identical to Hypothesis A, not re-chosen

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).
Using the same split as Hypothesis A for the same pair is a deliberate consistency choice, not an oversight —
a different split chosen specifically for this hypothesis would itself raise a legitimate multiple-testing
concern (0.19).

## 5. Statistical test and decision rule — identical structure to Hypothesis A

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed positive.
Gate 2 (validation block): same construction, same α, run and reported regardless of Gate 1's own outcome for
transparency, but decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy, licenses signal/entry research only).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_B_dgs2_yield_change"`, phase 5, trial 2 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Same scope limitation as Hypothesis A §8 — raw edge only, no entry timing, no execution modeling, no cost
analysis, no position sizing.
