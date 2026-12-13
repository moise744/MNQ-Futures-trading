# Phase 5 Results — Hypothesis JJJJJJ (late-session trend confirmation)

**Disposition: NOT SUPPORTED.** Gate 1 passed; Gate 2 was a genuine near-miss on significance despite clearing the materiality floor comfortably; Gate 3 (validation) failed decisively — wrong-signed, not merely weak — directly confirming the risk disclosed in advance in the pre-registration.

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev correlation) | r, p, n | +0.0856, p=0.0068, n=998 | r>0, p<0.05 | **PASS** |
| 2 (dev materiality, top tercile \|morning_move\|) | mean aligned move, p, n | +7.2568pt, p=0.0730, n=333 | ≥2.0pt AND p<0.05 | **FAIL** (clears the point floor comfortably; falls short on significance) |
| 3 (validation 2024, blind) | r, p, n | −0.0610, p=0.3374, n=249 | r>0, p<0.05 | **FAIL** — wrong-signed |

**Overall: NOT SUPPORTED**, per the frozen three-gate rule stated in the pre-registration.

## Interpretation

The pre-registration disclosed, in advance, a real inconsistency across the dev block's own four years: 2020 (r=−0.0105, p=0.8687) and 2021 (r=−0.0313, p=0.6212) showed essentially no relationship, while 2022 (r=+0.1883, p=0.0028) and 2023 (r=+0.1234, p=0.0523) showed a real, strengthening, correctly-signed pattern — the pooled dev correlation (Gate 1) was driven almost entirely by the second half of the window. Gate 3's outcome is the honest resolution of that disclosed risk: 2024 does **not** continue the 2022–2023 pattern — it reverses sign entirely (r=−0.0610), landing closer to 2020–2021's own null/negative-leaning behavior than to the two years that carried the pooled dev result.

This is a materially more informative outcome than a simple "not significant" result would have been: rather than a validation sample that is merely underpowered (a stable point estimate with a wider confidence interval), the correlation's own sign moves the wrong way — consistent with the dev-block strength being a two-year, non-regime-general artifact (plausibly connected to elevated 2022 volatility, a year independently confirmed elsewhere in this project's own history to drive several other unrelated near-misses — e.g. the WWW/XXX Bollinger-touch family and the KKKKK VWAP-extension candidate), rather than a genuine, stable market-on-close-flow effect.

## What this closes and what it does not

This closes the specific claim tested here (a linear, morning-trend-magnitude-agnostic correlation between the morning trend and the last hour's own direction, at this specific 14:00/15:00 checkpoint pair) as NOT SUPPORTED. It does **not** establish that market-on-close/index-rebalancing flow has no effect on MNQ whatsoever — a materially different construction (a different checkpoint pair, a volume- or event-conditioned version, or a magnitude-thresholded entry rather than a linear correlation) would be a genuinely new hypothesis (RESEARCH_RULES.md 0.19), not a re-specification of this one, and is not proposed or tested here.

Per RESEARCH_RULES.md 0.7, no threshold, checkpoint time, or window boundary is adjusted in response to this result. The opening "rug pull" reversal candidate (Discovery-phase only, not escalated to a formal trial this same session, `scripts/opening_rug_pull_reversal_evidence_gathering.py`) showed a similar year-concentration pattern (2020-dominant there, rather than 2022–2023 here) — together these two results reinforce a now-recurring caution for this project: a Discovery-phase pooled dev-block correlation concentrated in roughly half the available years, even when no year is wrong-signed, should be treated with real skepticism before being escalated to a formal trial, since it has now failed to replicate out-of-sample twice in immediate succession under materially different constructions.

## MNQ variant budget

Logged as trial `H_JJJJJJ_late_session_trend_confirmation_mnq` in `reports/variant_budget_log.jsonl`. **MNQ variant budget: 165 of 175 used, 10 remaining.**
