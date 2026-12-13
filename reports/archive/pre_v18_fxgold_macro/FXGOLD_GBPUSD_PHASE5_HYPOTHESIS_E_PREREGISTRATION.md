# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis E Pre-Registration: FOMC Meeting-Tier Volatility Impact (SEP vs. Intermeeting Decisions)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 5 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to USD/JPY-I and EUR/USD-E — the third leg of a cross-pair replication

**The third and final leg of a cross-pair replication** of USD/JPY Hypothesis I (`reports/FXGOLD_USDJPY_
PHASE5_HYPOTHESIS_I_RESULTS.md`, **SUPPORTED** — the track's first supported hypothesis) and its EUR/USD
counterpart, Hypothesis E (`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_E_RESULTS.md`, NOT SUPPORTED overall but a
genuine partial replication: development block significant and closely matching USD/JPY-I's own result,
validation block correctly signed but not significant). No new data pipeline is needed — FOMC meeting dates
are a single US-market-wide calendar event, identical across all three pairs.

**Explicitly pre-registered before seeing this pair's own result, per RESEARCH_RULES.md 0.12's non-transfer
principle**: neither prior result is assumed to predict GBP/USD's own outcome. Given the two-pair pattern so
far (USD/JPY: both gates pass; EUR/USD: dev passes closely matching USD/JPY's own effect size, validation
fails), a weak, disclosed prior going into this test is that the development-block effect may generalize a
third time (since it is a genuinely US-information-driven, not pair-specific, mechanism) while the
validation-block result remains uncertain given how thin both prior pairs' own validation samples were (31
meetings each) — stated as a prior, not a claim, and not used to alter this hypothesis's own pre-registered
construction or decision rule in any way.

## 2. Mechanism, named participant, and sign — identical to USD/JPY-I and EUR/USD-E, magnitude-only

Mechanism and named participant are identical to USD/JPY-I's own §2 — not restated in full, cross-referenced
instead. As with EUR/USD-E, this is a magnitude comparison (no directional sign, no quoting-convention flip
needed, unlike every directional hypothesis in this track).

**Sign, stated in advance**: mean |GBP/USD reaction| around SEP meetings > mean |GBP/USD reaction| around
intermeeting decisions.

## 3. Construction — frozen, identical template to USD/JPY-I and EUR/USD-E except the pair

Identical to USD/JPY-I's own §3 and EUR/USD-E's own §3: SEP months = {3,6,9,12}; `reaction_ret =
ln(GBPUSD_close[meeting_date+1]) − ln(GBPUSD_close[meeting_date−1])`; `|reaction_ret|` compared via
`block_bootstrap_difference(SEP_reactions, intermeeting_reactions, block_size_a=1, block_size_b=1)`.

## 4. Sample period and split — identical to USD/JPY-I's and EUR/USD-E's own data-availability-driven boundary

Development: 2008-01-01 → 2016-12-31 (72 meetings, identical dates). Validation: 2017-01-01 → 2020-12-31 (31
meetings). **No holdout available**, identical disclosed limitation to the prior two hypotheses in this family.

## 5. Statistical test and decision rule — identical structure to USD/JPY-I and EUR/USD-E

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed positive (SEP mean > intermeeting mean).
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — a volatility/impact-magnitude finding, not a directional
  trading signal, identical scope limitation to the prior two hypotheses in this family).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_E_fomc_meeting_tier_impact"`, phase 5, trial 5 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing, no
directional prediction. The month-based SEP proxy is disclosed as an approximation, identical caveat to the
prior two hypotheses in this family.
