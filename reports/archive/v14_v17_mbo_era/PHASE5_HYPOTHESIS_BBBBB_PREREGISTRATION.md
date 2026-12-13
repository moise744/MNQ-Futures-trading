# MNQ — Phase 5 — Hypothesis BBBBB Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the twentieth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 130 of 135 used before this trial, 5 remaining — 4 remaining after this one.

---

## 1. Mechanism and motivation

**A joint (multivariate) regression combining Hypothesis XXXX's own validated predictor (VIX level) and
Hypothesis AAAAA's own validated predictor (MNQ's own trailing RTH range) — testing whether VIX carries
independent forward-volatility information for MNQ beyond what MNQ's own already-known recent range already
reveals. A genuinely new, additive research question, not a re-specification of either already-closed
individual hypothesis.**

**Why this is legitimate, not a forbidden re-test (RESEARCH_RULES.md 0.7/0.19)**: neither XXXX's nor AAAAA's own
frozen SUPPORTED disposition is questioned, altered, or re-tested here — both stand exactly as closed. This
trial asks a structurally different, additive question, matching the established convention this session
already used for the COT-concentration family (VVVV/WWWW's own joint-model precedent): once two predictors are
each independently shown to matter, does either one remain informative once the other is controlled for, or
does one simply proxy for the other? Volatility clustering (AAAAA) and VIX-based volatility spillover (XXXX)
are two different, independently well-established mechanisms in the general finance literature — this trial
tests whether they are, for MNQ specifically, providing genuinely separable information or largely overlapping
(since VIX and realized-volatility measures are themselves known to correlate with each other in general).

**Mechanism**: if VIX's own predictive power for MNQ's forward range operates purely through a channel already
captured by MNQ's own recent realized volatility (i.e., VIX is elevated mainly because realized volatility has
already been elevated, and that alone explains the forward persistence), VIX's own coefficient should weaken
or vanish once trailing MNQ range is included. If VIX instead reflects genuinely forward-looking,
market-wide information not yet expressed in MNQ's own recent price action (a forward-looking risk assessment,
not merely a backward-looking echo), its own coefficient should remain significant net of the trailing-range
control.

**Data**: `data/external_macro/fred_vixcls.csv` and MNQ's own already-computed daily RTH range — both already
owned and already used individually in XXXX and AAAAA (RESEARCH_RULES.md 0.11 reuse).

## 2. Construction, fixed in advance

- **Predictors** (both z-scored on the dev block's own mean/std, frozen, applied unchanged to validation):
  - `vix_close_z`: VIX close on day *t* (identical to XXXX's own construction).
  - `trailing_rth_range_z`: MNQ's own RTH range on day *t* (identical to AAAAA's own construction).
- **Outcome**: MNQ's own RTH range on the next available trading day after day *t* (identical construction to
  both prior trials — the VIX-based next-available-day lookup, since VIX's own date series can have gaps
  AAAAA's pure MNQ-internal series does not).
- **Model**: joint OLS, `fwd_rth_range ~ const + vix_close_z + trailing_rth_range_z`, fit separately on the dev
  block and validation block.
- **Sample/split**: development block (2020-01-01 through 2023-12-31), validation block (2024) only if both
  dev gates pass.

## 3. Decision rule

**Primary claim under test: does VIX carry independent information net of MNQ's own trailing range?**

**Gate 1 (dev)**: `vix_close_z`'s own coefficient, in the joint model, must be **positive** and
**statistically significant at p<0.05**. `trailing_rth_range_z`'s own coefficient is reported alongside for
transparency (matching this session's established honest joint-model convention) but is not itself gated —
it was already independently validated in Hypothesis AAAAA.

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction, refit fresh on 2024
alone. VIX's own coefficient must again be positive and significant at p<0.05.

**SUPPORTED requires both gates** — meaning VIX adds genuine, independent, out-of-sample-replicated
information beyond MNQ's own already-known volatility persistence.

## 4. Honest scope statement

**Raw EDGE-layer test only (RESEARCH_RULES.md 0.2), not a trading signal, even if SUPPORTED.** All four possible honest
outcomes are named in advance, per this session's own established joint-model interpretive convention: (a) VIX
significant, trailing range not — VIX carries the real information, trailing range was a proxy; (b) trailing
range significant, VIX not — the reverse; (c) both significant — a genuinely richer two-factor forecast, worth
developing into a combined volatility model; (d) neither significant — the individual single-predictor
significances were driven by their own mutual correlation, not two truly separable effects. Any of these four
outcomes is reported honestly; none is treated as more or less desirable than another.

## 5. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The two predictors, the outcome, the joint model, and the
two-gate decision rule (on VIX's own coefficient specifically) are all frozen as of this document.
