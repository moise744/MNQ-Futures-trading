# XAU/USD Phase 10 — H47 Assembled-Series PBO Results: the Stop-Design Choice Sits Right at the Comfort Boundary (PBO=20%)

**Result: PBO = 20.0% (14/70) for the execution-design (stop-loss) variant selection — right at the
conventional ~20% comfort boundary, not decisively low like the entry-threshold check (5.71%).** Executed
exactly as pre-registered in `reports/XAUUSD_PHASE10_HYPOTHESIS_H47_ASSEMBLED_PBO.md`. Script:
`scripts/xauusd_phase10_h47_assembled_pbo.py`.

## 1. Result

Across `C(8,4)=70` combinatorial IS/OOS splits, comparing the 4 already-tested execution designs (no-stop,
1.0x, 1.5x, 2.0x realized-vol stop):

| Metric | Value |
|---|---|
| IS-best variant frequency | 2.0x: 45/70 (64%); no_stop: 20/70 (29%); 1.0x: 4/70; 1.5x: 1/70 |
| Mean logit | +0.4815 |
| Median logit | +0.4055 |
| **PBO** | **0.2000 (14/70)** |

## 2. Interpretation

This is a genuinely different, more equivocal result than the entry-threshold PBO check (5.71%, decisively
low). Here, **2.0x and no-stop are real competitors** — 2.0x is IS-best in the majority of splits (64%), but
no-stop still wins outright in nearly a third of them (29%), and 20% of splits show the classic IS-best-
degrades-OOS overfitting signature. This is consistent with, and explains, the original stop-loss comparison's
own small margin (+0.1424 no-stop vs. +0.1469 for 2.0x — a modest improvement, not a decisive one). A close
call between two options will naturally show more split-to-split rank instability than a clear, large-margin
winner would.

## 3. Disposition — an honest tempering, not a reversal

**This does not overturn the stop-loss result** — 2.0x remains the more frequent in-sample winner and the
mechanistic reasoning (tight stops whipsaw out of a front-loaded move; a wide stop barely interferes while
capping outliers) is unaffected by this check. But **the specific choice to add a 2.0x stop should be treated
as a plausible, mild refinement, not a robustly established one** — at PBO=20%, right at the conventional
comfort boundary, this is meaningfully weaker support than the entry-threshold choice (H43→H44→H45's own
5.71% PBO) received. Both the no-stop and 2.0x-stop designs remain reasonable choices; neither is definitively
ruled in or out by this check alone.

## 4. Variant budget

Not logged against the variant budget — Phase 10 diagnostic on an already-tested candidate's execution
design.
