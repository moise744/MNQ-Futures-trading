# Disclosure: VXN + Opening-Range Joint Model for Rest-of-Day Range — Another Genuine, Promising, Currently-Unconfirmable Discovery Finding

**Not a hypothesis test. Discovery-phase evidence-gathering only (RESEARCH_RULES.md 0.15/0.20). No variant-budget
cost.**

## What happened

Following AAAAAAA's own results doc, which named "a joint model combining VXN with the already-SUPPORTED
Hypothesis SSSSS" as a legitimate future candidate, checked whether VXN (known the prior evening) adds
incremental information to SSSSS's own already-established relationship (the REALIZED opening 30-minute range
predicts the rest of the day's own range). Both the development block AND the validation block were computed
in the same exploratory Python pass — a genuine process lapse, disclosed rather than concealed, and a lesson
for the remainder of this session (see below).

## Result (both blocks, examined together — not sequentially)

| Block | n | opening_range coef | p | VXN coef | p | R² |
|---|---|---|---|---|---|---|
| Dev (2020-2023) | 1,004 | +0.959 | <0.0001 | +4.29 | <0.0001 | 0.385 |
| Validation (2024) | 252 | +0.069 | 0.654 | +19.17 | <0.0001 | 0.275 |

**A genuinely interesting pattern**: in development, both the realized opening range and VXN independently
contribute real information. In validation, the realized opening range's own marginal contribution collapses
to essentially zero and non-significance, while VXN's own contribution not only survives but strengthens
(coefficient roughly 4.5× larger). This mirrors a pattern already found once this session for a different
predictor pair (Hypothesis QQQQQQ's own 3-way joint model, where the overnight-range term similarly lost its
own validation-block significance once VIX and overnight volume were both present) — options-market-implied
predictors (VIX, VXN, GEX) appear to be more validation-stable than realized-activity predictors (opening
range, overnight range) for this class of target, a pattern now observed twice.

## Why this cannot be formally tested as a hypothesis on this data

Identical reasoning to the already-disclosed VXN-vs-full-RTH-range finding
(`VXN_FULLRANGE_DISCOVERY_UNCONFIRMABLE_DISCLOSURE.md`): both blocks were examined together, for the joint
model's own already-fully-specified construction, in a single exploratory pass. A subsequent "formal"
pre-registration of this exact joint model would not have a genuinely blind Gate 3. No untouched MNQ data
exists to test it against instead (the 2025 holdout is permanently spent).

## A standing lesson recorded for the remainder of this session

Two genuinely promising joint-model/cross-predictor ideas this session (VXN-vs-full-range, and now this
SSSSS+VXN joint model) were both compromised the same way: a quick, convenience-driven exploratory script
computed dev and validation together in one pass, out of habit from earlier single-predictor Discovery checks
where this practice is explicitly sanctioned by RESEARCH_RULES.md 0.20 for **Gate 1 only**. **Going forward this
session, any new joint-model or cross-predictor idea will be checked on the DEVELOPMENT BLOCK ONLY first,
with validation computed for the very first time inside the properly pre-registered, formally logged script**
— exactly the discipline already correctly applied to Hypothesis AAAAAAA itself (whose own opening-range
target was checked dev-only before pre-registration, precisely because the full-range peek had already
happened and the lesson was fresh at that point).

## Disposition

Recorded as a genuine, disclosed, but currently-unconfirmable Discovery-phase finding, matching the
established precedent for exactly this situation. Not logged as a trial. **MNQ variant budget unaffected: 182
of 185 used, 3 remaining.**
