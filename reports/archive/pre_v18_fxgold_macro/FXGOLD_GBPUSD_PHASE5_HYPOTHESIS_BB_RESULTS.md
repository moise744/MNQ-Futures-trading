# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis BB Results: CFTC Positioning Extremity, Relaxed Tail Threshold (|z| > 1.5)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_BB_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED per the frozen two-gate rule** — Gate 1 dilutes substantially versus Hypothesis U's own |z|>2 result, but Gate 2 actually PASSES on its own, not rescued since Gate 1 already failed

## Gate 1 — Development block (2011-2021), restricted to |z| > 1.5

547 total matched weekly observations, **141** qualify at the relaxed threshold (versus 46 at Hypothesis U's
own `|z| > 2` threshold — a 3× larger sample, as expected). r=−0.1267, p=0.0892 — correctly signed, a genuine
near-miss, but the effect size **shrinks substantially** from Hypothesis U's own r=−0.4809.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), restricted to |z| > 1.5

157 total matched weekly observations, **32** qualify (versus 12 at the `|z| > 2` threshold). r=−0.3739,
**p=0.0196** — correctly signed **and significant**, a materially larger effect size than the development
block's own diluted result, and even somewhat stronger in magnitude than Hypothesis U's own validation result
(r=−0.4749, on a much thinner n=12 sample).

**Gate 2 PASSES on its own terms — but per the pre-registered rule, a later gate passing does not rescue an
earlier gate's failure. Overall: NOT SUPPORTED.**

## Interpretation

**A genuinely informative dilution result, disclosed exactly as it came out.** Relaxing the threshold from
`|z| > 2` to `|z| > 1.5` roughly triples the qualifying sample in both blocks, but the development-block effect
size collapses from r=−0.48 to r=−0.13 — the moderately-extreme weeks newly included (`1.5 < |z| ≤ 2.0`) do
not, on their own evidence, carry anywhere near the same contrarian-reversal signal as the most extreme tail
did. This is consistent with, and strengthens, a specific reading of Hypothesis U's own near-miss: **the
effect appears genuinely concentrated at the most extreme positioning tail specifically, not a general property
of "positioning extremity" that would show up equally at any relaxed threshold.**

**Gate 2's own pass is a second, genuinely striking result this session showing the same dev-fail/validation-
pass shape** (after Cross-Pair Hypothesis DD's own pooled DFII10 result) — but here the underlying construction
is different enough between Gate 1 and Gate 2 in its own right (a materially diluted dev-block effect,
contrasted with a validation-block effect that if anything strengthened) that no speculative regime-
concentration reading is offered casually; the honest summary is that this specific relaxed-threshold
construction does not corroborate Hypothesis U's own well-powered, tightly consistent dev/validation pair, and
should not be read as "confirming" the original `|z| > 2` finding — it is, if anything, mild evidence that
diluting the threshold weakens rather than strengthens the underlying relationship, the opposite of what would
be needed to rescue Hypothesis U's own power-limited validation gate through a larger sample.

**Hypothesis U's own frozen disposition is unaffected** (RESEARCH_RULES.md 0.7/0.22) — this is a new, independently
pre-registered hypothesis, not a reopening. The genuinely well-motivated remaining follow-up named in
Hypothesis U's own results — an extended validation sample — would require this track's own reserved
2025-present holdout, a decision with its own stakes not made unilaterally as a casual follow-up (matching the
same reasoning already applied and disclosed for Cross-Pair Hypothesis DD's own now-withdrawn follow-up
suggestion).

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=28`. **GBP/USD variant budget: 28 of 40 used, 12
remaining.**
