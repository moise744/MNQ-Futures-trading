# MNQ Midday-Lull Breakout: Realistic-Cost Check — Does Not Clear the Cost-Net Two-Gate

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.126)
**Status:** Follow-up on the v22.125 MARGINAL candidate (5/6-year sign consistency). `scripts/mnq_midday_lull_breakout_cost_check.py`.

## 1. Construction

Net of the disclosed 1.5-point round-turn cost assumption already used throughout this program's own MNQ cost checks, at the 5-minute horizon, fading the breakout's own direction (this candidate's edge leans reversal).

## 2. Result

| Block | n | net mean | p | Win rate |
|---|---|---|---|---|
| Dev | 834 | −0.5905pt | 0.4807 (not significant) | 42.1% |
| Validation | 799 | +1.5648pt | **0.0473 (SIGNIFICANT)** | 47.4% |
| Pooled | 1,633 | +0.4640pt | 0.4453 (not significant) | 44.7% |

**Development is net-NEGATIVE** (not significantly so, but the point estimate itself is on the wrong side) while validation is net-positive and individually significant — the opposite asymmetry from the usual "real dev effect, validation fades" shape, and NOT a genuine cost-net two-gate pass either way (a candidate needs both blocks net-positive, ideally both significant, to clear this bar).

## 3. Interpretation and classification

**Does not clear the cost-net two-gate.** The gross statistical MARGINAL classification (v22.125, based on log-return sign consistency across 5/6 years) does not translate into a clean point-value, cost-net edge — development's own gross magnitude was too small to begin with (reflected in its own log-return point estimates of only 1-2bp) to survive the 1.5-point cost once converted to real point values. Validation's own apparent net significance is a single-block result and, per this program's own repeatedly-learned lesson (Part I §10), is not sufficient on its own.

Closes out the midday-lull breakout as a tradable candidate for now. The underlying gross statistical-existence finding (v22.125, MARGINAL) stands unchanged as valid but untradable-as-specified research.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
