# FX & XAU/USD Track — USD/JPY-Ledger Phase 5 — Hypothesis AA Results: VIX vs. Broad Dollar Index (Direct Test of "USD as Dominant Safe Haven")

**Track:** FX & XAU/USD, ledger: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_AA_PREREGISTRATION.md`.

## Result: **SUPPORTED** — both gates pass decisively, with a remarkably stable point estimate between development and validation blocks. The track's SECOND supported hypothesis, and materially stronger/more stable than the first.

## Gate 1 — Development block (2008-2021)

n=3,201 matched trading days. **r=+0.1571, p=0.0000**, CI=[+0.0987, +0.2159] — strongly significant, correctly
signed (predicted positive), CI comfortably excludes zero.

**Gate 1 PASSES.**

## Gate 2 — Validation block (2022-2024)

n=704 matched trading days. **r=+0.1561, p=0.0000**, CI=[+0.0812, +0.2322] — strongly significant, correctly
signed, CI comfortably excludes zero. **The point estimate is almost identical to the development block's own**
(+0.1571 vs. +0.1561, a difference of 0.0010) — this is not merely a pass, it is a strikingly stable pass, the
kind of cross-block consistency this track has rarely seen (contrasted with, e.g., Hypothesis I's own
validation-block CI barely excluding zero, or the many dev-fail/validation-pass or reversal patterns
documented across this track's own macro-predictor families).

**Gate 2 PASSES.** Overall: **SUPPORTED.**

## Interpretation

**This is a direct, first-order confirmation of the "USD as dominant safe haven" reading that Hypotheses C and
Z could each only imply indirectly.** Rising VIX (broad market risk aversion) is associated with a broadly
stronger US dollar (against its own full trade-weighted basket, not any single currency), at a strength and
stability that neither of the two pair-specific hypotheses motivating this test came close to matching:

- **Hypothesis C** (VIX vs. USD/JPY): found the *opposite-of-classic-framing* wrong sign, but was tested as a
  falsification of "JPY strengthens" — a decisively wrong-signed, not a positively-supported, result.
- **Hypothesis Z** (AAII sentiment vs. USD/JPY): found a significant but comparatively weak wrong-signed
  development-block result (r=+0.0807), not corroborated by its own validation block.
- **Hypothesis AA** (this hypothesis, VIX vs. the broad dollar index directly): a much larger effect size
  (~2x Hypothesis Z's own dev-block magnitude), significant at p<0.0001 in BOTH blocks, with near-identical
  point estimates across blocks — the clearest, most direct, and most robust evidence this track has produced
  for any single claim so far, on either side of SUPPORTED or NOT SUPPORTED.

**What this does and does not establish**: this is a raw-edge finding only (RESEARCH_RULES.md 0.2/0.20) — it says the
US dollar broadly strengthens when VIX rises, at a statistically robust and remarkably stable magnitude. It
does **not** by itself establish a tradable strategy: no entry timing, execution modeling, transaction-cost
analysis, or position sizing has been done (0.2's own explicit sequencing — signal/entry and execution research
come only after a raw edge is shown credible, which this result now does). It also does not, on its own,
explain *why* USD/JPY specifically (Hypotheses C, Z) shows the wrong sign relative to the classic JPY-safe-
haven framing — a plausible, still-unproven reading is that JPY's own dynamics (carry-trade funding flows, BoJ
policy stance) compete with or are dominated by the dollar's own even-stronger safe-haven bid on this
particular pair, but this hypothesis does not directly test that specific mechanism, only the broader dollar-
strengthens-on-VIX-rise claim.

**This is now this track's second SUPPORTED hypothesis, materially more robust on its own terms than the
first (USD/JPY Hypothesis I).** Both remain raw-edge findings, not validated strategies. Given this result's
own strength and stability, natural next steps (not performed this round, per RESEARCH_RULES.md 0.7's discipline
against chasing a result in the same session it was found) include: signal/entry-layer research on this
specific relationship (0.2); testing whether the effect holds using DTWEXBGS's own individual constituent-
currency legs one at a time to see whether it is broad-based or driven by one or two dominant components;
and testing whether the SAME broad-dollar-strengthens-on-VIX-rise relationship, now established as real,
explains USD/JPY-C's and USD/JPY-Z's own wrong signs directly (e.g., a joint regression of USD/JPY's own
forward return on both VIX and DTWEXBGS simultaneously, to see whether USD/JPY's own JPY-specific component
still shows the classic safe-haven sign once the dollar's own broad-strength effect is controlled for).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=27`. **USD/JPY variant budget: 27 of 40 used, 13
remaining.**
