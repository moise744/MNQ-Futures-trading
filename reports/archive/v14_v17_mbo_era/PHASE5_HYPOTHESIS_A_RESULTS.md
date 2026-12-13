# Phase 5 — Hypothesis A Results: Range Expansion vs. Contraction as a Breakout Precondition

**Result: NEGATIVE. Both H_expansion and H_contraction are falsified at this specification.** Executed exactly
as pre-registered in `reports/PHASE5_HYPOTHESIS_A_PREREGISTRATION.md` — no definition, threshold, or decision
rule was changed after seeing output. Full console output and script: `scripts/phase5_hypothesis_a_test.py`.

## 1. What was tested

N=20-trading-day close breakout on MNQ's continuous front-month daily series (roll-adjusted, derived from the
audited 1-minute OHLCV corpus), 2020–2023 development block only, in three arms: unfiltered baseline (352
signals), range-expansion-filtered (187 signals), range-contraction-filtered (165 signals — 187+165=352,
confirming the two filters correctly partition the baseline set with no overlap or gap, a useful internal
consistency check on the signal-construction code). Forward markouts measured at 1/5/10/20-trading-day
horizons, tested via block-bootstrap (block size 10 days, 5000 resamples) against H0: mean markout = 0.

## 2. Results

| Arm | Horizon | n | mean (pts) | 95% CI | p | Significant? |
|---|---|---|---|---|---|---|
| baseline | 1d | 352 | −6.59 | [−21.9, +6.9] | 0.301 | No |
| baseline | 5d | 350 | −6.10 | [−55.0, +35.4] | 0.664 | No |
| baseline | 10d | 348 | +16.51 | [−71.4, +96.3] | 0.741 | No |
| baseline | 20d | 343 | −31.59 | [−168.7, +134.6] | 0.855 | No |
| expansion | 1d | 187 | −12.35 | [−38.1, +12.4] | 0.303 | No |
| expansion | 5d | 186 | −0.61 | [−56.6, +45.5] | 0.904 | No |
| expansion | 10d | 185 | +19.98 | [−61.2, +104.8] | 0.591 | No |
| expansion | 20d | 183 | −14.51 | [−123.1, +151.6] | 0.852 | No |
| contraction | 1d | 165 | −0.06 | [−21.0, +19.0] | 0.963 | No |
| contraction | 5d | 164 | −12.31 | [−68.2, +34.0] | 0.520 | No |
| contraction | 10d | 163 | +12.57 | [−75.1, +115.2] | 0.677 | No |
| contraction | 20d | 160 | −51.11 | [−178.4, +146.8] | 0.869 | No |

**All 12 arm×horizon combinations are non-significant.** The lowest p-value across the entire test is 0.301 —
not a near-miss, a clean null result throughout. Applying the pre-registered decision rule (Section 6 of the
pre-registration): both H_expansion and H_contraction require ≥2 significant, baseline-beating, materially-
sized horizons to be supported. Neither reaches even one.

## 3. Why it failed, and what this does and doesn't mean

**Why**: no evidence that an N=20-day close breakout on MNQ's daily bars carries forward directional
information content over the 2020–2023 period, regardless of whether it's conditioned on the prior two days'
range expanding or contracting. The wide confidence intervals (e.g. ±150 points at the 20-day horizon)
reflect genuinely high dispersion in MNQ's medium-term forward moves over a period spanning the COVID crash,
a strong 2021 uptrend, and the 2022 bear market — real variance, not a broken calculation (the mutually-
exclusive-partition check above and the internally consistent, plausible-magnitude CIs both support the
computation itself being correct).

**Does this invalidate the mechanism?** This falsifies the *specific* operationalization tested — daily
resolution, N=20, close-based breakout, this exact range-comparison filter — on this exact data. It does
**not** prove that no version of "range dynamics condition a breakout's edge" could ever show something on
MNQ under a different specification (different N, different bar frequency, an intraday adaptation, a
volatility-normalized range measure instead of raw high-low). But per the pre-registration's own terms and
this project's explicit prohibition on "searching for profitable results by expanding hypotheses after
observing outcomes," **no such variation is explored here** — any future attempt at a different specification
is a new, independently-motivated, separately pre-registered trial, not a response to this result.

**Staleness gate consideration**: N-day breakout systems are among the most well-known, heavily traded
techniques in retail and CTA trading (Donchian-channel-style systems have been public and traded at scale for
decades). A clean null result here is *consistent with*, not surprising given, the staleness-gate expectation
that such a well-known, generic pattern would already be priced/arbitraged away at the level tested. This
strengthens rather than weakens confidence that the negative result is a genuine finding, not an artifact of
an unlucky specification.

## 4. Disposition: this specification is closed

Per RESEARCH_RULES.md's explicit instruction to not keep failed ideas alive without evidence: **this specific
mechanism (N=20-day daily close breakout, with or without a range-expansion/contraction filter) is closed**,
not queued for parameter refinement. Reasons: (a) the result is a clean, unambiguous null across all 12
tested combinations, not a near-miss inviting a small adjustment; (b) the underlying technique carries
elevated staleness risk that a refinement wouldn't address; (c) RESEARCH_RULES.md's own discipline treats a negative
result as a legitimate, valuable outcome, not a prompt to keep searching.

**What remains open, unaffected by this result**: Candidate B (structural-break "slow regime recognizer,"
`PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §2B) is untouched and is the next candidate. The Tier 2 items
(time-of-day breakout signals, Entry #37's reversed-momentum hint) also remain open, pending their own
mechanism development. The broader question of whether *any* MNQ trading edge exists remains completely
open — one falsified hypothesis, out of ~70 logged candidates, is exactly the expected shape of rigorous
research, not a setback.

## 5. Variant budget

3 trials logged (`reports/variant_budget_log.jsonl`): baseline, expansion, contraction, all under hypothesis
ID `H_A_range_expansion_vs_contraction`, phase 5, fold "2020-2023 development block." **Cumulative count:
3/45.**
