# XAU/USD Phase 10 — H43/H44/H45 PBO Results: Low Overfitting Probability (5.7%) — the Threshold Escalation Is Not an Artifact

**Result: PBO = 5.71% (4 of 70 combinatorial splits) — well below the ~50% chance level and below López de
Prado's own commonly cited comfort threshold (~20%).** Executed exactly as pre-registered in
`reports/XAUUSD_PHASE10_HYPOTHESIS_H43_PBO.md`. Script: `scripts/xauusd_phase10_h43_pbo.py`.

## 1. Result

Across all `C(8,4)=70` combinatorial in-sample/out-of-sample splits of the full 2008–2022 sample:

| Metric | Value |
|---|---|
| IS-best variant frequency | V2 (top-quartile, 0.0300): **68/70** splits; V0 (none): 1/70; V1 (median): 1/70 |
| Mean logit | +1.0201 |
| Median logit | +1.0986 |
| **PBO** (fraction with logit ≤ 0) | **0.0571 (4/70)** |

**The tightest threshold (top-quartile) is not only the best in-sample variant almost every single time (68/70
splits) — it also tends to remain the best or near-best out-of-sample in the same splits.** Only 4 of 70 splits
show the classic overfitting signature (IS-best degrading to OOS-below-median).

## 2. Interpretation

This is the specific concern H45 itself raised (an escalating in-sample threshold search risks manufacturing
an apparent edge that doesn't generalize) — PBO is the tool purpose-built to test exactly that concern, and the
answer here is clearly negative: **the relationship between magnitude and edge strength is stable and
order-preserving across time, not a within-sample fitting artifact.** This is consistent with, and now adds a
third independent form of support to, the two already-observed non-adaptive OOS replications (H46, H47), both
of which showed the effect growing rather than shrinking out-of-sample — exactly what a genuine, non-overfit,
monotonically-strengthening-with-magnitude relationship would predict, and exactly what overfitting would not
predict.

**Acknowledged limitation** (stated in the pre-registration, restated here): only 3 variants means PBO's own
resolution is coarse — this is a real constraint on how much weight a single PBO run with n=3 configurations
can bear, not manufactured extra variants to improve resolution artificially. Read as one corroborating check
among several, not a standalone proof.

## 3. Updated overall picture for the breakeven-inflation candidate

Four independent, complementary checks now all point the same direction:
1. **Correlation/significance** — strong and OOS-replicating (H43→H46→H47, p shrinking from 0.0072 to 0.0000).
2. **Cost-clearance** — both dev-block thresholds now independently OOS-validated as cost-net positive, by an
   increasing margin (H46: 1.03x, H47: 2.19x).
3. **CPCV path stability** — 25/28 (89.3%) of combinatorial sub-period paths positive, one named/explained weak
   region (2015-2019 range/recovery regime).
4. **PBO** — 5.71%, low overfitting probability; the threshold-magnitude relationship is order-preserving
   across time, not an in-sample artifact.

**DSR remains the one unresolved leg**, and vol-scaling (this session) ruled out the simplest fix. Per
RESEARCH_RULES.md 0.5's own standard that these tools are complementary and non-substitutable, this candidate is not
declared Category C on the strength of the other three alone — but it is now, by a wide margin, the
best-evidenced, most rigorously cross-checked candidate this project has produced on the XAU/USD track, and the
specific overfitting concern that made H45 worth doubting in the first place has now been directly tested and
found not to apply.

## 4. Variant budget

Not logged against the variant budget — Phase 10 validation-rigor diagnostic, matching the CPCV precedent.
