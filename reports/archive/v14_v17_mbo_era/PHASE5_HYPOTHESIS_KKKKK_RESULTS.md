# Phase 5 — Hypothesis KKKKK Results: VIX-Conditioned VWAP-Extension Reversion (MNQ)

**Result: NOT SUPPORTED — but a genuine near-miss, not a clean null.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_KKKKK_PREREGISTRATION.md`; no definition, threshold, or decision rule was changed
after seeing output. One real bug was found and fixed in the required self-test — before any real-data result
was seen — see §1. Full script: `scripts/phase5_hypothesis_kkkkk_vix_vwap_reversion.py`.

## 1. A self-test bug caught and fixed before any real-data result was seen

The initial synthetic test used a default integer index, but `session_cumulative_vwap` requires a genuine
DatetimeIndex (to compute session boundaries) — fixed by giving the synthetic data a real 1-minute
`DatetimeIndex`. A second issue: the initial test's own price jump (+1.5pt) was too small relative to the
resulting inflated ATR (the jump bar itself widens ATR, since ATR is computed from the same bars) — fixed by
using an unambiguously larger synthetic jump (+5.0pt) that clears the threshold even accounting for this
self-referential inflation. Both caught and fixed during verification, before any real-data output was
computed — fully consistent with RESEARCH_RULES.md 0.7.

## 2. Result

| Gate | n | Mean (pts) | p | Stop-hit rate | vs. 0.5pt floor |
|---|---|---|---|---|---|
| **Dev (2020-2023)** | 514 | **+1.8716** | **0.2133** | 38.3% | **CLEARS** |

527 of 1,291 total trading days qualified under the VIX filter (identical filter to Hypothesis GGGGG); 514 of
the dev-block qualifying days produced a completed extension-reversion trade.

**A genuine near-miss, correctly signed and materiality-clearing, but not statistically significant.** This is
a materially more encouraging result than any of this round's other three trials (GGGGG, HHHHH, IIIII, all
clean, decisive nulls with p-values above 0.7) — the mean is nearly 4× the materiality floor, and the stop-hit
rate (38.3%) is comfortably below chance-adjacent levels seen in some of this family's own weaker constructions,
suggesting the reversion thesis has some genuine directional pull. p=0.2133, however, is not close to the 0.05
bar — this is short of what this project's own standard requires, disclosed honestly as a near-miss, not
softened into anything stronger.

## 3. Disposition

**H_KKKKK is closed, NOT SUPPORTED, per its own frozen decision rule.** Per RESEARCH_RULES.md 0.7, this near-miss does
not license tuning the extension multiplier, ATR window, or hold period as a response to this specific result
— any such variant would be a new, independently motivated, separately pre-registered hypothesis (0.19), not
a response to this one.

**Follow-up, same session — a budget-free CPCV robustness diagnostic** (`reports/
PHASE10_HYPOTHESIS_KKKKK_CPCV_ROBUSTNESS.md`) found this near-miss is **substantially weaker than its own
headline p=0.2133 might suggest**: 0.0% of 28 combinatorial sub-sample paths independently clear significance
(a genuinely fragile robustness profile, not merely underpowered), and the positive signal is concentrated
almost entirely in 2022 — a year this project has already independently confirmed as a genuine statistical
outlier for MNQ, and the same year already found to drive an analogous near-miss in the unrelated WWW/XXX
Bollinger-touch family. This does not change the frozen NOT SUPPORTED disposition, but meaningfully tempers
how promising this near-miss should be read — it looks more like a concentration-in-one-anomalous-year
artifact than a broadly-distributed, merely-underpowered edge.

## 4. Variant budget

1 trial logged (`H_KKKKK_vix_vwap_extension_reversion_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 140/155.**
