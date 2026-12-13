# Phase 5 Results — Hypothesis NNNNNN (overnight range predicts same-day RTH range)

**Disposition: ★ SUPPORTED ★ — both gates pass decisively, a genuinely strong, incremental
volatility-forecasting finding, and the strongest raw dev-block correlation this session's own extended
mechanism hunt has produced for any construction, formal or Discovery-only.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev 2020-2023) | r, p, n | +0.5687, p=0.000000, n=1,031 | r>0 AND p<0.05 | **PASS** |
| 2 (validation 2024, genuinely blind) | r, p, n | +0.4815, p=0.000000, n=258 | r>0 AND p<0.05 | **PASS** |

**Overall: SUPPORTED.**

## Interpretation

MNQ's own overnight (Globex, non-RTH) session realized range is a strong, decisively significant, and —
critically — genuinely **incremental** predictor of that same day's own forward RTH range, beyond what
this project's own already-SUPPORTED H_AAAAA finding (the prior day's own RTH range) already captures.
The pre-registration's own Discovery-phase joint-regression check (both predictors together) found each
remains independently significant net of the other, with the joint model's own R² (0.381) exceeding
either predictor's individual R² (overnight alone 0.323, prior-RTH-range alone 0.239) — this is not a
restatement of an already-known relationship, it is additional, real information.

**The validation-block result is genuinely reassuring, not merely a pass**: the point estimate (r=+0.4815)
sits close to the dev-block figure (r=+0.5687), the same "stable, not collapsing" signature this project
has repeatedly identified as most consistent with a real, regime-general relationship (matching, for
example, H_XXXX's own VIX-level finding) — a materially better outcome than several of this session's
other volatility-forecasting hypotheses, whose own validation-block results attenuated more sharply
relative to dev (e.g., H_AAAAA's own R² fell from 0.238 dev to 0.054 validation).

**Disclosed year-by-year context, stated in advance in the pre-registration**: the dev-block correlation
strength does monotonically attenuate across 2020 (r=+0.65) through 2023 (r=+0.35) — every year remains
independently, strongly significant (p=0.0000 in all four), but 2020's own exceptional COVID-era
volatility clearly contributes disproportionate strength to the pooled figure, a pattern this project has
documented repeatedly for other constructions. The validation-block result (r=+0.48 on 2024 alone) sits
comfortably within, not below, the range already observed in the individual dev years — directly
consistent with, not undermined by, the disclosed attenuation trend.

## Explicitly scoped, per RESEARCH_RULES.md 0.2

**This is a raw EDGE-layer finding, not a trading signal.** It establishes that MNQ's own overnight range
carries genuine, validated, incremental forward-volatility information — it implies no direction, entry
rule, or execution design on its own. Licenses further signal/entry and execution-layer research (e.g., a
joint overnight-range+VIX model, matching the already-established BBBBB/DDDDD methodology; or converting
this into a volatility-conditioned position-sizing/stop-width overlay for an existing directional
strategy) — not pursued in this same trial, per 0.7/0.20's Discovery/Validation separation. Given this
project's own already-disclosed experience that three separate VIX-based sizing/stop-width engineering
attempts on Monday-RTH and H_S all found no significant benefit despite a validated underlying volatility
forecast, any future engineering attempt using this new predictor should be approached with realistic
expectations about the difficulty of that specific translation step, not assumed to succeed merely
because the underlying forecast is strong.

## A minor engineering note, disclosed for completeness

The formal test script's first run crashed on trial logging (`TypeError: Object of type bool_ is not JSON
serializable` — a numpy boolean from a Pearson-correlation comparison passed directly into
`json.dumps`). Verified before re-running that nothing was written to `variant_budget_log.jsonl` on the
failed attempt (`_next_trial_id()` only reads the file's own current length, no persistent counter side
effect) — fixed by casting gate results to native Python `bool`/`float` before logging, then re-ran
cleanly. No result was affected; this is a pure serialization fix, not a construction change (RESEARCH_RULES.md
0.7 — the fix occurred entirely before any trusted result was produced or logged).

## MNQ variant budget

Logged as trial `H_NNNNNN_overnight_range_predicts_rth_range_mnq` (trial_id 174) in
`reports/variant_budget_log.jsonl`. **MNQ variant budget: 169 of 175 used, 6 remaining.**
