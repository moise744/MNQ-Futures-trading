# Phase 5 — Hypothesis K: Entropy-Conditioned Momentum vs. Mean-Reversion, Corrected

**Status: pre-registration fixed BEFORE any result is computed.** This is a **new, separately pre-registered
trial**, not a rerun of Hypothesis J — J's own result stands exactly as reported (falsified per its decision
rule, methodologically inconclusive) and is not being revisited or superseded. This trial exists because J's
entropy measure was discovered, after running, to be broken by a bin-count/window-size mismatch, not because
J's outcome was disappointing — there was nothing in J's actual result to be disappointed by, since it never
validly tested the underlying hypothesis. The mechanism, legs, comparison arms, and decision-rule structure
are unchanged from J (`PHASE5_HYPOTHESIS_J_PREREGISTRATION.md` §1–3); only the entropy bin count is
redesigned.

## 0. Why simply reapplying Freedman–Diaconis at the correct sample size does not fix the problem

Checked directly before designing this correction: naively reapplying the Freedman–Diaconis formula using
the window's own size (N=20) instead of the full sample (N=1242) yields k≈18.7 — still essentially equal to
the window size, so entropy would still sit at ~4.22 of the ~4.32-bit pigeonhole ceiling (97.7%), barely
different from Hypothesis J's flawed 95.4%. **Freedman–Diaconis is an asymptotic rule built for constructing
a smooth histogram from a reasonably large sample; it is not designed to produce a *reliable, low-bin-count*
discretization for repeatedly histogramming tiny (N=20) samples, and will tend to recommend a bin count that
is a large fraction of N regardless of which N is used.** A genuinely different approach is needed for this
specific use case, not a corrected input to the same formula.

## 1. The corrected entropy measure

**Bin count k=4, chosen directly for reliable small-sample histogram-based entropy estimation** — a common
practitioner guideline for frequency-based entropy/histogram estimates is roughly 5+ observations per bin on
average; with a 20-day window, k=4 gives exactly 5 observations per bin on average, comfortably below the
window size (a 5× margin, unlike J's ~1.08× margin). This is a **directly-reasoned, stated-in-advance
choice**, not derived from an asymptotic formula shown to be unsuited to this sample size, and not tuned by
testing alternative small values of k.

**Quantile breakpoints for k=4 are computed once from the full 2020–2023 return distribution** (identical
methodology to Hypothesis J §0 — fixed breakpoints applied consistently across all rolling windows, avoiding
the separate equal-frequency-within-window degeneracy J's own design already correctly avoided). Rolling
20-day Shannon entropy is computed exactly as in J, just over this coarser, appropriately-scaled
discretization. With k=4, the maximum possible entropy is `log2(4) = 2` bits, comfortably below the 20-draw
pigeonhole ceiling (`log2(20) ≈ 4.32` bits) — this time, the *bin count itself*, not the window size, is the
binding constraint, which is the intended, informative regime for this measure.

## 2. Everything else, unchanged from Hypothesis J

- **Mechanism** (§1 of `PHASE5_HYPOTHESIS_J_PREREGISTRATION.md`): entropy state conditions momentum-vs-
  reversion; named loser = participants applying the mismatched strategy for the prevailing entropy regime.
- **Regime split**: median split of the rolling entropy series (2020–2023 window's own distribution).
- **Momentum leg**: sign of trailing 5-day return. **Mean-reversion leg**: its exact negation.
- **Conditioned strategy**: momentum leg on low-entropy days, reversion leg on high-entropy days.
- **Comparison arms**: always-momentum, always-reversion — the conditioned strategy must beat *both*.
- **Horizons**: 1, 5, 10, 20 trading days.
- **Significance testing**: paired per-day differences (conditioned − always-momentum, conditioned −
  always-reversion), `block_bootstrap_mean` on each difference series, block size = 20 trading days, α=0.05
  — identical design to J §4, which was correctly reasoned and is not implicated in J's flaw.
- **Decision rule**: supported if the conditioned strategy significantly (α=0.05) beats both comparison arms,
  in the positive direction, by ≥2.0 MNQ points, at ≥2 of the 4 horizons — identical to J §5.
- **Data**: 2020–2023 development block only, unchanged.

## 3. Variant budget

1 trial (a genuinely new trial, not a correction folded into J's already-closed record). Logged via
`engine.variant_budget.log_trial`, bringing the cumulative count to 13/45 once run.
