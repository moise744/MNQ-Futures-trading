# MNQ — Phase 5 — Hypothesis SSSS Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the eleventh hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 121 of 135 used before this trial, 14 remaining — 13 remaining after this one.

---

## 1. Mechanism and motivation

**RRRR's own frozen multi-timeframe trend-context construction, with a shorter (5-minute) forward horizon —
a genuine statistical-power increase, not a re-specification chasing significance.**

**Directly, honestly motivated by RRRR's own near-miss, disclosed reasoning stated before any result is
seen**: RRRR (60-minute trend context, 10-minute forward horizon) found a genuine near-miss on its own
primary claim (counter-trend group: r=−0.0252, p=0.0896) with a materially informative cross-group contrast
(the trend-aligned comparison group showed the opposite sign). RRRR's own sequential, non-overlapping
observation-selection rule skips `FORWARD_MINUTES` bars after each kept observation — at a 10-minute horizon,
this yields roughly one qualifying, non-overlapping observation per 10-minute stretch of the RTH session. A
5-minute horizon, applied to the *identical* signal/trend-context/predictor construction, would allow roughly
**double** the number of independent, non-overlapping observations per day — directly increasing statistical
power on the same underlying claim, not adjusting any threshold, window, or classification rule in a way that
could plausibly "help" the p-value for reasons other than genuine added power. This is disclosed explicitly,
in advance, as the sole reason for this specific parameter choice.

**This is a legitimate new hypothesis variant (RESEARCH_RULES.md 0.19), not a forbidden re-specification of RRRR
itself**: RRRR's own frozen construction and its own NOT SUPPORTED disposition are entirely unchanged and
unaffected by this trial — this is a structurally distinct, freshly pre-registered hypothesis using a
different forward horizon, exactly matching this project's own established precedent for testing the
identical underlying claim at greater statistical power (e.g., the FX & XAU/USD track's own pooled cross-pair
meta-analyses, built specifically to address an underpowered-but-real-looking per-pair near-miss).

**Data**: MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11) — reuses RRRR's own already-verified trend-
context construction exactly, with only the forward horizon changed.

## 2. Construction, fixed in advance

- **60-minute trend classification, counter-trend/trend-aligned split, and predictor: byte-for-byte identical
  to RRRR.**
- **The ONLY change**: `FORWARD_MINUTES` = **5** (instead of RRRR's own 10), applied consistently to both the
  forward-return target computation and the sequential non-overlapping observation-selection interval.
- **Sample/split**: development block (2020-2023), validation block (2024) only if the dev gate passes.

## 3. Decision rule (matching RRRR's own established structure)

**Gate 1 (dev, statistical, counter-trend group only)**: `block_bootstrap_correlation`, PASS requires p<0.05
AND correctly signed (negative).

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction (counter-trend group) on
2024, PASS requires p<0.05 AND correctly signed.

**SUPPORTED (as a raw edge) requires both gates.** The trend-aligned group's own result is reported for
context/comparison in both blocks but is not itself a pass/fail gate, matching RRRR's own convention.

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The forward horizon (5 minutes) and every other
parameter are frozen as of this document, reused verbatim from RRRR except for the single changed horizon.
