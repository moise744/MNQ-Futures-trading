# MNQ — Phase 5 — Hypothesis NNNN Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED. Dev block cleared both gates for the first time in this signal family's
history; validation block failed decisively. A genuine, important overfitting cautionary result.

---

## 1. Construction (unchanged from pre-registration)

XXX's own frozen Bollinger-touch reversion signal, reused byte-for-byte, with LLLL's own midpoint trigger,
but the trail level set to a small ADVERSE offset (25% of the entry-to-midpoint distance given back) instead
of LLLL's own exact breakeven or MMMM's own locked-in profit — the symmetric opposite of MMMM. Full frozen
pre-registration: `reports/PHASE5_HYPOTHESIS_NNNN_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

**Gate 1 (dev, statistical)**: n=14,149, mean = **+0.5048** points, **p = 0.0000** — correctly signed and the
strongest significance of any trial in this signal family. **PASS.**

**Gate 2 (dev, materiality)**: mean (+0.5048) **exceeds** the 0.5-point floor. **PASS.**

**This is the first time ANY hypothesis in this entire small-stop/1-minute family — 18 constructions across
this whole research thread — has cleared both dev-block gates.**

**Gate 3 (validation, 2024)**: n=3,487, mean = **−0.0882** points, **p = 0.8300** — wrong-signed and nowhere
close to significance. **FAIL, decisively.**

**Overall decision: NOT SUPPORTED.** Per this family's own three-gate rule, all three gates are required —
Gate 3's decisive failure closes this hypothesis regardless of how strong the dev-block result looked.

**Full four-point comparison across this signal's own trail-level sequence:**

| Trial | Trail level at midpoint | Dev mean | Dev p | Dev floor | Validation |
|---|---|---|---|---|---|
| LLLL | Exact breakeven | +0.4958pt | 0.0010 | short by 0.0042pt | not reached (Gate 2 failed) |
| MMMM | +25% locked-in profit | +0.4846pt | 0.0010 | short by 0.0154pt | not reached (Gate 2 failed) |
| **NNNN** | **−25% give-back** | **+0.5048pt** | **0.0000** | **CLEARED** | **FAILED (mean=−0.09pt, p=0.83)** |

## 3. Decision and interpretation — stated with full honesty, not softened or chased further

**NOT SUPPORTED.** The dev-block result is genuinely the strongest this family has ever produced — but the
validation-block result is a decisive, wrong-signed failure, not merely underpowered (a large sample, n=3,487,
and a p-value of 0.83 leave no ambiguity). This is a textbook demonstration of exactly the failure mode this
project's own dev/validation split discipline exists to catch: a small, somewhat arbitrary parameter choice
(here, the specific 25% give-back fraction) landing on a dev-block-favorable value that does not represent a
genuine, regime-stable property of the underlying market, and instead reflects noise specific to the 2020-2023
development sample.

**This closes the trail-level parameter search along this specific axis — no further give-back or locked-in
fraction should be tried next.** Trying a different fraction now (e.g., 15% or 35%, hoping to find one that
also clears validation) would be precisely the threshold-chasing behavior RESEARCH_RULES.md 0.7 and 0.21 exist to
prevent, especially now that this specific result has already been observed. The three-point comparison above
(MMMM tighter/hurt, LLLL exact/closest-real-near-miss, NNNN looser/dev-passed-but-validation-failed) is a
complete, honest picture of this one execution-layer dimension for this signal — not a partial result to keep
refining.

**What remains valid**: LLLL's own result (Gate 1 PASS, Gate 2 missed by 0.0042pt, never reached Gate 3) is
still, on its own terms, the most defensible near-miss in this family — it did not chase a dev-block-only
number the way NNNN's own choice did, since LLLL's trail level (exact breakeven) is the single most
theoretically neutral, parameter-free choice among the three (no fraction to tune at all). NNNN's own result
does not change LLLL's own frozen disposition (RESEARCH_RULES.md 0.7) — it is new, additional evidence about this
specific signal's own trail-design fragility, disclosed honestly as a caution against over-interpreting any
single dev-block pass on this signal going forward.

**MNQ variant budget: 117 of 135 used, 18 remaining.**
