# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis T Results: Turn-of-Month Effect

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_T_PREREGISTRATION.md`. The third and final leg of the turn-of-month
replication (USD/JPY-M, EUR/USD-T, both already closed).

## Result: **NOT SUPPORTED** — dev block wrong-signed and essentially exactly flat (the cleanest null in this family), validation correctly signed but not significant — matching EUR/USD-T's own shape, not USD/JPY-M's own

## Gate 1 — Development block (2008-2021)

Turn-of-month days: n=672, mean=−0.000046. Mid-month days: n=3,678, mean=−0.000096. **Difference
(turn-of-month − mid-month): +0.000050, p=0.8176** — **wrong-signed** (predicted negative) and essentially
exactly flat, the most decisive null of any pair in this specific family.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

Turn-of-month days: n=144, mean=−0.000380. Mid-month days: n=786, mean=−0.000029. **Difference
(turn-of-month − mid-month): −0.000350, p=0.4820** — correctly signed but not close to significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Completes the 3-pair turn-of-month replication (USD/JPY-M, EUR/USD-T, GBP/USD-T)** — all three NOT
SUPPORTED, with GBP/USD's own result completing a genuinely clarifying picture:

| Pair | Dev-block sign | Dev-block p-value | Validation-block sign | Validation-block p-value |
|---|---|---|---|---|
| USD/JPY-M | correctly signed | p=0.1680 (weak) | wrong-signed | p=0.1492 (near-miss) |
| EUR/USD-T | wrong-signed | p=0.6740 (flat) | correctly signed | p=0.4428 (flat) |
| GBP/USD-T | wrong-signed | p=0.8176 (flat) | correctly signed | p=0.4820 (flat) |

**GBP/USD's own result matches EUR/USD-T's own shape almost exactly, not USD/JPY-M's own** — both EUR/USD and
GBP/USD (the two pairs sharing the USD-per-foreign-currency quoting convention) show a wrong-signed,
essentially flat development block and a correctly-signed-but-not-significant validation block; only USD/JPY
(the opposite quoting convention) shows the reverse within-hypothesis sign pattern. This is consistent with a
quoting-convention-aligned split already documented several times elsewhere in this track (the gold-lead-lag
family's own unregistered 5-day observation, the equity-index co-movement unconditional family) — EUR/USD and
GBP/USD tend to pair together against USD/JPY across several unrelated predictor families, a pattern worth
continuing to note but, per this track's own established discipline, not yet elevated into an independent
claim of its own (RESEARCH_RULES.md 0.7).

**No two of the three pairs' own results are strong enough to suggest a real effect exists in either
direction** — GBP/USD's own development-block result (p=0.8176) is the cleanest, most decisive null in the
entire family, closing this replication with a materially uninformative overall picture: turn-of-month does
not appear to carry genuine forward-return content for any of the three major USD pairs tested.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=20`. **GBP/USD variant budget: 20 of 40 used, 20
remaining.**
