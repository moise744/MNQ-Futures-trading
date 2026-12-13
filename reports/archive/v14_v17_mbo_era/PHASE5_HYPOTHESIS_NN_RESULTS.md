# Phase 5 — Hypothesis NN Results: Overnight Gap-Fill Reversion — NOT SUPPORTED

**Result: NOT SUPPORTED.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_NN_PREREGISTRATION.md`. Full console output and script:
`scripts/phase5_hypothesis_nn_gap_fill_reversion.py`.

## 1. What was tested

Every corrected trading day 2020–2023 (1,032 days; 1,030 with a usable non-zero overnight gap and a valid
60-minute-post-open read — effectively the entire development block, no thin-sample problem here unlike several
prior trials this continuation). Aligned return = `-sign(gap) × (price_60m − rth_open)`, i.e. positive means the
overnight gap partially closed within the first 60 minutes of RTH.

## 2. Result

| | n | mean | p | CI |
|---|---|---|---|---|
| Primary (all non-zero gaps) | 1,030 | +2.1976 pt | 0.3812 | [−2.66, +7.07] |
| Secondary: \|gap\|≥10pt subset | 927 | +2.4668 pt | 0.3712 | — |

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** — point estimate clears the 2.0pt materiality
floor, but the result is nowhere near significant (p=0.38, wide confidence interval straddling zero comfortably).
This is a genuinely well-powered null, not an underpowered inconclusive result — n=1,030 is the largest sample of
any trial this continuation, and the CI is wide because dispersion around the point estimate is large, not
because the sample is thin.

## 3. Regime breakdown (descriptive)

All four years show a positive point estimate (range +1.18 to +3.44) but none individually significant — a
consistent directional lean across every regime, never once clearing significance. This directional consistency
without significance is itself informative: it argues against a spurious, regime-concentrated artifact (the
kind 0.7's staleness/threshold-artifact checks look for) and toward a real but small, noise-dominated tendency
that this project's own materiality-floor-and-significance bar correctly does not certify as tradable.

## 4. Interpretation

**Established fact**: the hypothesized overnight-gap-fill mechanism, if it exists in this data at all, is too
small relative to 60-minute post-open noise to be statistically distinguished from chance at this sample size —
despite having over 1,000 independent daily observations, among the best-powered tests run this continuation.
The threshold-artifact check (restricting to |gap|≥10pt) does not change the picture — filtering out small,
noise-dominated gaps neither strengthens nor weakens the result meaningfully (+2.20→+2.47pt, still p≈0.37),
arguing against "the gaps that matter are being diluted by noise gaps" as an explanation for the null.

This is a clean, honest negative result for a well-motivated, classically-cited mechanism (overnight
gap-fill is a textbook idea in equity index futures), consistent with 0.7's staleness gate: a widely-known,
easily-computed pattern like this is exactly the kind of thing that would already be arbitraged away by
faster/better-capitalized participants by the time this project's own retail-scale research could act on it.

## 5. Disposition

**Closed as NOT SUPPORTED (RESEARCH_RULES.md 0.17 Category A).** Not a candidate for further variants absent genuinely
new evidence (0.21) — the well-powered null here is a stronger, more conclusive result than several prior
trials this continuation (KK, LL, DD, II), so there is little reason to suspect an underpowered artifact.

## 6. Variant budget

Trial logged: `hypothesis_id="H_NN_overnight_gap_fill_reversion"`, trial_id 68, phase 5. Genuine MNQ trial count
now **65 of 75, 10 remaining.**
