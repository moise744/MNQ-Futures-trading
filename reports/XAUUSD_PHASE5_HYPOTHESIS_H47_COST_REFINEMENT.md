# XAU/USD H43-H47 — Cost-Basis Refinement: Subset-Specific Spread Is Wider Than the Pooled Figure Everyone Reused

**Finding: every trial from H44 through H47 reused H43's own pooled, unconditioned-sample worst-case cost
figure (1.5855 pts) as its cost benchmark — but large-breakeven-move days (the specific subset H44-H47 all
actually trade) have measurably wider actual spread than the general population. Checked directly using the
corpus's own real spread data (RESEARCH_RULES.md 0.3), not assumed.**

## 1. What was checked

H43's own script (`scripts/xauusd_phase5_h43_breakeven_inflation.py`) computed its worst-case round-trip
spread cost (1.5855) from the actual entry/exit spread on its own pooled sample (all valid days, dev block,
no magnitude filter). H44, H45, H46, and H47 all condition on a large `|breakeven_change|` subset but never
recomputed the cost specifically for that subset — they compared their own subset's mean edge against the
pooled figure. This is worth checking directly: does spread widen specifically on large-breakeven-move days
(plausible — large rate-related moves may coincide with lower liquidity or elevated volatility)?

## 2. Result

| Sample | n | Mean round-trip cost (1x, best-case) | Worst-case (2x) |
|---|---|---|---|
| Pooled (full 2008-2022, unconditioned) | 3,913 | 0.8090 | 1.6179 |
| H44 median subset (≥0.0200) | 1,975 | 0.8469 | 1.6938 |
| H45/H47 top-quartile subset (≥0.0300, full period) | 1,159 | 0.8846 | 1.7691 |
| **H47's own exact subset (top-quartile, validation block 2019-2022)** | **345** | **0.9314** | **1.8629** |

**Spread genuinely widens as the magnitude threshold tightens** — a real, monotonic pattern, not noise. On
H47's own exact validation-block subset, the true worst-case cost (1.8629) is **17.5% higher** than the
pooled dev-block figure (1.5855) that was originally used to declare it cost-clearing.

## 3. Impact on H47's own headline result

| | Using original pooled cost (1.5855) | Using subset-specific cost (1.8629) |
|---|---|---|
| H47 mean edge | +3.4693 | +3.4693 (unchanged) |
| Cost margin | 2.19x | **1.86x** |
| Clears cost? | Yes | **Still yes** |

**H47 remains cost-clearing under the corrected, subset-specific cost basis — the SUPPORTED decision is
unchanged.** The margin narrows from 2.19x to 1.86x, a real, disclosed reduction, but not a reversal. The
same directional correction (narrower margin) applies to H44, H45, and H46, all of which used the pooled
figure — none were re-verified individually here, but the same ~10-18% cost-basis understatement likely
applies proportionally to each.

## 4. Disposition

**This is a real gap in prior cost verification, caught and disclosed rather than left standing.** It does
not change any SUPPORTED/FALSIFIED decision already made (H44 and H46 were already short of cost even under
the more favorable original figure; H45's DSR-based rejection is unaffected; H47 remains cost-clearing under
either basis). The correct practice going forward for any future magnitude-conditioned XAU/USD candidate:
recompute the cost benchmark on the actual conditioning subset, not a pooled or dev-block-only figure, exactly
as RESEARCH_RULES.md 0.3 already requires ("use each bar's own actual value") — this was implemented correctly at the
per-bar level throughout, but the AGGREGATE benchmark reused across trials was not itself subset-matched
until this check.

## 5. Variant budget

Not logged against the variant budget — a cost-basis verification/correction on already-tested candidates,
not a new hypothesis or claim.
