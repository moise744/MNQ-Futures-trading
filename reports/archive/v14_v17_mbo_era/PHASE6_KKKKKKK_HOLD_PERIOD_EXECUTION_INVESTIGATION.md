# Stage 2 Investigation: Can KKKKKKK's Own Near-Miss Become a Lower-Timeframe Execution Signal? — No, the Data Says the Opposite

**Owner-directed investigation, not a new Stage 1 hypothesis. Not logged against the variant budget.** Directly per the owner's own explicit instruction: "focus specifically on the Bollinger speed-of-approach near-miss and investigate whether it can become a lower-timeframe execution signal."

## Framing the question honestly first

KKKKKKK is already execution-native at 1-minute resolution — unlike TTTTTT (a 10-day raw-edge horizon that needed, and failed, translation to intraday execution, per RESEARCH_RULES.md 0.25 point 7), there is no timeframe-mismatch problem here in the sense that word usually means on this project. KKKKKKK's own disclosed shortfall (`PHASE5_HYPOTHESIS_KKKKKKK_RESULTS.md`) is a genuine but well-characterized statistical **power** limitation on the smaller 2024 validation slice (n=1,345) — its own CPCV/leave-one-month-out check (`PHASE10_HYPOTHESIS_KKKKKKK_CPCV_ROBUSTNESS.md`) already confirmed the underlying relationship is real and stable on the pooled sample (100% of 60 months stay significant when individually removed).

The genuinely testable version of the owner's own question, reframed honestly: **does the reversion this signal captures actually complete within the already-used 10-minute hold, or does it resolve faster — and if it resolves faster, would cutting the hold short tighten the outcome distribution enough to make the identical edge easier to detect statistically** (a legitimate execution-layer question per RESEARCH_RULES.md 0.2's own explicit license to test exit design head-to-head)?

## Method

`scripts/kkkkkkk_holdperiod_sweep_evidence_gathering.py`. Reuses the identical touch-detection and fast-approach filter (frozen speed threshold, ≥22.0pt) from KKKKKKK's own construction, but computes the trade outcome at 8 different candidate hold periods (2/3/5/7/10/15/20/30 minutes) **from the exact same detected touch**, so every hold length is measured on a directly comparable population — a clean, controlled comparison, not a re-scan with a different signal population per hold length. Dev block only (2020-2023). n=4,702 (a modest, disclosed reduction from KKKKKKK's own published 4,748, because this script's own sequential-trade lockout is conservatively fixed at the LONGEST tested hold, 30 minutes, so every hold column shares an identical, non-overlapping trade population — not a construction error, a deliberate methodological choice for a clean comparison).

## Result

| Hold | n | mean (pt) | std (pt) | p | win% | stop% |
|---|---|---|---|---|---|---|
| 2m | 4,702 | +0.2398 | 7.55 | 0.0296 | 20.5% | 78.1% |
| 3m | 4,702 | +0.2224 | 8.52 | 0.0734 | 17.0% | 82.3% |
| 5m | 4,702 | +0.2316 | 9.72 | 0.1025 | 13.8% | 85.9% |
| 7m | 4,702 | +0.3399 | 11.07 | 0.0354 | 12.1% | 88.0% |
| **10m (original)** | 4,702 | **+0.3922** | 12.18 | **0.0273** | 10.7% | 89.6% |
| 15m | 4,702 | +0.3483 | 13.52 | 0.0774 | 9.0% | 91.5% |
| 20m | 4,702 | +0.3623 | 14.24 | 0.0811 | 8.3% | 92.2% |
| 30m | 4,702 | +0.4934 | 16.60 | 0.0416 | 6.9% | 93.7% |

**Neither the mean nor the p-value is monotonically improved by a shorter hold.** The strongest single result across the entire sweep remains the already-published 10-minute hold (p=0.0273), with 30 minutes a close second (p=0.0416) — the shortest holds tested (2/3/5 minutes) are, if anything, WEAKER and less significant than the original construction, not stronger.

**Year-by-year at the shortest (2-minute) hold, directly checked, not assumed**: 2020 p=0.0824, 2021 p=0.8985 (essentially nothing), 2022 p=0.0872, 2023 p=0.5739 — **zero of four years individually significant**, a materially less robust pattern than the original 10-minute construction's own year breakdown (2022 alone independently significant, p=0.0311).

**A genuine, informative asymmetry explains the pattern**: win rate actually falls as hold length increases (20.5% at 2m → 6.9% at 30m) while the mean return rises — because the tight, fast-triggering stop catches an increasing share of trades as more time is given for a stop to be hit (78.1%→93.7% stop-hit rate across the sweep), but the trades that survive to a longer hold and eventually reverse do so by a large enough margin to more than compensate. **A 2-minute hold's own higher apparent win rate is not evidence of a faster, cleaner reversion — it is largely trades that simply have not yet had time to reach their own stop**, not genuinely completed reversions.

## Conclusion — a direct, honest answer to the owner's own question

**No — cutting this signal's own hold period short does not make it a cleaner or more effective lower-timeframe execution signal. The data says the opposite**: this specific reversion mechanism appears to genuinely need time (10 minutes or more) to play out; a shorter hold does not capture a "faster" version of the same edge, it captures an incomplete, weaker, less year-consistent slice of it. If anything, the sweep suggests the edge may extend usefully beyond 10 minutes (30-minute hold shows the second-best result), the opposite direction from "lower timeframe."

This is a genuine, disclosed negative finding for the specific question asked — not a reason to abandon KKKKKKK's own already-confirmed-real, already-robust near-miss, which remains exactly as characterized: correctly signed, statistically real on the pooled sample, but underpowered on the smaller 2024-only validation slice. The honest paths forward for KKKKKKK specifically, none pursued in this same investigation: (a) more MNQ history (none currently available beyond the permanently-spent 2025 holdout); (b) an owner-authorized fresh validation split; (c) accepting a longer hold (e.g. 30 minutes, this sweep's own second-strongest result) as a genuinely different, distinct hypothesis variant, formally pre-registered and tested fresh — not pursued here, since escalating a specific new hold length chosen from this sweep's own results would be exactly the post-hoc parameter selection RESEARCH_RULES.md 0.7 exists to prevent.

## Disposition

Investigation complete, per the owner's own explicit direction. Does not reopen KKKKKKK's own frozen NOT SUPPORTED disposition (RESEARCH_RULES.md 0.7/0.20 — a Stage 2 execution-layer characterization, not a re-test). **MNQ variant budget unaffected: 193 of 205 used, 12 remaining.**
