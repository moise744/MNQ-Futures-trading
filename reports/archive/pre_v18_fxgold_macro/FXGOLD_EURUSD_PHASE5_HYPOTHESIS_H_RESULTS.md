# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis H Results: Extreme Single-Day Move Reversal

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_H_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block correctly signed but weak (materially weaker than USD/JPY-L's own near-miss); validation sample too small to be meaningfully interpretable at all

## Gate 1 — Development block (2008-2021)

Threshold (frozen from EUR/USD's own dev block, 99th percentile of |daily return|): 0.01801 (≈1.8%). 44
qualifying extreme days out of 4,368 total (≈1.0%, as expected by construction — the identical sample size as
USD/JPY-L's own 44, though the two pairs' underlying threshold values differ). r=−0.0745, p=0.6068 — correctly
signed (predicted negative) but **materially weaker** than USD/JPY-L's own comparable dev-block result
(r=−0.2503, p=0.0876) at the identical sample size.

**Gate 1 FAILS**, and does not even approach USD/JPY-L's own near-miss.

## Gate 2 — Validation block (2022-2024), using the same dev-block-frozen threshold

Only **2** qualifying extreme days out of 939 total — a genuinely degenerate sample. r=+1.0000, p=0.9768 —
wrong-signed, but the correlation coefficient itself is a **mathematical artifact of having only two data
points** (any two-point sample produces a correlation of exactly +1 or −1 by construction, carrying no real
statistical content) — this result is not meaningfully interpretable in either direction, not merely
underpowered.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A cross-pair contrast worth stating plainly**: EUR/USD's own version of this construction shows a
meaningfully weaker development-block effect than USD/JPY's own (r=−0.0745 vs. r=−0.2503 at the identical
sample size, n=44) — not merely "also underpowered," but a genuinely smaller point estimate. This is weak,
indirect evidence that whatever drives USD/JPY's own near-miss result (whether genuine partial reversal after
extreme moves, or noise that happened to look suggestive in that specific sample) does not generalize cleanly
to EUR/USD.

**The validation block is not usable for inference here at all** — 2 qualifying days is too few even to
discuss meaningfully, disclosed honestly rather than treated as a genuine (if weak) data point. This reflects a
structural property of applying a rare-event (~1%) threshold to a 3-year validation window: EUR/USD's own daily
volatility distribution over 2022-2024 apparently produced even fewer >99th-percentile-by-2008-2021-standards
days than USD/JPY's own did.

**Not chased into a follow-up this round** (RESEARCH_RULES.md 0.7) — a less extreme threshold (as already named as a
future candidate for USD/JPY-L) would apply here too, and is not re-proposed separately to avoid redundant
future-candidate listings; the two hypotheses' own future-candidate notes should be read together.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=8`. **EUR/USD variant budget: 8 of 40 used, 32
remaining.**
