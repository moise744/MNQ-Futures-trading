# XAU/USD Phase 5 — Hypothesis H46 Results: Breakeven-Inflation Effect REPLICATES Out-of-Sample and Clears Cost — But DSR Still Fails, and Here's Why That's Not a Contradiction

**Headline result: this is the strongest, most rigorously-tested finding on the entire XAU/USD track.** Tested
fresh on the untouched 2019–2022 validation block, using the dev block's own fixed threshold (not re-derived —
no data-snooping in the threshold choice). Executed exactly as pre-registered in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H46_PREREGISTRATION.md`. Script: `scripts/xauusd_phase5_h46_breakeven_validation.py`.

## 1. Result

| | n | r | p | Implied edge | vs. cost (1.5855) |
|---|---|---|---|---|---|
| Dev block, median split (H44) | 1,427 | +0.0847 | 0.0020 | 1.2842 | 1.23× short |
| **Validation block, fixed threshold (H46)** | 598 | **+0.1713** | **0.0000** | **1.6294** | **Clears (1.03×)** |

**This genuinely replicates out-of-sample, with a *larger* effect, not a smaller one** — the correlation nearly
doubles (r=0.085 → 0.171) and the p-value strengthens from 0.002 to effectively 0.0000, on a sample the dev-block
work never touched, using a threshold fixed in advance rather than re-derived. This is categorically different
from H45's own adaptively-selected quartile result: H46 is a single, pre-specified, honest train/test split —
exactly the methodology RESEARCH_RULES.md 0.5/0.8 asks for, not a threshold search.

## 2. And yet — the mandatory DSR check still fails

Sharpe = +0.0897, **DSR = 0.0000**. This deserves a careful, honest explanation, not a shrug in either direction.

**Why a genuinely out-of-sample, cost-clearing, p≈0.0000 result can still fail DSR**: DSR corrects a trial's own
**Sharpe ratio** (mean return ÷ return volatility) against the expected maximum Sharpe achievable by chance
across this track's own 46 logged trials. It is not, in itself, a test of whether a correlation is real — it is
a test of whether the **realized risk-adjusted return magnitude** is large enough to stand out from what the
*best* of 46 random trials would be expected to produce. Gold's own return volatility on the ~598 large-
breakeven-move days in this sample (spanning 2019–2022, including the 2020 COVID shock and the 2022 rate-hiking
regime) is large enough that even a real, correctly-signed, statistically decisive correlation translates into a
comparatively modest Sharpe ratio — modest enough that, against a 46-trial multiple-testing benchmark, it does
not clear the bar DSR sets. **This is a real tension in applying a Sharpe-based multiple-testing correction to
what is fundamentally a correlation/cost-comparison finding, not a flaw in either tool** — the correlation test
answers "is this relationship real," the cost check answers "is it big enough to trade," and DSR answers "is the
resulting risk-adjusted return large enough to rule out this being the best of many noisy trials" — three
different, genuinely complementary questions, and this result answers the first two convincingly while falling
short on the third.

## 3. Honest disposition — not unilaterally declared Category C, but the track's clear priority finding

**RESEARCH_RULES.md 0.5 requires the full anti-overfitting toolkit (PSR-before-DSR, PBO, CPCV) before a result is
trusted as validated — DSR failing means this has not cleared that full bar, and this document does not declare
Category C.** But this is stated alongside, not instead of, the genuine strength of what H43→H44→H46 (excluding
the DSR-failed H45 adaptive-threshold detour) actually shows: a real, mechanism-grounded, correctly-signed,
cost-clearing relationship that **replicated on genuinely fresh data using a non-adaptive, pre-specified
threshold** — a materially stronger evidentiary position than every other Category B finding on this track,
none of which have been out-of-sample tested at all.

**Recommended next steps, in priority order, if this track's remaining budget is spent on this candidate**:
1. **PBO and/or CPCV** — neither has been applied to this specific candidate; either could clarify whether the
   DSR tension reflects genuine overfitting risk or a mismatch between Sharpe-based correction and this
   candidate's own return distribution.
2. **No further threshold search** — H45's own lesson stands; the fixed 0.0200 threshold, carried forward
   honestly, is the right construction to keep testing, not a moving target.
3. If a future full re-validation (PBO/CPCV) also passes, this would be this track's first legitimate Category C
   candidate — stated as a possibility, not a claim, and explicitly not decided by this document alone.

## 4. Variant budget

Trial logged: `hypothesis_id="XAU_H46_breakeven_magnitude_validation"`, phase 5. XAU/USD trial count now **46 of
50, 4 remaining.**

## 5. CORRECTION (added same session, after further DSR investigation)

The DSR figure above (0.0000) used a **biased benchmark** — 3 unrelated trials (H12/H30/H36) logged a
volatility-difference metric, not a trading return series, inflating the expected-max-Sharpe-under-null
benchmark from a corrected 0.154 to a biased 0.760. **Corrected DSR for H46: 0.0602** — still short of even a
loose 0.5 bar, so §2/§3's overall conclusion (real tension, not Category C) stands, but the magnitude of the
shortfall is much smaller than originally reported. This same recomputation strengthened H47 (its own
fixed-threshold successor) far more decisively — see
`reports/XAUUSD_VARIANT_BUDGET_DSR_BENCHMARK_CORRECTION.md` for full detail and every affected trial.
