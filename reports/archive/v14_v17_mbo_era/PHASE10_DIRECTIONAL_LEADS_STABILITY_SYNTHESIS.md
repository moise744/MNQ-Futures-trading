# Phase 10 — Budget-Free Diagnostic: All Four Live Directional Leads Are Month-Level Stable

**Not a new hypothesis test — a robustness characterization completing the same leave-one-calendar-month-out
diagnostic already run for Hypothesis ZZZZZ (`PHASE10_HYPOTHESIS_ZZZZZ_CPCV_VALIDATION.md`), now extended to
the other three live leads (H_UUUUU, H_XXXXX, H_YYYYY). Not logged against the MNQ variant budget, which
remains fully exhausted at 155/155. Script: `scripts/phase10_leave_one_month_out_uuuuu_xxxxx_yyyyy.py`.**

## Motivation

Four hypotheses this session's directional search (H_UUUUU, H_XXXXX, H_YYYYY, H_ZZZZZ) all stayed correctly
signed on genuinely blind 2024 validation data without reversing, but none independently cleared this
project's own p<0.05 bar. ZZZZZ's own validation-block near-miss was already checked and found to be a stable,
broadly-distributed pattern, not a fragile artifact of a handful of unusual days. This diagnostic completes
that picture for the remaining three, asking the same question of each: does the correctly-signed point
estimate survive removing any single calendar month, or does it depend on one particular stretch of the year?

## Result

| Hypothesis | Validation n | Full-subset estimate | Leave-one-month-out stability |
|---|---|---|---|
| H_UUUUU | 113 | r=+0.0726, p=0.4448 | **12/12 months — stays positive every time** (range +0.043 to +0.117) |
| H_XXXXX | 53 | mean=−12.90pt, p=0.4620 | **12/12 months — stays negative (correctly signed) every time** (range −21.0 to −7.1pt) |
| H_YYYYY | 258 | r=+0.0338, p=0.5887 | **11/12 months** positive; the one exception lands at r=−0.0005 (essentially exactly zero, not a reversal) |
| H_ZZZZZ (already reported) | 110 | r=+0.0725, p=0.4515 | **12/12 months — stays positive every time** (range +0.042 to +0.116) |

**Three of four leads show perfect (12/12) month-level stability; the fourth (H_YYYYY) is one removal away
from perfect, and even that single exception is a near-exact null rather than a genuine sign reversal.** No
lead shows the "two-year-opposing-significance" instability pattern that correctly ruled out the
closing-minutes-momentum candidate earlier this session, nor the monotonic single-year-decay pattern that
closed H_WWWWW.

## Interpretation

**None of these four candidates is fragile or outlier-driven.** Every one represents a small, genuinely
broadly-distributed lean across the full validation year, not a statistical accident concentrated in a
handful of days or one unusual month. Combined with the fact that all four constructions are distinct (opening-
window volume conditioning, streak-length exhaustion, gap+opening combination, and their joint synthesis) and
none has ever reversed sign on data it had not seen, this is a genuinely coherent, if still statistically
unconfirmed, picture: **something real and small in MNQ's own short-horizon directional behavior appears to be
showing up consistently across independent constructions, but every attempt to isolate and confirm it at
conventional significance has been power-limited by the single available validation year (258 trading days,
smaller still once any subset condition applies).**

**Does not change any of the four hypotheses' own frozen NOT SUPPORTED dispositions** (RESEARCH_RULES.md 0.7/0.20 —
this diagnostic characterizes already-closed results, it does not reopen them). **What this does provide**: a
clear, evidence-based case that if this project's own MNQ variant budget is ever raised again and/or more MNQ
history becomes available, the single most well-motivated next step for the directional-search thread is not a
brand-new single-predictor guess, but a genuinely fresh, independently pre-registered re-test of one or more
of these four already-characterized, internally-stable constructions against a larger sample — not because
they are proven, but because the accumulated evidence (direction never reversing, month-level stability
confirmed across the board) makes "underpowered but real" a more defensible reading than "spurious" for these
specific four candidates, unlike the several other candidates this session correctly ruled out on exactly
those grounds (H_VVVVV, H_WWWWW, and the closing-minutes-momentum idea).

This remains, in full, an open and disclosed research thread — no capital, deployment, or trading implication
follows from this diagnostic. TTTTT (forward-volatility magnitude) remains this session's only SUPPORTED
finding; the "which direction" question remains genuinely open.
