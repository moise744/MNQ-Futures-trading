# XAU/USD Phase 6 — H43 Magnitude-Conditioning Results: Genuine Concentration Found, Gap to Cost Narrows to ~1.23×

**Result: CONCENTRATES, significant — and the cost gap narrows dramatically, though it still doesn't clear.**
Executed exactly as pre-registered in `reports/XAUUSD_PHASE6_HYPOTHESIS_H43_MAGNITUDE_CONDITIONING.md`. Script:
`scripts/xauusd_phase6_h43_magnitude_conditioning.py`.

## 1. Result

| Group | n | r | p |
|---|---|---|---|
| Above-median \|breakeven_change\| (large moves) | 1,427 | **+0.0847** | **0.0020** |
| Below-median \|breakeven_change\| (small moves) | 1,442 | −0.0281 | 0.3210 |

The below-median group is essentially null (nominally wrong-signed, not significant) — **the entire pooled
effect found in H43 lives in the large-move half of the sample**, exactly mirroring H35's own successful
concentration finding for H27, and unlike H38's own null result for H37's magnitude conditioning.

**Cost check on the above-median group**: implied mean edge **+1.2842pt** vs. H43's own already-computed
worst-case cost (1.5855pt) — **only ~1.23× short**, a dramatic narrowing from the pooled sample's ~2.76×
shortfall. This is the closest any finding on this entire XAU/USD track has come to clearing cost.

## 2. Interpretation

**A real, mechanistically coherent concentration**: larger shifts in the market's own inflation expectations
produce a proportionally stronger, more statistically confident gold reaction (p=0.0020 vs. the pooled p=0.0072),
while small, likely noise-dominated breakeven moves show no relationship at all — a clean, sensible pattern, not
an artifact (the below-median group isn't just weaker, it's a genuine null with a nominally opposite sign,
exactly the signature a real "signal buried in noise" story would produce).

**Still not there**: 1.23× short of cost is close, but the frozen decision rule is unambiguous — this does not
clear it. Per this track's own standing discipline (same as H35's own disposition), this is reported as
"concentrates, significant, still short of cost," not inflated into a Category C claim on the strength of a
promising ratio.

## 3. Disposition

**CATEGORY B, still DSR-failed by construction (mean edge does not exceed cost) — but flagged prominently as
this track's single most promising remaining lead.** A natural next step, if pursued: does the concentration
hold at an even more extreme threshold (e.g., top quartile or decile of \|breakeven_change\|, not just
above/below median) — genuinely worth a dedicated future trial given how close this one came, but not chased in
this same pass per the standing one-conditioning-check-per-trial discipline this track has followed all session
(H35, H38).

**⚠ Addendum, added after H45**: a formal DSR check on this above-median group's own return series (Sharpe
0.0819) confirms **DSR ≈ 0** — this result does not survive multiple-testing correction either, consistent with
H45's own more extreme threshold. See `XAUUSD_PHASE6_HYPOTHESIS_H45_RESULTS.md` §2 for the full discussion of
why: this and H45 are two points on the same escalating, adaptively-chosen-threshold sequence, not independent
tests. The pooled H43 result (not threshold-selected) remains the more defensible finding of the two.

## 4. Variant budget

Trial logged: `hypothesis_id="XAU_H44_h43_magnitude_conditioning"`, phase 6. XAU/USD trial count now **44 of 50,
6 remaining.**
