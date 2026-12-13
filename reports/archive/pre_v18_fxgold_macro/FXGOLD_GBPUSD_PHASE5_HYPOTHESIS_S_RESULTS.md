# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis S Results: April Calendar-Month Seasonality

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_S_PREREGISTRATION.md`. The third and final leg of the April
calendar-month seasonality replication (USD/JPY-E, EUR/USD-S, both already closed).

## Result: **NOT SUPPORTED** — dev block WRONG-signed and DECISIVELY SIGNIFICANT (the strongest result in either direction anywhere in this family), validation correctly signed but not significant on the shared small sample

## Gate 1 — Development block (2008-2021)

April days: n=350 (14 distinct years), mean=+0.000595. Non-April days: n=4,000, mean=−0.000148. **Difference
(April − non-April): +0.000743, p=0.0032** — **wrong-signed and statistically significant**: GBP/USD is
genuinely *higher* (sterling stronger, dollar weaker) in April than in other months over 2008-2021, not
merely a near-miss.

**Gate 1 FAILS decisively.**

## Gate 2 — Validation block (2022-2024)

April days: n=74 (3 distinct years), mean=−0.000519. Non-April days: n=856, mean=−0.000046. **Difference
(April − non-April): −0.000473, p=0.4832** — correctly signed (dollar strength) but far from significance, on
the same small 3-distinct-April sample already disclosed as shared across all three pairs.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Completes the 3-pair April calendar-month seasonality replication (USD/JPY-E, EUR/USD-S, GBP/USD-S)** — all
three NOT SUPPORTED under the original predicted direction (dollar strength in April), but with a genuinely
striking cross-pair pattern on the much larger, much better-powered development block:

| Pair | Dev-block sign | Dev-block p-value | Validation-block sign | Validation-block p-value |
|---|---|---|---|---|
| USD/JPY-E | wrong-signed | p=0.5188 (far from significant) | correctly signed | p=0.0080 (nominally significant, n=3 Aprils) |
| EUR/USD-S | wrong-signed | p=0.1124 (near-miss) | correctly signed | p=0.3736 (n=3 Aprils) |
| GBP/USD-S | wrong-signed | **p=0.0032 (decisively significant)** | correctly signed | p=0.4832 (n=3 Aprils) |

**All three pairs' development-block results point the same direction — dollar weakness, not strength, in
April over 2008-2021 — and this pattern strengthens monotonically from USD/JPY (a weak, far-from-significant
lean) through EUR/USD (a genuine near-miss) to GBP/USD (a decisive, statistically significant result).** This
is a materially more informative cross-pair consistency than the validation-block pattern flagged in EUR/USD-
S's own results: the development block spans 14 distinct years of daily data per pair (n=3,316–3,335 non-April
observations each), not merely 3 shared calendar Aprils, and while major USD pairs are not fully independent of
each other (broad dollar-strength/weakness cycles genuinely co-move across pairs), a 14-year daily-resolution
sample is a substantially more informative basis for this kind of agreement than the validation block's own
3-Aprils overlap already explicitly discounted in EUR/USD-S's own results.

**Per RESEARCH_RULES.md 0.7's explicit discipline against re-specifying a hypothesis after seeing its own result, this
reversed cross-pair pattern is disclosed here and NOT elevated into a new "dollar weakness in April" claim
within this same round.** The original hypothesis (April dollar strength) is decisively, consistently
NOT SUPPORTED across all three pairs on the development block — that is the frozen, honest disposition. A
genuinely fresh, independently pre-registered hypothesis testing the *opposite* sign (April dollar weakness,
observed here informally across all three pairs' own development blocks) is named as a legitimate future
candidate, to be tested on its own terms in a future round with its own frozen decision rule, not adopted or
assumed correct merely because this session's own three already-closed results happen to lean that way.

**The validation-block shared-window caveat, already disclosed in EUR/USD-S's own results, is reaffirmed
here**: all three pairs' own validation-block correctly-signed leans (toward dollar strength, the *opposite*
direction from the development-block pattern above) rest on the identical 3 calendar Aprils in the identical
2022-2024 window — this remains one shared macro episode observed through three correlated pairs, not three
independent confirmations, and should not be read as corroborating evidence for the original predicted
direction either.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=19`. **GBP/USD variant budget: 19 of 40 used, 21
remaining.**
