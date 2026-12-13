# MNQ_CAA1 — Cost-Sensitivity Sweep: How Much Room Does the Edge Actually Have?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.34)
**Status:** Discovery/Stage-2-adjacent sensitivity analysis, not a new hypothesis test. Budget-free (Part II §II.12) — no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_caa1_cost_sensitivity_sweep.py`

## 1. Motivation

The Stage 3 deployment-readiness document (`MNQ_CAA1_STAGE3_DEPLOYMENT_READINESS.md`, §4.3) flagged the disclosed 1.5-point round-turn cost assumption used throughout `MNQ_CAA1`'s own record (v22.10) as the single most concrete, actionable open item — a broker-verified figure was not yet available. Rather than wait, this computes net expectancy and block-level significance across a full range of plausible round-turn costs, and solves directly for the **breakeven cost** in each block. This is directly useful *now*, independent of the exact real cost figure: once that figure is known, it can simply be checked against the grid and breakeven below.

## 2. Method

Reuses the exact point-return construction from `mnq_continuation_after_absorption_cost_check.py` (v22.10) verbatim. Round-turn cost swept from 0.0 to 4.0 points in 0.5-point steps; net mean and block-bootstrap significance computed at each step, for development, validation, and pooled.

## 3. Results

| Cost (pt / $) | Dev net (pt) | Dev p | Dev sig? | Val net (pt) | Val p | Val sig? | Pooled net (pt) | Pooled p | Pooled sig? |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 / $0.00 | +3.987 | 0.0347 | **YES** | +3.976 | 0.0200 | **YES** | +3.981 | 0.0013 | **YES** |
| 0.5 / $1.00 | +3.487 | 0.0733 | no | +3.476 | 0.0360 | **YES** | +3.481 | 0.0053 | **YES** |
| 1.0 / $2.00 | +2.987 | 0.1473 | no | +2.976 | 0.0773 | no | +2.981 | 0.0180 | **YES** |
| 1.5 / $3.00 (originally assumed) | +2.487 | 0.2440 | no | +2.476 | 0.1393 | no | +2.481 | 0.0493 | **YES** (barely) |
| 2.0 / $4.00 | +1.987 | 0.3760 | no | +1.976 | 0.2467 | no | +1.981 | 0.1107 | no |
| 3.0 / $6.00 | +0.987 | 0.7807 | no | +0.976 | 0.6000 | no | +0.981 | 0.4867 | no |
| 4.0 / $8.00 | −0.013 | 0.7593 | no | −0.024 | 0.9253 | no | −0.019 | 0.8827 | no |

**Breakeven round-turn cost (mean net expectancy = 0)**: Development 3.987pt ($7.97), Validation 3.976pt ($7.95), Pooled 3.981pt ($7.96) — remarkably consistent across all three cuts.

## 4. Interpretation

**The originally-assumed 1.5-point cost sits at only 38% of the true breakeven in both blocks.** There is substantially more room in the raw edge than the earlier conservative assumption implied — if real broker costs turn out to be at or below the 1.5-point figure already used throughout this candidate's record, the gross edge has roughly 2.5× more headroom before it would be fully erased.

**A genuinely informative asymmetry between blocks**: development's own individual significance is more fragile to cost than validation's — it survives only at zero cost (p=0.035) and is already lost at just 0.5 points (p=0.073), while validation stays individually significant through 0.5 points (p=0.036) and only loses significance at 1.0 point (p=0.077). Neither block clears significance individually at the originally-assumed 1.5-point cost (consistent with what v22.10 already reported) — this sweep adds the specific thresholds, not a new conclusion.

**Pooled significance survives up to 1.5 points** (p=0.049, right at the boundary) but not 2.0 points (p=0.111) — this is the same pooled-only significance pattern already disclosed in v22.10 and the formal registration (v22.11), now shown across the full cost range rather than at one assumed point.

**This does not change `MNQ_CAA1`'s own classification** (PROMISING/EXPLORATORY) or resolve the per-block net-of-cost power limitation itemized in the Stage 3 document — it characterizes the *shape* of that limitation precisely, which is directly useful for interpreting whatever real cost figure eventually replaces the disclosed assumption. If real costs turn out to be low (e.g., an active/professional-tier commission structure with a tight spread), the individual-block significance gap may narrow or close entirely; if real costs are higher than 1.5 points (a wider retail spread, more realistic slippage under size or volatility), the edge would be under more pressure than previously disclosed.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — sensitivity analysis, not a hypothesis test.
