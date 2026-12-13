# MNQ Phase 5 — Hypothesis IIII: MBO Large-Trade Continuation, ATR-Scaled Stop (HHHH's Own Named Follow-Up)

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new hypothesis, not a reinterpretation

**Directly named as the well-motivated follow-up in Hypothesis HHHH's own results** (`PHASE5_HYPOTHESIS_HHHH_RESULTS.md`
§2): HHHH's own signal (a large single trade in the top 1% of the dev block's own RTH trade-size distribution,
predicting continuation) came back correctly signed and material (mean=+0.9463pt, nearly double the 0.5pt
floor) but underpowered (p=0.168, n=456) — with a 75.7% stop-hit rate diagnosed as a plausible partial
explanation, the same pattern already seen and successfully addressed once before in this family
(Hypothesis WWW → Hypothesis XXX). This trial applies the exact same isolated-variable fix: **everything about
HHHH's own frozen construction is unchanged except the stop**, which is replaced with a standard, non-tuned
ATR-scaled distance instead of the containing 1-minute bar's own tight extreme.

**This is not a re-specification of HHHH's own already-seen result** — HHHH's own decision rule (bar-extreme
stop) is unchanged and remains closed, NOT SUPPORTED, exactly as reported; this is a genuinely new hypothesis
under RESEARCH_RULES.md 0.19 (a different stop design is a new variant, not a free reinterpretation), pre-registered
and tested on its own frozen terms, following the same precedent already established and disclosed for
WWW→XXX.

**Named loser (0.6)**: unchanged from HHHH — participants unaware that an unusually large single trade
(top 1% of the RTH size distribution) just executed, on the other side of the informed flow it represents.

## 2. Data and construction, fixed in advance

**Signal, direction, entry, exit, split: byte-identical to Hypothesis HHHH's own already-frozen specification**
— dominant-instrument trade tape, top-1%-of-dev-block RTH trade-size threshold (frozen from dev-block-only
data), continuation direction via the already-verified side mapping, entry at the next 1-minute bar's open,
10-minute hold, dev=2020 full-year MBO, validation=2026 Jan-May MBO.

**The one change (the stop)**:
- **Volatility scale**: causal 20-period (20-minute) ATR (`high-low` range, rolling mean) on the 1-minute
  OHLCV bars — the same ATR construction already established and reused across XXX/AAAA/EEEE.
- **Stop distance**: **1.5× ATR(20)**, placed below entry (long) or above entry (short) — the same multiplier
  already used, and not re-tuned, for Hypothesis XXX's own analogous WWW follow-up, chosen here for direct
  consistency and comparability rather than picked fresh for this trial.
- **Gap guard (reused verbatim from this family's own already-fixed construction)**: skip any signal where the
  entry price is already past the nominal stop level at entry time.

## 3. Decision rule

Binary signal (qualifies or not), no threshold to freeze beyond the two already-established, non-tuned values
(the dev-block-frozen trade-size percentile from HHHH; the 1.5× ATR multiplier from XXX).

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear this family's own **0.5-point**
materiality floor.

**Gate 3 (validation block, 2026 Jan-May MBO, same frozen thresholds)**: same construction, tested fresh —
mean must be POSITIVE and p<0.05.

SUPPORTED only if all three gates pass. **This is explicitly not expected to trivially pass merely because it
was motivated by HHHH's own near-miss** — the wider stop lowers the stop-hit rate but also means every
stop-out trade loses more, so Gate 2's outcome (as with XXX's own analogous test) is a genuine, undetermined
empirical question, not a foregone conclusion.

## 4. Variant budget

MNQ trial, spending 1 of 4 remaining. MNQ track: 111/115 before this trial, 112/115 after.
