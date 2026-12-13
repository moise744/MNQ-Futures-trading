# XAU/USD Phase 6 — H45 Results: Top-Quartile Group Clears Cost In-Sample — But Fails DSR Decisively

**Headline result, stated in the order that actually matters: the top-quartile group clears cost in-sample
(edge 2.374 vs. cost 1.586), but the mandatory DSR check shows this does NOT survive multiple-testing
correction (DSR ≈ 0). The correct reading of this trial is a caution about sequential threshold-selection, not
a validated edge.** Executed exactly as pre-registered in `reports/XAUUSD_PHASE6_HYPOTHESIS_H45_EXTREME_MAGNITUDE.md`.
Script: `scripts/xauusd_phase6_h45_extreme_magnitude.py`.

## 1. The result, and why it is not being reported as a finding despite looking like one

| | n | r | p | Implied edge | vs. H43's cost (1.5855) |
|---|---|---|---|---|---|
| Pooled (H43) | 2,869 | +0.0647 | 0.0072 | 0.5748 | 2.76× short |
| Above-median (H44) | 1,427 | +0.0847 | 0.0020 | 1.2842 | 1.23× short |
| **Top-quartile (H45)** | 730 | **+0.1212** | **0.0020** | **2.3740** | **Clears cost (1.50× cost)** |

Taken at face value, this is a clean, monotonic, mechanistically coherent pattern: the effect strengthens
steadily as the conditioning threshold tightens, and the most extreme subset clears cost with room to spare.

**The mandatory DSR check tells a different story**: Sharpe = 0.1459, expected max Sharpe under the null across
this track's own 45 trials = 0.7760, **DSR ≈ 5.3×10⁻⁶⁹ (numerically zero)**. A Sharpe ratio this modest in
absolute terms is entirely explainable by chance alone once properly corrected for how many trials this track
has now run — it does not come close to clearing the bar a genuinely surprising result would need to clear.

## 2. The honest reason this happened — a real methodological lesson, not just "the DSR said no"

H44 and H45 are not two independent tests — they are two points on the **same escalating sequence**: median
split first, then (having seen that split showed concentration) a more extreme quartile split. Each individual
step was frozen before its own specific result was computed, which is real and matters — but the *sequence
itself*, choosing to push toward a more extreme threshold specifically because the previous, less extreme
threshold looked promising, is a form of adaptive search that erodes independence in exactly the way RESEARCH_RULES.md
0.19's degree-of-freedom tracking exists to catch. A smaller, more extreme subset of any noisy series will
almost always show a larger point estimate than a larger, less extreme subset — some of that is the genuine
concentration H44 found; some of it is mechanically guaranteed by shrinking the sample toward whichever tail
happens to look best. This trial cannot cleanly separate how much of each is present, and the DSR check is
exactly the tool this project built to catch that ambiguity rather than resolve it by eye.

## 3. Disposition — deliberately not a Category C claim, per the pre-registration's own explicit caveat

**This is NOT elevated to Category C, or to any validated finding.** The pre-registration itself stated in
advance: even a cost-clearing result here "still requires its own full re-validation before any Category C
claim." That validation has now been attempted (via DSR) and has decisively failed. **Per this hypothesis's own
frozen design, this was also declared the last magnitude-threshold variant on this candidate** — no further,
even-more-extreme thresholds will be tried chasing a cleaner result.

**What remains true and valuable from this whole H43→H44→H45 arc**: the *pooled*, un-conditioned H43 result
(r=+0.0647, p=0.0072, n=2,869 — this track's largest, least-adaptively-selected sample on this candidate)
remains this track's most promising macro-fundamental finding, honestly Category B, DSR-failed at the pooled
level too but by a much more defensible margin than the escalating-threshold sequence produced. **If this
candidate is pursued further, the correct next step is a single, pre-specified magnitude threshold tested fresh
on the untouched 2019–2022 validation block — not a further search across development-block thresholds.**

## 4. Variant budget

Trial logged: `hypothesis_id="XAU_H45_h43_extreme_magnitude_conditioning"`, phase 6. XAU/USD trial count now
**45 of 50, 5 remaining.**

## 5. CORRECTION (added same session, after further DSR investigation)

The DSR figure above (≈5.3×10⁻⁶⁹, using sr0=0.776) used a **biased benchmark** — 3 unrelated trials (H12/H30/
H36) had logged a volatility-difference metric, not a trading return series, as their `return_series`,
inflating the expected-max-Sharpe-under-null benchmark. Recomputed against the track's current ledger with
those 3 trials correctly excluded (sr0=0.154): **corrected DSR for H45 ≈ 0.413** — dramatically higher, though
still a probability, not a pass/fail claim, and §2's own independent methodological concern (H44→H45 is an
adaptive, escalating threshold sequence, not an independent test) is **completely unaffected by this
correction** and remains the primary, standalone reason this trial is not elevated to a finding. Full detail
and every other affected trial: `reports/XAUUSD_VARIANT_BUDGET_DSR_BENCHMARK_CORRECTION.md`.
