# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis O Results: NFP Release-Day Volatility Impact

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_O_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block wrong-signed and essentially flat, a genuinely different failure shape from the SUPPORTED FOMC meeting-tier hypothesis

## Data-coverage disclosure (RESEARCH_RULES.md 0.18)

The NFP calendar (`scripts/extend_nfp_calendar_2024.py`, extending the already-existing corpus through 2024-12)
found 9 of 12 candidate 2024 months (75%) — three months (2024-01, 2024-03, 2024-08) returned no HTTP 200 hit
under the same archived-PDF-probe method already used successfully for every other year in this corpus. This is
a disclosed, partial gap in the 2022-2024 validation block's own NFP-day coverage (33 of an expected ~36
release dates present), not a fatal blocker — the validation-block sample below reflects this 92%-complete
coverage.

## Gate 1 — Development block (2008-2021)

166 NFP release days, mean |2-day reaction| = 0.006681; 4,194 ordinary days, mean = 0.006955. Difference
(NFP − ordinary) = **−0.000274, p=0.6352** — **wrong-signed** (predicted positive) and essentially flat: NFP
release days do not show a larger 2-day price reaction than an ordinary day in this large, well-powered
development-block sample.

**Gate 1 FAILS**, decisively — not a near-miss.

## Gate 2 — Validation block (2022-2024)

33 NFP release days (92% of expected coverage, per the disclosure above), mean |2-day reaction| = 0.008554; 904
ordinary days, mean = 0.007904. Difference = **+0.000650, p=0.4852** — correctly signed but not significant, a
wide CI reflecting the smaller qualifying sample.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A genuinely different, and more decisive, failure shape than this track's own only SUPPORTED hypothesis
(USD/JPY-I, FOMC meeting-tier volatility impact)**, despite sharing an identical statistical design
(`block_bootstrap_difference` on |2-day price reaction|, magnitude not direction). Hypothesis I found FOMC
SEP-vs-intermeeting meetings clearly and significantly different on a comparable-sized development-block sample
(p=0.0276, n=72). Here, NFP-vs-ordinary shows **no such gap at all** on a much larger sample (n=166 event days,
4,194 ordinary days) — the development-block point estimate is not merely non-significant, it points the wrong
way.

**A plausible, undecided explanation, disclosed rather than chased**: NFP is a single, monthly, narrowly-scoped
labor-market data point, whereas an FOMC SEP meeting bundles a policy decision, a full economic-projection
release, and a live press conference — genuinely more simultaneous information than one NFP print, which may
explain why the "more information content → larger reaction" mechanism holds for the FOMC-tier comparison but
not for an NFP-vs-ordinary-day comparison specifically. It is also possible NFP's own release-day reaction is
simply already well-anticipated/priced via the extensive pre-release "heat map"/leading-indicator process
Kathy Lien's own corpus repeatedly describes (ISM-services-employment as a leading indicator, ADP, jobless
claims, and other already-logged pre-release signals) — if the market already has a strong read on the likely
outcome before the release, the release itself may carry less genuine surprise than a full FOMC SEP cycle.
Neither explanation is tested here (RESEARCH_RULES.md 0.7); a direct NFP-vs-FOMC magnitude comparison (rather than each
compared separately to an ordinary-day baseline) is named as a legitimate, distinct future candidate.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=15`. **USD/JPY variant budget: 15 of 40 used, 25
remaining.**
