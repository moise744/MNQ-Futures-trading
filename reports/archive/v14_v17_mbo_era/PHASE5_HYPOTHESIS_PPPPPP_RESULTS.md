# Phase 5 Results — Hypothesis PPPPPP (overnight volume predicts same-day RTH range)

**Disposition: ★ SUPPORTED ★ — both gates pass decisively, with the point estimate nearly IDENTICAL
between development and validation blocks, the most stable dev/validation pair this entire project has
produced for any construction on either track.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev 2020-2023) | r, p, n | +0.5575, p=0.000000, n=1,031 | r>0 AND p<0.05 | **PASS** |
| 2 (validation 2024, genuinely blind) | r, p, n | +0.5498, p=0.000000, n=258 | r>0 AND p<0.05 | **PASS** |

**Overall: SUPPORTED.**

## Interpretation

MNQ's own overnight (Globex, non-RTH) session traded volume is a strong, decisively significant predictor
of that same day's own forward RTH range — and, notably, **the correlation strength barely moves between
blocks** (r=+0.5575 dev vs. r=+0.5498 validation, a difference of just 0.0077) — a materially more stable
result than either of this session's two other volatility-forecasting successes this round (H_NNNNNN:
+0.5687→+0.4815; the joint model H_OOOOOO's own individual predictor coefficients also moved more between
years than this). This is the specific "stable, not collapsing" signature this project has repeatedly
identified as most consistent with a genuine, regime-general relationship, here shown in its cleanest form
yet.

**Confirmed genuinely incremental over H_NNNNNN before pre-registration** — a joint OLS regression (in the
pre-registration's own Discovery-phase check) found both overnight range and overnight volume remain
independently significant net of each other (joint R²=0.380, exceeding either individual predictor's own
R²: range alone 0.323, volume alone 0.311), despite the two being meaningfully correlated (r=+0.6707,
reflecting the intuitive fact that more trading activity often accompanies more price movement) — this is
new, real information, not a restatement of H_NNNNNN's own finding.

**Disclosed year-by-year context (already stated in the pre-registration)**: unlike H_NNNNNN's own
monotonic attenuation (2020's exceptional strength gradually declining through 2023), this predictor shows
no clean decay trend at all — 2020 r=+0.43, 2021 r=+0.58, 2022 r=+0.41, 2023 r=+0.45, all comparable in
magnitude and all independently significant. The validation-block result (r=+0.55) sits squarely within
this already-stable range, not merely "not below it" as was the case for H_NNNNNN.

## Explicitly scoped, per RESEARCH_RULES.md 0.2

**This is a raw EDGE-layer finding, not a trading signal.** It establishes that MNQ's own overnight
trading volume — legitimate, real, consolidated CME exchange data, unlike the restricted FX & XAU/USD
volume fields — carries genuine, validated, incremental forward-volatility information. A natural further
question (not pursued in this same trial, per 0.7/0.20) is whether a 3-way joint model (VIX + overnight
range + overnight volume) adds anything beyond the already-strong 2-way models already tested. Given this
project's own now-repeated finding that translating a strong volatility forecast into a Stage 2
sizing/execution edge has proven difficult across four independent attempts, any future engineering work
with this predictor should be approached with the same realistic expectations already documented for
H_XXXX/H_AAAAA/H_NNNNNN/H_OOOOOO.

## MNQ variant budget

Logged as trial `H_PPPPPP_overnight_volume_predicts_rth_range_mnq` (trial_id 176) in
`reports/variant_budget_log.jsonl`. **MNQ variant budget: 171 of 175 used, 4 remaining.**
