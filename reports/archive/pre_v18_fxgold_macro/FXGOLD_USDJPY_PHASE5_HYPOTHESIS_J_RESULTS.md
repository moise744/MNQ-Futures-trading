# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis J Results: FOMC Meeting-Tier Volatility Impact, Confirmation on the Track's Own Standard 2022-2024 Validation Window

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_J_PREREGISTRATION.md`.

## Result: **NOT CONFIRMED** — wrong-signed on this specific window, not significant

12 SEP meetings, mean |2-day reaction| = 0.00987 (≈0.99%). 12 intermeeting decisions, mean |reaction| = 0.01279
(≈1.28%). Difference = **−0.00291** (SEP meetings actually showed a *smaller* average reaction than
intermeeting decisions on this window) — wrong-signed relative to Hypothesis I's own predicted direction,
p=0.4052, CI=[−0.00956, +0.00380], comfortably containing zero.

**Gate FAILS.** Hypothesis J is NOT CONFIRMED on this specific out-of-sample window.

## Interpretation — a genuinely informative negative result, plausibly explained by 2022-2024's own already-established anomalous character

**This does not retroactively change Hypothesis I's own frozen SUPPORTED disposition** (RESEARCH_RULES.md 0.7 — this
is a separate, freshly pre-registered confirmation attempt on genuinely new data, not a re-examination of
Hypothesis I's own already-closed 2008-2020 result). It does, however, temper the earlier optimistic reading
from the three-pair development-block replication (`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_E_RESULTS.md`'s
own "most parsimonious reading: a real, generalizable effect, underpowered validation samples" interpretation)
— this specific, previously-inaccessible window shows no trace of the effect at all, in the wrong direction.

**A plausible, disclosed explanation, not established with certainty**: this track's own already-completed
Phase 10 diagnostic (`reports/FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`) independently
confirmed 2022-2024 is a genuine statistical outlier in USD/JPY's own history — an unusually strong, sustained
trend with elevated volatility throughout, driven by an aggressive Fed hiking cycle where *intermeeting*
decisions themselves frequently carried unusually large, market-moving surprises (75-basis-point hikes,
hawkish repricing at "ordinary" meetings). **If ordinary intermeeting decisions became unusually consequential
during this specific period, the SEP-vs-intermeeting information-content gap the original mechanism relies on
would be expected to narrow or even reverse** — not because the underlying mechanism is false in general, but
because 2022-2024's own unusual monetary-policy regime plausibly equalized the two meeting tiers' own relative
importance. This is a coherent, if unproven, story connecting two independently-established findings in this
track (the meeting-tier effect itself, and 2022-2024's own confirmed anomalous character) — offered as a
plausible explanation, not asserted as fact.

**Combined picture across all available windows for USD/JPY specifically**:

| Window | Diff | p | Result |
|---|---|---|---|
| 2008-2016 (Hypothesis I, dev) | +0.43pp | 0.0276 | Significant, correct sign |
| 2017-2020 (Hypothesis I, validation) | +0.26pp | 0.0448 | Significant (fragile), correct sign |
| 2022-2024 (Hypothesis J) | −0.29pp | 0.4052 | Not significant, wrong sign |

Two of three windows show the predicted effect; the third (this one) does not — and the third window is also
the one independently confirmed to be the most macro-anomalous. The 2025-present period remains this track's
own reserved, untouched holdout, not spent by this hypothesis.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=10`. **USD/JPY variant budget: 10 of 40 used,
30 remaining.**
