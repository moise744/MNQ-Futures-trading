# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis HH Results: CPI Release-Day Volatility Impact

**Pre-registered as:** `reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_HH_PREREGISTRATION.md`. **Disposition: NOT
SUPPORTED** per the frozen two-gate rule — but this completes a genuinely striking, cross-pair-convergent
picture with EUR/USD Hypothesis II.

## Result

| Gate | Block | CPI days (n, mean|2d|) | Ordinary days (n, mean|2d|) | Difference | p | Significant? | Correctly signed? |
|---|---|---|---|---|---|---|---|
| 1 | Dev 2008-2021 | 147, 0.007766 | 4,202, 0.007109 | +0.000657 | 0.3756 | No | Yes |
| 2 | Validation 2022-2024 | 36, 0.009509 | 893, 0.006344 | **+0.003165** | **0.0008** | **Yes** | **Yes** |

Gate 1 is correctly signed but not close to significance (p=0.3756) — a genuine near-miss, weaker than a
decisive result but not wrong-signed the way EUR/USD-II's own Gate 1 was. Gate 2 passes decisively — a
strongly significant, correctly signed validation-block effect, closely matching EUR/USD-II's own comparable
result in both magnitude (+0.003165 vs. +0.003055) and significance (p=0.0008 vs. p=0.0004).

## Interpretation — completing a genuinely striking cross-pair convergence

**GBP/USD's own result closely matches EUR/USD-II's own shape, not USD/JPY-GG's own decisive null.** A
completed three-pair table for this specific CPI-magnitude family:

| Pair | Gate 1 (dev) | Gate 2 (validation) |
|---|---|---|
| USD/JPY (GG) | diff=+0.000119, p=0.9500 — essentially exact zero | diff=+0.001294, p=0.3652 — correctly signed, not significant |
| EUR/USD (II) | diff=−0.000292, p=0.5872 — wrong-signed, weak | diff=+0.003055, **p=0.0004** — significant |
| GBP/USD (HH) | diff=+0.000657, p=0.3756 — correctly signed, near-miss | diff=+0.003165, **p=0.0008** — significant |

**EUR/USD and GBP/USD both show a strong, nearly-identical validation-block CPI-magnitude effect (point
estimates within 4% of each other, both p<0.001) while USD/JPY shows essentially nothing in either block.**
This is a materially different, and more coherent, pattern than any single pair's own result would suggest —
neither a uniform null across the family (ruled out by EUR/USD's and GBP/USD's own strong validation passes)
nor a uniform effect (ruled out by USD/JPY's own genuine null). A plausible, undecided explanation: 2022-2024
was a period of historic ECB and BoE tightening (the ECB's own first-ever 75bp hike, the BoE's own most
aggressive tightening cycle since inflation targeting began) that may have made CPI's own discount-rate-channel
implications unusually salient for EUR- and GBP-denominated pairs specifically, in a way that did not apply
comparably to USD/JPY (whose own dominant 2022-2024 driver, per this track's own already-confirmed regime-
characterization work, was the BoJ's own divergence and yen-carry-trade dynamics, a genuinely different macro
story). Not tested here (RESEARCH_RULES.md 0.7) — offered as a hypothesis-generating observation only.

## A well-motivated next step: pooled cross-pair meta-analysis

Given the genuine cross-pair convergence in Gate 2 specifically, and following this track's own established
precedent (Hypotheses T, DD, JJ — pooled Stouffer meta-analyses of already-closed per-pair results), a pooled
test of this family's own three Gate-2 (and, separately, Gate-1) results is a legitimate, well-motivated next
step — **not performed in this same trial**, deferred to its own separately-logged hypothesis per this track's
own convention (0.19), since a pooled meta-analysis is a genuinely distinct statistical design, not a re-run of
any individual pair's own already-closed result.

## Variant budget

`FXGOLD_GBPUSD_HH_cpi_volatility_impact`, trial_id 34, phase 5. GBP/USD variant budget: **34 of 40 used, 6
remaining.**
