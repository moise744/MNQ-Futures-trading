# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis H Results: Extreme Single-Day Move Reversal

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_H_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — wrong-signed on both gates, completing a genuinely three-way-divergent cross-pair picture

## Gate 1 — Development block (2008-2021)

Threshold (frozen from GBP/USD's own dev block, 99th percentile of |daily return|): 0.01801 (≈1.8% — identical
value to EUR/USD-H's own threshold, both pairs sharing very similar dev-block volatility distributions at this
percentile). 44 qualifying extreme days out of 4,350 total (≈1.0%, as expected). r=+0.1539, p=0.2520 —
**wrong-signed** (predicted negative) and not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), using the same dev-block-frozen threshold

8 qualifying extreme days out of 931 total — a usable, if small, sample (unlike EUR/USD-H's own degenerate
2-day validation sample). r=+0.0163, p=0.9364 — wrong-signed and essentially flat.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation — completing a genuinely three-way-divergent cross-pair picture

**No two of the three pairs tested with this identical construction show the same result shape:**

| Pair | Dev r | Dev p | Validation n | Validation result |
|---|---|---|---|---|
| USD/JPY (L) | −0.2503 | 0.0876 (near-miss, correct sign) | 7 | wrong-signed, thin |
| EUR/USD (H) | −0.0745 | 0.6068 (weak, correct sign) | 2 | degenerate, uninterpretable |
| GBP/USD (H) | **+0.1539** | 0.2520 (**wrong sign**) | 8 | wrong-signed, weak but usable |

USD/JPY shows the strongest (if still non-significant) signal in the predicted direction; EUR/USD shows a much
weaker version of the same directional lean; GBP/USD reverses the sign entirely. **This three-way divergence
mirrors, in shape though not in magnitude, this track's own already-documented COT-positioning-extremity
replication** (`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_D_RESULTS.md`'s own cross-pair table, where no two
pairs shared the same pattern either) — a recurring theme in this track that mean-reversion-flavored
mechanisms, even when plausible in principle, do not appear to generalize uniformly across major USD pairs at
this sample-size scale, in contrast to the FOMC meeting-tier family's own unusually consistent cross-pair
replication.

**With this, the extreme-move-reversal replication is complete across all three pairs.** No hypothesis's own
frozen disposition changes (RESEARCH_RULES.md 0.7) — this is a cross-hypothesis synthesis, not a reopening. A less
extreme threshold (already named as a future candidate in the prior two legs of this family) remains the most
plausible way to gain the statistical power this specific rare-event construction currently lacks, should
this thread be revisited.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=8`. **GBP/USD variant budget: 8 of 40 used, 32
remaining.**
