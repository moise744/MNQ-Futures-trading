# MNQ — Phase 5 — Hypothesis KKKK Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the second hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25).
MNQ variant budget: 113 of 115 used before this trial, 2 remaining — **1 remaining after this one**, regardless
of outcome.

---

## 1. Mechanism and motivation

**Mechanism-derived exit (band-midpoint target) for the already-validated Bollinger-touch reversion signal,
isolating the EXECUTION/EXIT layer for the first time in this family.**

**Directly, honestly motivated by this family's own single closest near-miss, not a blind guess**: Hypothesis
WWW (1-minute Bollinger Band touch mean-reversion) found a **statistically real** effect — Gate 1 passed
cleanly (mean=+0.259pt, p=0.0010, n=14,149) — but fell short of the 0.5-point materiality floor. Hypothesis
XXX (WWW's own identical signal, with a 1.5×ATR(20) stop replacing the tight bar-extreme stop) nearly doubled
the mean edge (+0.493pt) and missed the floor by only **0.007 points** — the single closest near-miss in the
entire small-stop family. Both WWW→XXX (stop-width) and HHHH→IIII (stop-width, a different signal) have now
isolated the **stop** as a variable. **No trial in this family has ever isolated the EXIT/TARGET design** —
every trial, including WWW/XXX, exits either at the stop or after a fixed 10-minute clock, regardless of what
the price has actually done in between.

**A fixed-time exit is not mechanism-derived for a mean-reversion trade — the reversion thesis has an
explicit, obvious target: the level price deviated FROM.** For a Bollinger-touch trade, that target is the
band's own rolling midpoint (the 20-period mean the price extended away from). RESEARCH_RULES.md §0.2 explicitly calls
for testing "whether letting winners run (trailing) or taking a fixed target performs better for that specific
mechanism — tested head-to-head, not assumed" — this exact test has never been run for this signal. **A clock
that has no relationship to the mechanism can cut a genuinely completing reversion short before it reaches its
own natural target, or hold a stalled, directionless trade for the full window waiting for a clock that was
never going to help it** — either failure mode would directly explain why XXX's own edge, though real, fell
just short of the cost floor.

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: the corpus repeatedly emphasizes
mechanism-derived, not arbitrary, exit/target design as a distinct research dimension from entry or stop — a
two-unit scale-out to a partial target with the remainder held to the original stop; "amplitude" (seed #76) as
an independent forecast dimension from direction, with its own ATR-scaled target; a "set it and forget it"
trailed conversion of a reactive trade. **None of this is copied or reimplemented as-is** — this hypothesis
tests an original, independently-specified exit rule (a return to a Bollinger Band's own rolling midpoint,
computed exactly as WWW/XXX's own already-frozen band construction), not a reproduction of any named BK
system's specific target/scale-out mechanics.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: unchanged from WWW/XXX — momentum-chasing participants who buy/
sell into a short-term price extension are the structural losers once that extension mean-reverts. This
hypothesis does not propose a new entry mechanism or a new loser population — it tests whether the *execution*
of an already-real signal can be improved by exiting at the mechanism's own natural target rather than an
arbitrary clock.

**Data**: XAU — no, MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11) — reuses WWW/XXX's own already-
verified signal, band, and stop construction exactly.

## 2. Construction, fixed in advance

- **Signal, band, and stop: byte-for-byte identical to Hypothesis XXX**, reused verbatim (RESEARCH_RULES.md 0.11) —
  1-minute bars, 20-period rolling Bollinger Bands (2×std), signal = a bar's close touching/exceeding either
  band, entry at the next bar's own open, stop = 1.5×ATR(20) (computed causally, no lookahead), predicted
  direction = reversion (fade the touch).
- **The ONLY change, isolated as a single variable (matching the WWW→XXX and HHHH→IIII isolated-variable
  precedent exactly)**: an EARLY exit condition added on top of the existing stop and 10-minute time-exit,
  never extending the maximum hold window beyond XXX's own 10 minutes. On each bar of the hold, checked in this
  fixed priority order: (1) has the stop been hit this bar? — exit at the stop. (2) has price returned to (or
  crossed through) the signal bar's own rolling 20-period mean (the band's own midpoint, computed at the
  signal bar) — exit at that midpoint level. (3) neither — continue holding, up to the existing 10-bar cap,
  at which point exit at the close of the 10th bar exactly as WWW/XXX already do.
- **Hold**: maximum 10 minutes, unchanged from WWW/XXX — this is a genuinely single-variable test (exit
  condition only), not a combined exit-and-longer-hold change.
- **Sample/split**: development block only (2020-2023), matching WWW/XXX/AAAA's own established convention
  for this signal family — this family has never run a formal validation-block gate for the Bollinger-touch
  signal (WWW/XXX both closed on Gate 1/2 dev-block-only results), so this trial matches that same convention,
  not a new split design.

## 3. Decision rule (matching WWW/XXX's own two-gate structure exactly)

**Gate 1 (statistical)**: `block_bootstrap_mean` on the signed edge return, PASS requires p<0.05 AND correctly
signed (positive, reversion direction — matching WWW/XXX's own convention).

**Gate 2 (materiality)**: mean signed edge return must exceed this family's own standing 0.5-point materiality
floor.

**SUPPORTED requires both gates.** No separate cost-net Gate 3 beyond the materiality floor — matching WWW/
XXX's own established convention for this specific signal (a spread-based cost-net check is a Stage 2
question for a signal that survives Stage 1, not repeated at every single-variable isolation step in this
family, consistent with how XXX itself was reported).

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The signal, band, stop, midpoint-exit priority order, and
maximum hold window are all frozen as of this document, reused verbatim from XXX except for the single added
early-exit condition. **This is the second-to-last trial in the MNQ variant budget — 1 will remain after this
one, regardless of outcome.**
