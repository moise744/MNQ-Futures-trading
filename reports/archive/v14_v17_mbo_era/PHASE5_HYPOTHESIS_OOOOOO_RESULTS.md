# Phase 5 Results — Hypothesis OOOOOO (joint VIX + overnight-range model)

**Disposition: ★ SUPPORTED ★ — both VIX and overnight range remain independently, strongly significant
net of each other in BOTH the development block and the genuinely blind 2024 validation block, a
materially more robust joint result than H_BBBBB's own comparable (VIX + trailing-range) model.**

## Result table

| Gate | VIX coef | VIX p | Overnight-range coef | Overnight-range p | R² | n |
|---|---|---|---|---|---|---|
| 1 (dev 2020-2023) | +22.0073 | 0.0000 | +54.3219 | 0.0000 | 0.3464 | 1,017 |
| 2 (validation 2024, blind) | +140.5411 | 0.0000 | +25.1920 | 0.0002 | 0.3595 | 259 |

**Overall: SUPPORTED** (VIX's own gated coefficient positive and p<0.05 in both blocks).

## Interpretation

**This is a materially stronger and more stable joint-model result than H_BBBBB's own comparable test.**
H_BBBBB (VIX + H_AAAAA's trailing RTH range) found VIX robustly significant in both blocks, but the
*other* predictor (trailing range) lost its own significance by the validation block (p=0.9041,
essentially zero, per `PHASE5_HYPOTHESIS_BBBBB_RESULTS.md`) — a later diagnostic
(`PHASE10_HYPOTHESIS_BBBBB_YEAR_BREAKDOWN.md`) traced this to the trailing-range predictor's own
coefficient decaying monotonically within the development block itself, well before validation began.

**Here, BOTH predictors stay significant in BOTH blocks** — overnight range's own validation-block
p-value (0.0002) is comfortably below the 0.05 bar, not merely surviving by a thin margin. The joint
model's own R² (0.3464 dev, 0.3595 validation) is the highest this session has produced for any MNQ
forward-volatility construction, and — notably — the validation R² is *slightly higher* than the
dev-block R², the opposite of the attenuation pattern seen in most of this project's other joint models.

**A genuinely informative shift in relative predictor strength between blocks is also worth noting**: in
the development block, overnight range's own standardized coefficient (+54.32) is more than double VIX's
own (+22.01) — overnight range dominates. In the validation block, this reverses sharply: VIX's own
coefficient (+140.54) is now more than five times overnight range's own (+25.19) — VIX dominates. Both
remain significant throughout, but which one carries more of the joint model's own explanatory weight
shifts substantially between the two periods. This is disclosed as an observed pattern, not chased into a
new hypothesis in this same pass (RESEARCH_RULES.md 0.7) — a natural, distinct future candidate would be a
year-by-year breakdown of each predictor's own coefficient (mirroring the already-established BBBBB/
year-breakdown diagnostic precedent) to characterize this shift further, not performed here.

## Explicitly scoped, per RESEARCH_RULES.md 0.2

**This remains a raw EDGE-layer/diagnostic finding, not a trading signal** — it establishes that VIX and
MNQ's own overnight range carry genuinely complementary, not redundant, forward-volatility information
for MNQ, together explaining substantially more of the day's own forward range than either alone. This
is now the strongest of this project's three joint volatility-forecasting models (H_BBBBB, H_DDDDD, and
this one), all of which remain descriptive/diagnostic rather than directly actionable without further
signal/entry and execution-layer research.

## MNQ variant budget

Logged as trial `H_OOOOOO_vix_overnight_range_joint_model_mnq` (trial_id 175) in
`reports/variant_budget_log.jsonl`. **MNQ variant budget: 170 of 175 used, 5 remaining.**
