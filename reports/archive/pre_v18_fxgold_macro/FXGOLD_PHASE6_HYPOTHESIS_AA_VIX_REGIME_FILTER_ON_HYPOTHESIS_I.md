# FX & XAU/USD Track — Phase 6 (Stage 2) — Hypothesis AA as a Regime Filter for Hypothesis I's Execution Design

**Date:** 2026-08-23
**Status:** Descriptive/exploratory analysis, NOT a formal hypothesis test — no out-of-sample data remains to validate any pattern found (this track's own one-shot holdout was already permanently spent). Not logged against any variant budget.

---

## 1. Why this step

Hypothesis AA's own edge-to-instrument translation work (`FXGOLD_PHASE6_HYPOTHESIS_AA_STAGE2_TRANSLATION.md`) closed with one remaining honest path, explicitly named but not yet pursued: *"use the VIX→broad-dollar relationship as a regime/context filter for another pair's own future signal/entry work rather than as its own standalone tradable construction."* This is the first concrete attempt at that idea — connecting AA's own finding (VIX changes predict broad dollar strength) to Hypothesis I's own already-built execution infrastructure (the OCO straddle + stop-loss, "Variant C," `FXGOLD_PHASE7_HYPOTHESIS_I_OCO_STRADDLE_EXECUTION.md`).

**Motivating question**: does Variant C's own trade quality differ depending on the VIX regime prevailing ahead of each FOMC meeting? A plausible (not established) story: FOMC meetings occurring amid already-elevated market stress (high VIX) might produce cleaner, larger directional resolutions once the decision is known, while low-VIX/complacent-market meetings might see more indecisive, choppy price action regardless of the decision itself.

## 2. A disclosed, hard limitation before any result

**This track's own reserved 2025-present one-shot holdout was already permanently spent** (on Variant C itself, unconditioned, `FXGOLD_PHASE7_HYPOTHESIS_I_OCO_STRADDLE_EXECUTION.md` §10). **There is no further out-of-sample data available to validate any pattern found in this analysis.** This is explicitly a **descriptive, exploratory** split of the already-examined 2008-2024 sample — it cannot be formally validated the way this project's own standard two-gate discipline requires, and any pattern found is a lead for a future session (once more FOMC meetings accumulate beyond the current corpus), never a claim of a validated effect.

## 3. Construction

Reused Variant C's own already-computed pooled trade series (n=191, all three pairs, dev+validation+extension blocks) verbatim — no changes to entry, breakout, exit, or stop-loss logic. For each trade's own meeting date, found the most recent VIX close strictly before that date (the "pre-meeting VIX level"). Split the pooled sample via a simple median split (median = 17.55, computed from the sample itself) into "high VIX" (≥ median) and "low VIX" (< median) subsets, then compared each subset's own mean net return and significance.

## 4. Result

| Subset | n | Mean net log-return | Win rate | p-value |
|---|---|---|---|---|
| Full pooled (unconditioned, already reported) | 191 | +0.00145 (+0.145%) | 51.8% | 0.0616 |
| High VIX (≥ median 17.55) | 98 | +0.00123 (+0.123%) | 52.0% | 0.3168 |
| Low VIX (< median 17.55) | 93 | +0.00168 (+0.168%) | 51.6% | 0.0552 |

**The split does not cleanly discriminate in the direction the motivating story predicted — if anything, the low-VIX subset is marginally the stronger, cleaner half** (closer to the pooled sample's own significance level than the high-VIX subset, despite the smaller sample from splitting in half). Both halves are, as expected, individually weaker than the full pooled result (reduced power from halving the sample), but neither shows the "high-VIX meetings are cleaner" pattern the motivating question anticipated.

## 5. Interpretation

**This specific attempt to connect Hypothesis AA to Hypothesis I's own execution design does not add value.** The VIX-regime split neither strengthens the case for Variant C nor reveals a materially different, stronger sub-signal — it is, if anything, mildly informative in the *opposite* direction from what was proposed, though far too weak (both subsets individually non-significant, and this is explicitly not a formal test) to support any claim about *why* that might be. **Honest disclosure, not overclaiming**: this is a single, simple median-split exploration, not an exhaustive search of possible VIX-conditioning constructions — it closes out this one specific, simple version of the idea, not the broader concept of using AA as a context filter in general.

## 6. What does not change

Neither Hypothesis AA's nor Hypothesis I's own frozen dispositions are affected — this is exploratory Stage 2 engineering on already-closed findings, not a re-test of either (RESEARCH_RULES.md 0.7/0.20). Not logged against any variant budget. No further out-of-sample validation of any VIX-conditioned variant of Hypothesis I is possible on this track without new data extending past the current corpus.
