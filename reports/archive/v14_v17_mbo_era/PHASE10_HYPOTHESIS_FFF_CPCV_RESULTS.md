# MNQ Phase 10 — Hypothesis FFF CPCV Results (Dev Block): Broadly Stable, 89.3% of Paths Positive

**Result: the dev-block correlation is directionally stable across most combinatorial sub-periods — 25/28
(89.3%) paths positive, an almost identical stability profile to the XAU/USD track's own H43 CPCV check (also
25/28, 89.3%).** Diagnostic, not logged against the variant budget. Script:
`scripts/phase10_hypothesis_fff_cpcv.py`. Restricted to the dev block only (2020-2023) — the block that
actually passed its own gates; does not touch the 2024 validation block or the 2025 holdout.

## 1. Result

Reference (pooled dev block): n=350, r=+0.2007, p=0.0000.

| Metric | Value |
|---|---|
| Mean r across 28 paths | +0.1825 |
| Median r | +0.1974 |
| Std dev | 0.1561 |
| Min / Max | −0.1090 / +0.4248 |
| Paths r > 0 | **25/28 (89.3%)** |
| Paths p<0.05 AND r>0 | 12/28 (42.9%) |
| Paths r < 0 (wrong-signed) | 3/28 |

## 2. The three wrong-signed paths

All three involve some pair among groups 2, 4, and 7 (spanning roughly 2021-03 through 2023-12 collectively) —
diffuse rather than concentrated in one clean, nameable regime the way XAU/USD's own weak region
(2015-2019 "range/recovery") was. No further attempt made to characterize this — MNQ's own regime taxonomy is
less developed than gold's ~23-year history affords, and manufacturing a regime story here would be
speculation, not evidence.

## 3. Interpretation

**Independently-significant path rate (42.9%) is lower than XAU/USD's own equivalent check (57.1%)** — expected
given MNQ's dev-block sample (350 qualifying days) is roughly a fifth the size of XAU/USD's combined sample
(3,913), producing wider per-path confidence intervals even when the underlying relationship is similarly
strong. The overall directional-stability rate (89.3%) is nonetheless reassuring and essentially identical
across two structurally very different instruments and mechanisms — a mild point in favor of a genuine,
non-fragile pattern, though this does not change Hypothesis FFF's own NOT SUPPORTED disposition (the
validation-block power problem is unaffected by dev-block stability).

## 4. Variant budget

Not logged against the variant budget — Phase 10 diagnostic on an already-tested candidate.
