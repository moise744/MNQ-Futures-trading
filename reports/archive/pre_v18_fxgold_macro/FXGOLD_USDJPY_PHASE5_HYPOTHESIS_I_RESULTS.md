# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis I Results: FOMC Meeting-Tier Volatility Impact (SEP vs. Intermeeting Decisions)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_I_PREREGISTRATION.md`.

## Result: **SUPPORTED** at the raw-edge level — the first SUPPORTED hypothesis in this track's Phase 5 work, reported with full rigor and explicit caveats, not overclaimed

## Gate 1 — Development block (2008-2016)

36 SEP meetings, mean |2-day reaction return| = 0.01117 (≈1.12%). 36 intermeeting decisions, mean |reaction| =
0.00688 (≈0.69%). Difference = +0.00429 (≈43 basis points), **p=0.0276** — statistically significant, correctly
signed (SEP > intermeeting), 95% CI = [+0.00053, +0.00831], entirely above zero.

**Gate 1 PASSES.**

## Gate 2 — Validation block (2017-2020)

15 SEP meetings, mean |reaction| = 0.00757. 16 intermeeting decisions, mean |reaction| = 0.00496. Difference =
+0.00261, **p=0.0448** — statistically significant, correctly signed, 95% CI = [+0.00009, +0.00506], again
entirely above zero (barely, at the lower bound).

**Gate 2 PASSES.**

## Overall: SUPPORTED

Both the development and (genuinely out-of-sample) validation gates independently clear the pre-registered
α=0.05 threshold, in the predicted direction, with confidence intervals excluding zero in both blocks. **This
is the first Phase 5 hypothesis in the entire FX & XAU/USD track to be SUPPORTED** — reported with the same
scrutiny as every NOT SUPPORTED result in this track, not treated with less skepticism because the outcome is
positive.

## Honest assessment — what this finding is, and is not

**What it is**: a real, replicated (dev → validation, independent blocks, no data reused between them),
statistically significant difference in the *magnitude* of USD/JPY's 2-day price reaction around FOMC meetings,
conditioned on meeting tier (SEP quarterly meetings vs. intermeeting decisions). The effect size is
economically meaningful, not merely statistically detectable: roughly 43bp more absolute movement around SEP
meetings in development, 26bp in validation — on a pair whose typical daily range is itself on the order of
50-80bp, this represents a genuinely larger-than-typical reaction, not a trivial one.

**What it is explicitly NOT, disclosed per this pre-registration's own §7**:
- **Not a directional trading signal.** This says nothing about which way USD/JPY moves around a SEP meeting,
  only that it tends to move further (in whichever direction the meeting's own content implies). A trading
  strategy would need its own separate directional component — none is claimed or implied here.
- **Not yet cost-net or execution-tested.** No transaction costs, slippage, or realistic fill assumptions have
  been applied (RESEARCH_RULES.md 0.4, 0.17) — this is a Stage 1 raw-edge finding, not an economically-tradable-edge
  (Category C) claim.
- **Modest sample sizes, disclosed honestly, not glossed over**: 72 total meetings in development, 31 in
  validation — real, but not large. The validation-block confidence interval's lower bound (+0.00009) sits
  extremely close to zero; a slightly different sample or window construction could plausibly have failed to
  clear significance. This is disclosed as a genuine, not hypothetical, fragility concern, not treated as an
  unqualified robust finding.
- **The SEP-month classification is an approximation** (calendar month ∈ {3,6,9,12}), not the Fed's own
  official quarterly-SEP flag, disclosed in the pre-registration §3.
- **No holdout was available for this hypothesis** (§4 of the pre-registration) — the FOMC-date source used
  does not currently extend past 2020, so there is no genuinely fresh, never-touched period (analogous to this
  track's own standard 2025-present reserved holdout) to independently confirm this finding a third time. This
  is a real, disclosed limitation on how much confidence this specific result should carry relative to a
  hypothesis validated across the track's own full standard three-way split.

## What this licenses next, per RESEARCH_RULES.md 0.2 and 0.20

Per this track's own Discovery/Validation separation (0.20), this is a validated **raw edge** — it licenses
further signal/entry and execution-layer research (0.2), it is not itself a strategy or a deployment
candidate. A well-motivated next step, not performed in this same round (0.7's discipline against expanding a
just-tested hypothesis's own scope in the same session): a genuinely fresh, independently pre-registered
hypothesis testing whether this SEP-meeting volatility premium is economically capturable net of realistic
costs via a volatility-selling or straddle-style construction (which would not require a directional view),
or extending the FOMC-date pipeline to 2021+ via a different verified source so this finding can eventually be
tested against this track's own standard validation/holdout windows.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=9`. **USD/JPY variant budget: 9 of 40 used, 31
remaining.**
