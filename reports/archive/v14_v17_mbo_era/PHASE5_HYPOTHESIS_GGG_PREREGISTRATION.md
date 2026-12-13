# MNQ Phase 5 — Hypothesis GGG: Real Yield (DFII10) Direct Effect on MNQ

**Status: pre-registered, frozen before any result is computed.**

## 1. Motivation and mechanism

Hypothesis FFF's own stated mechanism (`PHASE5_HYPOTHESIS_FFF_PREREGISTRATION.md` §1) is that a rising
breakeven, when nominal yields are relatively stable, mechanically reflects **falling real yields** — and
falling real yields lower the discount rate applied to Nasdaq-100's unusually long-duration growth-stock cash
flows. FFF tested the breakeven **composite** (DGS10−DFII10), which conflates real-yield moves with
nominal-yield moves. This hypothesis isolates the stated mechanism directly: **DFII10's own daily change**,
with no breakeven composite involved.

**Predicted sign, stated in advance**: since a RISING breakeven with stable nominal yields implies FALLING
real yields, and FFF found rising breakeven correlates with rising MNQ, the direct real-yield prediction is
the mirror image: **rising real yield (DFII10) → falling MNQ; falling real yield → rising MNQ** — a NEGATIVE
correlation between DFII10's daily change and MNQ's same-day return. This is the standard, textbook
"real rates vs. long-duration growth-stock valuation" direction, not a novel claim.

**Named loser**: same as FFF — traders/systems slow to reprice long-duration equity valuations in response to
a same-day real-yield move. Same honestly-disclosed limitation as FFF: a timing-based edge, not a forced-seller
mechanism, and the same competing "contemporaneous same-day news" explanation applies.

## 2. Construction, fixed in advance

- **Signal**: DFII10's own daily change (no threshold/conditioning at this stage — pooled, unconditioned test,
  matching H43's own first-stage design before any magnitude conditioning was layered on).
- **Direction**: `-sign(DFII10_change)` (short MNQ on rising real yield, long on falling) — the negative-sign
  prediction stated above, fixed in advance, not fit to the data.
- **Data**: MNQ continuous front-month daily bars, same corpus/loading convention as FFF.
- **Split**: dev block 2020-2023, validation block 2024 — identical convention to FFF, for direct
  comparability. 2025 holdout untouched.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(DFII10_change, mnq_return) — must be NEGATIVE (matching
the stated prediction) and p<0.05.

**Gate 2 (dev block)**: mean signed edge (using the −sign(DFII10_change) direction convention) vs. the
track's own 2.0pt materiality floor.

**Gate 3 (validation block)**: same construction, tested fresh on 2024, must also show a negative,
significant correlation. SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of the 2 remaining reserved trials — owner explicitly directed continued MNQ hunting.
MNQ track: 83/85 before this trial, 84/85 after, 1 remaining.
