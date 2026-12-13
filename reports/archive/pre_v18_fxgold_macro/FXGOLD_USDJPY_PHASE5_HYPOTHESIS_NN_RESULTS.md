# FX & XAU/USD Track — Cross-Pair Phase 5 — Hypothesis NN Results: CFNAI Composite Activity, Pooled 3-Pair Stouffer Meta-Analysis

**Pre-registered as:** `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_NN_PREREGISTRATION.md`. **Disposition: NOT
SUPPORTED** per the frozen two-gate rule — but Gate 2 passes at **p=0.0003**, the second-strongest single-gate
pooled result this track has produced (behind only Hypothesis LL's p=0.0000, ahead of Hypothesis JJ's
p=0.0004), with the most evenly-balanced individual pair contributions of any pooled test in this track.

## Result

| Gate | GBPUSD-JJ z | EURUSD-KK z | USDJPY-MM z | Combined Z | Combined p | Pass? |
|---|---|---|---|---|---|---|
| 1 (dev, signed one-tailed) | −1.8446 | −0.6941 | −0.0965 | −1.5215 | 0.9359 | **FAIL** |
| 2 (validation) | +1.9791 | +2.0913 | +1.9440 | **+3.4724** | **0.0003** | **PASS** |

Gate 1 fails decisively — all three pairs' own development-block results are wrong-signed, and the pooled
evidence points the opposite direction from what the mechanism predicted. Gate 2 passes strongly, and
**notably, each pair's own individual validation-block z-score falls in an unusually tight range (1.94 to
2.09)** — a materially more balanced contribution across pairs than several of this track's other pooled
results (where one or two pairs often dominated the combined statistic). Per the frozen two-gate rule, Gate
2's own strength does not rescue Gate 1's decisive failure — overall **NOT SUPPORTED**.

## Interpretation

**This is now the third time this track has found a mechanism showing essentially no development-block
relationship (2008-2021) alongside a strong, tightly cross-pair-consistent validation-block effect
(2022-2024)** — after RSAFS/Hypothesis JJ and the CPI-magnitude family/Hypothesis LL. Unlike those two prior
families, this one's dev-block failure is **uniformly wrong-signed across all three pairs**, not merely weak
or mixed — a cleaner, more decisive rejection of the mechanism as a stable, regime-general relationship over
the longer history, and a cleaner demonstration that whatever is driving the validation-block effect is
specific to 2022-2024 rather than a a diluted-by-noise version of an always-present relationship.

**Combined with this track's own already-confirmed finding that 2022-2024 is a genuine statistical outlier
window for USD/JPY specifically** (93rd-percentile trend magnitude, 88th-percentile volatility,
`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`), and this session's own repeated observation that
several genuinely unrelated predictors (yields, oil, RSAFS, CPI magnitude, and now CFNAI) all show a
comparable dev-fail/validation-pass shape, the most parsimonious reading — offered as an interpretation, not
established with certainty — is that 2022-2024's own unusually eventful, closely-watched macro environment
(historic Fed/ECB/BoE tightening, a BoJ policy-divergence/yen-carry episode, and — specific to CFNAI — a period
of well above-trend post-pandemic recovery growth followed by a sharp cooling) made broad economic-activity
signals unusually salient for FX markets across all three major USD pairs simultaneously, in a way the
2008-2021 baseline period (which spans the 2008 financial crisis, a long near-zero-rate stretch, and mixed
growth regimes) does not replicate.

## USD/JPY variant budget — fully exhausted

`FXGOLD_CROSSPAIR_NN_cfnai_pooled_stouffer`, trial_id 40, phase 5, logged to USD/JPY's own ledger per this
track's established convention. **USD/JPY variant budget: 40 of 40 used, 0 remaining — fully exhausted.** Any
further USD/JPY-specific hypothesis now requires the owner's own explicit authorization to raise the declared
budget, matching this project's own standing precedent for handling an exhausted variant-budget ceiling (the
MNQ track's own repeated, explicitly-authorized budget raises). Does not reopen or change GBPUSD-JJ's,
EURUSD-KK's, or USDJPY-MM's own individually frozen dispositions (RESEARCH_RULES.md 0.7/0.20) — new, additional
cross-pair evidence, distinct from the individual claims.
