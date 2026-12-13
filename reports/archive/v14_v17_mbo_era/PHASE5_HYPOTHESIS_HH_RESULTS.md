# Phase 5 — Hypothesis HH Results: Mega-Cap Earnings-Reaction Continuation, Extended — FALSIFIED, DISCONFIRMS GG

**Result: NOT SUPPORTED — and, more importantly, the extension dissolves GG's own promising near-miss rather
than confirming it.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_HH_PREREGISTRATION.md`
— the 5-constituent list (AAPL, MSFT, GOOGL, AMZN, META) was frozen before any of the three new companies'
data was fetched or examined. Full console output and script:
`scripts/phase5_hypothesis_hh_megacap_earnings_extended.py`.

## 1. What was tested

80 raw earnings events (16 each × 5 constituents, all confirmed AMC), reduced to 23 non-overlapping events
after the pre-registered minimum-gap filter — a much higher drop rate than GG's own (57 of 80 dropped here vs.
11 of 32 in GG), since five companies reporting in the same few weeks each quarter creates far more window
overlap than two did. Company composition of the surviving sample: MSFT 9, GOOGL 7, AAPL 3, AMZN 2, META 2 —
still uneven, now dominated by MSFT and GOOGL together rather than MSFT alone.

## 2. Result — direct comparison to GG

| | n | mean (pts) | p |
|---|---|---|---|
| **GG (AAPL/MSFT only)** | 21 | **+166.36** | **0.0752** |
| **HH (5 constituents)** | 23 | **−5.53** | **0.9412** |

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.9412 ≥ 0.05). Not merely non-significant —
essentially flat, with the point estimate itself flipping sign to a small, immaterial negative value.

## 3. Interpretation — an honest, not-softened read

**Established fact**: extending GG's constituent list from 2 to 3 additional mega-caps did not confirm or
strengthen the near-miss — it eliminated it entirely. This is the single most informative result of this
whole continuation, precisely because it is a genuine out-of-sample-style check on an already-observed
promising result, and it comes back negative.

**The most likely honest explanation**: GG's own +166pt/p=0.075 result was disproportionately driven by MSFT
(14 of GG's 21 events), and by extension, likely reflects MSFT-specific noise in this particular 4-year window
rather than a genuine, generalizable "dominant-constituent-earnings-reaction predicts index continuation"
mechanism. Once GOOGL, AMZN, and META are added — genuinely large NDX-100 weights in their own right, with no
principled reason their earnings reactions should behave differently from AAPL/MSFT's if the underlying PEAD-
at-the-index-level mechanism were real — the pooled effect vanishes. This is exactly the pattern a spurious,
sample-specific result produces under a genuine robustness check, and exactly what a real, generalizable effect
should **not** do.

**What this does not mean**: it does not prove no single-constituent-to-index effect could ever exist for any
company under any construction — but it does mean this project should **not** carry GG's own near-miss forward
as "promising, pending more data" without this important correction. GG's own results document is being updated
to point here.

## 4. Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** Per RESEARCH_RULES.md 0.13 ("truth always takes priority over
existing assumptions, including this framework's own"), GG's prior "flagged prominently as the strongest
near-miss... a legitimate candidate for follow-up" framing is **retracted** by this result, not left standing
alongside it — see the cross-reference added to `PHASE5_HYPOTHESIS_GG_RESULTS.md`. This mechanism family
(mega-cap-earnings-reaction-predicts-index-continuation) should not be pursued further via yet more constituent
additions absent a materially different, independently-justified angle (RESEARCH_RULES.md 0.21).

## 5. Variant budget

Trial logged: `hypothesis_id="H_HH_megacap_earnings_index_continuation_extended"`, trial_id 62, phase 5.
Genuine MNQ trial count now **59 of 75, 16 remaining.**
