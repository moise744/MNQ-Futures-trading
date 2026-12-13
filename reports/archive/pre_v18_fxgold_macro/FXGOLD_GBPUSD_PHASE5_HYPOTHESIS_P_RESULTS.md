# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis P Results: CFTC Positioning Flow (Trend-Confirmation)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_P_PREREGISTRATION.md`. The third and final leg of the CFTC
positioning FLOW replication (USD/JPY-V, EUR/USD-P, both already closed).

## Result: **NOT SUPPORTED** — dev correctly signed but weak, validation WRONG-signed and weak, breaking the flow family's own early uniformity

## Gate 1 — Development block (2011-2021)

n=546. **r=−0.0322, p=0.5028** — correctly signed (predicted negative) but weak, far from significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=157. **r=+0.0262, p=0.9380** — wrong-signed, essentially flat.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Completes the 3-pair CFTC positioning FLOW replication (USD/JPY-V, EUR/USD-P, GBP/USD-P)** — all three NOT
SUPPORTED, but the specific failure shapes are not uniform across all three, contrary to what the first two
legs alone suggested. USD/JPY-V and EUR/USD-P both showed the identical "correctly-signed-but-weak in both
blocks" pattern, which had looked like an emerging uniform null for the flow transformation, in explicit
contrast to the level transformation's own sharp 3-way divergence (Hypotheses G/D/D — no two pairs shared a
result shape there). **GBP/USD-P breaks that emerging pattern**: its development block is correctly signed but
weak (consistent with the other two), but its validation block flips to wrong-signed (r=+0.0262), the first
sign reversal anywhere in this specific flow family.

**A genuinely informative completion, not a simple "3-for-3 uniform null"**: two of three pairs (USD/JPY,
EUR/USD) show a consistent, weak, correctly-signed null across both blocks; the third (GBP/USD) shows the same
weak dev-block lean but reverses in validation. This is a materially milder form of divergence than the level
transformation's own 3-way split (which included a significant-wrong-signed result and a genuine
near-significant near-miss in the theory's own predicted direction) — here, no pair comes close to
significance in either direction at any point, so the "divergence" is a sign flip among otherwise uniformly
weak, low-information results, not three genuinely different economically-meaningful findings. **Combined
picture across the whole CFTC positioning family (level + flow, all three pairs, six total tests)**: no
transformation of this data, on any pair, has produced a result stronger than a near-miss (GBP/USD-D's own
validation-block r=−0.1269, p=0.0764, remains the strongest result in the entire family) — the data source
itself does not appear to carry robust 1-week-forward predictive content for major USD pairs under either
framing tested so far.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=16`. **GBP/USD variant budget: 16 of 40 used, 24
remaining.**
