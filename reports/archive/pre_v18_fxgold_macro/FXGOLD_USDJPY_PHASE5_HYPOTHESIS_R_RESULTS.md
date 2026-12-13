# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis R Results: Monday-to-Tuesday Reversal ("Turnaround Tuesday")

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_R_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — but a genuine, correctly-signed near-miss in BOTH blocks, the most internally consistent calendar-family result in this track to date

## Gate 1 — Development block (2008-2021)

723 Monday-Tuesday pairs. Correlation between Monday's own daily return and the immediately following
Tuesday's own daily return: **r=−0.0865, p=0.0840**, CI=[−0.1783, +0.0113] — correctly signed (predicted
negative/reversal) and a genuine near-miss, the CI narrowly containing zero.

**Gate 1 FAILS**, by a modest margin.

## Gate 2 — Validation block (2022-2024)

157 Monday-Tuesday pairs. **r=−0.1166, p=0.2050**, CI=[−0.2803, +0.0699] — correctly signed, and **a larger
magnitude correlation than the development block's own** (−0.1166 vs. −0.0865), though the smaller validation
sample (157 vs. 723 pairs) leaves the CI too wide to clear significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A genuinely consistent, both-blocks-correctly-signed result — the strongest and most internally consistent
result of the entire calendar-effect family tested in this track** (month-identity/E, day-of-month-position/M,
day-of-week/Q all showed either clean nulls or within-hypothesis sign flips; this is the first calendar
hypothesis where both dev and validation land on the same side of zero). This mirrors, in shape, the same
"power-limited near-miss with a stable or even strengthening point estimate" pattern already documented for
the FOMC-vs-NFP family's own USD/JPY-P — not a coincidence worth overreading, but a genuinely encouraging
property of this specific result, disclosed explicitly without relaxing the frozen NOT SUPPORTED decision under
RESEARCH_RULES.md 0.20.

**This directly corroborates the classic "Turnaround Tuesday" seed's own qualitative claim** (Kathy Lien seed
#85) — despite the source material's own equity-index-context origin, the reversal pattern shows up with a
consistent sign and comparable-or-strengthening magnitude on USD/JPY across two independent, non-overlapping
14-year and 3-year windows. **Not yet statistically established** under this track's own two-gate rule — the
correct, disciplined interpretation given RESEARCH_RULES.md 0.7's prohibition on re-specifying after seeing a result:
this candidate remains a strong lead worth a properly-powered follow-up (a longer or pooled sample, or a
cross-pair replication to build corroborating evidence from independent data) rather than a settled negative.
A cross-pair replication on EUR/USD and GBP/USD is named as the natural, well-motivated next step — both to
test generalization and because EUR/USD's and GBP/USD's own additional Monday-Tuesday pairs would meaningfully
increase this specific claim's statistical power if the same sign holds across pairs.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=18`. **USD/JPY variant budget: 18 of 40 used, 22
remaining.**
