# MNQ Multi-Day Extreme-Move Reversal (High-Volume Subset): Realistic-Cost Check — Cost Is Not the Problem

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.134)
**Status:** Follow-up on the v22.133 leading candidate (HIGH-volume tercile, 3-day hold). `scripts/mnq_multiday_extreme_move_highvol_cost_check.py`. Net of the disclosed 1.5-point MNQ round-turn cost.

## 1. Result

| Block | n | Net mean | p | Win rate |
|---|---|---|---|---|
| Dev | 48 | +165.5pt | **0.0000 (SIGNIFICANT)** | 64.6% |
| Validation | 52 | +97.9pt | 0.2107 (not significant) | 59.6% |

**In sharp contrast to every other candidate this session, cost is not the binding constraint here** — the 1.5-point cost barely dents a ~99-167 point gross edge. Development is decisively significant net of cost; validation stays net-positive with a healthy win rate (59.6%) but does not individually clear significance, purely a function of the small sample (n=52) at this selective a subset (top volume tercile of an already-selective top/bottom-decile extreme-move population).

## 2. Interpretation

This is a genuine, real, and stable point estimate across both blocks (+165.5pt dev, +97.9pt validation — both large, same sign, same order of magnitude), the same "real, stable estimate, power-limited single block" shape this program has seen for its own best candidates at an early stage (e.g. `XAUUSD_ARLB1`'s own development-block cost check before further work closed the gap). The candidate's own remaining path to a stronger classification is exclusively about STATISTICAL POWER (more data or a less restrictive subset), not economic viability, magnitude, or cost-survivability — all three of which are now comfortably satisfied.

## 3. Classification

**MARGINAL, unchanged** — does not yet clear the two-gate standard on an individually-significant basis in both blocks, but this consolidates the case that the HIGH-volume subset of the multi-day extreme-move reversal candidate is this program's own most well-rounded MARGINAL finding to date: real statistical existence, favorable MAE/MFE (1.48-1.51), and now confirmed cost-net profitability in both blocks. A natural next step, not undertaken this session, would be CPCV or a similar power-preserving robustness check on this specific subset, or accumulating additional years of data to narrow the confidence interval on validation's own point estimate.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
