# Phase 5 — Hypothesis I Results: Rejection-Tail-Bar Majority Continuation

**Result: NEGATIVE. H_I is falsified as specified.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_I_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_i_test.py`.

## 1. What was tested

399 rejection-tail-majority signals (288 long, 111 short — an asymmetric split reflecting the 2020–2023
window's own bull-tail/bear-tail base rates, 217 vs. 143 respectively, consistent with the period's overall
upward bias) on MNQ's continuous front-month daily series, 2020–2023 development block. Forward markouts at
1/5/10/20-day horizons, tested against an unconditional baseline.

## 2. Results

| Horizon | n | mean (pts) | 95% CI | p | Baseline (pts) | Excess |
|---|---|---|---|---|---|---|
| 1d | 399 | +9.61 | [−7.4, +29.3] | 0.279 | +5.78 | +3.83 |
| 5d | 399 | +36.15 | [−31.4, +97.4] | 0.304 | +29.03 | +7.12 |
| 10d | 397 | +44.78 | [−36.0, +135.1] | 0.246 | +57.30 | −12.52 |
| 20d | 395 | +122.07 | [+0.5, +273.3] | **0.050** | +109.39 | +12.68 |

Only horizon 20d sits at the boundary of significance (p=0.050, CI lower bound +0.45 — just barely excluding
zero). Per the pre-registered decision rule, support requires **2 or more** of the 4 horizons to qualify; at
most one does here, so **H_I is not supported regardless of exactly which side of the 0.05 threshold that
single horizon falls on** — the outcome does not hinge on resolving that boundary case precisely.

## 3. An honest characterization — noisy, not a building trend

The excess-over-baseline pattern across horizons (+3.8, +7.1, −12.5, +12.7) is not monotonic — it dips
negative at 10 days before turning positive again at 20 days. This is not the shape of a genuinely building
or persistent effect; it is more consistent with noise fluctuating around a small, inconsistent baseline
than with a real, strengthening continuation pattern. Combined with only one of four horizons reaching even
a borderline p-value, this result more closely resembles Hypotheses D and F's "underpowered, inconsistent"
character than either a clean null (A, C, E, H) or a clean, wrong-direction signal (B) or a
statistically-real-but-immaterial one (G).

## 4. Does this invalidate the mechanism?

The rejection-tail-majority continuation mechanism is not supported at this specification (N=10 lookback,
count threshold 3, 0.5×range wick definition) on 2020–2023 MNQ daily data. The evidence is weak and
inconsistent rather than a clean contradiction, but per this project's explicit rule against retrying a
specification after seeing a borderline result, no threshold or window adjustment is explored here.

## 5. Disposition: closed

**H_I is closed** at this specification.

## 6. Running tally — nine hypotheses tested, nine falsified

A through I are now all tested and closed. Consistent with the pattern already noted after Hypothesis H: the
established/well-known ideas (A, C, E, H) produced the cleanest nulls; the more distinctive or structurally
unusual ideas (B, D, F, I) have more often produced ambiguous, underpowered, or wrong-direction results
rather than clean confirmation or clean rejection. This remains an open, unresolved observation about this
project's testing methodology (`PHASE5_POWER_ANALYSIS.md`), not evidence for or against any specific
mechanism, and not grounds to loosen any hypothesis's decision rule.

## 7. Variant budget

1 trial logged (`H_I_rejection_tail_majority`, phase 5, "2020-2023 development block"). **Cumulative count:
11/45.**
