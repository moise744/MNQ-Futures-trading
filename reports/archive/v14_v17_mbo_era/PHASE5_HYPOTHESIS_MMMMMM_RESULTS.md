# Phase 5 Results — Hypothesis MMMMMM (inside-day breakout continuation)

**Disposition: NOT SUPPORTED — the project's own standard block-bootstrap significance tool shows this
near-miss is not robust to autocorrelation adjustment, a materially more decisive rejection than the naive
t-test used during Discovery suggested.**

## Result table

| Gate | Metric | Value | Threshold | Outcome |
|---|---|---|---|---|
| 1 (dev 2020-2023) | mean aligned move, CI, p, n | +29.8302pt, CI=[-9.99,+61.70], p=0.1150, n=81 | ≥2.0pt AND p<0.05 | **FAIL** |
| 2 (validation 2024) | — | not examined | — | Gate 1 failed first, per frozen rule |

**Overall: NOT SUPPORTED.**

## What changed between the Discovery-phase check and the formal test

The Discovery-phase evidence-gathering script (`scripts/inside_day_breakout_direction_evidence_gathering.py`)
used a naive one-sample t-test, which assumes independent observations, and found a genuine near-miss
(p=0.0783). The formal test above uses this project's own standard `block_bootstrap_mean` tool
(`engine/features/significance.py`, block_size=5, the project's established convention for a modest,
sequentially-derived event sample) — this correctly accounts for the possibility that consecutive
qualifying inside-day events are not fully independent of one another (e.g., they can cluster during
genuinely low-volatility stretches of the market), which widens the confidence interval and raises the
effective p-value to 0.1150. **This is exactly why this project's own standing convention requires the
bootstrap tool for every formal Gate, not a naive t-test** — the naive test would have overstated how
confident this result actually is.

## Interpretation

Despite a large point estimate (+29.83pt, comfortably above the 2.0pt materiality floor) and a favorable
66.7% win rate, the underlying sample (n=81 across 4 years) is simply too thin, and plausibly too clustered
in time, to support a confident claim once the bootstrap's own more conservative accounting for
autocorrelation is applied. The year-by-year picture disclosed in the pre-registration (2020/2021 strongly
positive and individually significant on a naive test, 2023 weak, 2022 wrong-signed) is consistent with this
— a genuinely rare, discrete event (an "inside day," ~20/year) does not currently provide enough independent
observations to clear this project's own significance bar with proper uncertainty accounting.

Per RESEARCH_RULES.md 0.7, no threshold, tie-break rule, or window is adjusted in response to this result — 2024 was
never examined (Gate 1 failed first, per the frozen rule) and remains genuinely untouched by this specific
hypothesis, available for a future, differently-constructed re-test if a fresh angle emerges. Not chased
further this round.

## What this closes

Resolves a genuinely new, Kathy-Lien-corpus-inspired-but-independently-specified candidate (seed #262) —
NOT SUPPORTED, distinct in both outcome and mechanism from H_AAAAA (range-magnitude persistence, ★ SUPPORTED
★) and the already-closed 1-minute inside-bar-breakout candidate (clean null). Neither of those two prior
findings is affected.

## MNQ variant budget

Logged as trial `H_MMMMMM_inside_day_breakout_continuation_mnq` in `reports/variant_budget_log.jsonl`.
**MNQ variant budget: 168 of 175 used, 7 remaining.**
