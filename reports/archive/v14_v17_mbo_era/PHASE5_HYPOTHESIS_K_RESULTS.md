# Phase 5 — Hypothesis K Results: Entropy-Conditioned Momentum vs. Mean-Reversion, Corrected

**Result: NEGATIVE. H_K is falsified as specified — this time via a valid, well-constructed entropy measure,
unlike Hypothesis J.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_K_PREREGISTRATION.md`
— no definition, threshold, or decision rule was changed after seeing output. Full console output and
script: `scripts/phase5_hypothesis_k_test.py`.

## 1. The entropy measure is now valid — checked before trusting the results

Median rolling entropy: 1.871 bits, against a maximum of 2.0 bits (k=4 bins) — **93.6% of the true,
bin-count-imposed ceiling, not an artifact of the 20-day window size** (the 20-draw pigeonhole ceiling here
is 4.32 bits, far above the 2.0-bit bin-count maximum, so the bin count — not the window — is now the
binding constraint, exactly the intended, informative regime). This confirms the correction described in
`PHASE5_HYPOTHESIS_K_PREREGISTRATION.md` §0–1 worked as designed.

## 2. Results

| Horizon | vs. always-momentum: mean diff (pts) / p | vs. always-reversion: mean diff (pts) / p |
|---|---|---|
| **1d** | **−17.37 / 0.004** | **−12.34 / 0.045** |
| 5d | −15.02 / 0.522 | −23.80 / 0.218 |
| 10d | −14.65 / 0.575 | +11.60 / 0.696 |
| 20d | +15.72 / 0.882 | +24.14 / 0.610 |

## 3. A clean, statistically significant result — in the wrong direction

At the 1-day horizon, the conditioned strategy is **significantly worse than both** always-momentum
(p=0.004) and always-reversion (p=0.045) — not merely "no better," but a real, negative effect at
conventional significance. Per the pre-registered decision rule (which requires the conditioned strategy to
significantly *beat* both alternatives, in the positive direction), this does not qualify as support — the
direction is exactly backward from what H_K predicted. The other three horizons show no significant
difference in either direction. **H_K is not supported.**

## 4. Why this might have happened — a hypothesis for future work, not a confirmed mechanism

**Speculation, flagged explicitly as such (RESEARCH_RULES.md §6, category 5)**: a median-split, rolling-entropy
regime classification is likely to reclassify frequently near the boundary (entropy values hovering close
to the median), causing the conditioned strategy to switch between momentum and reversion positions more
often than either pure strategy ever does. Each switch that occurs shortly before a genuine short-term
continuation (rather than exactly at a true regime change) would cost the conditioned strategy relative to
simply staying on one side — plausibly concentrated at the shortest (1-day) horizon, where a recent switch
has had the least time to prove itself right or wrong. This is a plausible explanation, not a tested or
confirmed one, and is not pursued further within this trial.

## 5. Does this invalidate the mechanism?

The specific implication tested — that switching between momentum and mean-reversion based on a median
entropy split improves on either strategy alone — is not supported, and at the 1-day horizon is actively
contradicted. This does not disprove AFML's broader entropy-conditioning idea in every possible form (a
different split rule, a different momentum/reversion leg, a different switching frequency could behave
differently), but the specific, now-validly-tested operationalization here shows no benefit and, at the
shortest horizon, a real cost.

## 6. Disposition: closed

**H_K is closed.** Combined with Hypothesis J (methodologically inconclusive) and this valid, negative
result, AFML's entropy-conditioning hypothesis (#50/#51) has now been given a genuine, fair test — and did
not succeed. Any future revisit (e.g., testing switching-frequency cost explicitly, or a hysteresis-based
regime classification less prone to boundary-flicker) would be a new, independently motivated,
separately pre-registered trial, not a retry of this one.

## 7. Running tally — eleven hypotheses tested (A–K)

Ten cleanly falsified (A, B, C, D, E, F, G, H, I, K), one methodologically inconclusive (J). This is the
first Phase 5 hypothesis to show a **statistically significant result in the wrong direction with real
economic magnitude** (a genuinely different failure mode from B's borderline wrong-direction hint, D's
underpowered near-miss, or G's statistically-significant-but-economically-trivial result) — worth noting as
its own distinct category in this project's growing catalog of honestly-documented failure modes.

## 8. Variant budget

1 trial logged (`H_K_entropy_conditioned_momentum_reversion_corrected`, phase 5, "2020-2023 development
block"). **Cumulative count: 13/45.**
