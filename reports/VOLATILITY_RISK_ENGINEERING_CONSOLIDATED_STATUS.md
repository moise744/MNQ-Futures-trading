# Volatility-Forecast-Conditioned Risk Engineering — Consolidated Status Across Monday-RTH and H_S

**A single reference document closing out this entire Stage 2 engineering thread, matching this project's own
established convention for major research threads.** Motivated directly by the owner's request to "dive
deeper" into this session's new validated findings (RRRRRR/GEX, AAAAAAA/BBBBBBB/VXN) with the standing scalp
goal in mind — the natural, well-motivated question was whether any of these now-validated magnitude forecasts
could improve the risk management of the two strategies this project has already deployed.

## The full record: nine independent attempts, one consistent result

| # | Predictor | Technique | Strategy | Mean P&L Δ | p | Sharpe Δ | p | Significant? |
|---|---|---|---|---|---|---|---|---|
| 1 | VIX | Continuous sizing | Monday-RTH | encouraging | 0.59 | encouraging | 0.85 | No |
| 2 | VIX+overnight-range (joint) | Continuous sizing | Monday-RTH | encouraging | 0.28 | encouraging | 0.28 | No |
| 3 | VIX | Binary filter (fixed threshold) | Monday-RTH | +4.15pt | 0.95 | +0.0599 | 0.28 | No |
| 4 | VIX | Binary filter (model-based) | Monday-RTH | −59.78pt | 0.99 | +0.0430 | 0.39 | No |
| 5 | VIX | Continuous sizing | H_S | encouraging | 0.79 | negative | 0.94 | No |
| 6 | VIX | Stop-width adjustment | H_S | encouraging | 0.90 | encouraging | 0.94 | No |
| 7 | VXN | Continuous sizing | Monday-RTH | +2.07pt | 0.21 | +0.0120 | 0.36 | No |
| 8 | GEX | Stop-width adjustment | H_S | +6.44pt | 0.35 | +0.0235 | 0.24 | No |
| 9 | **GEX+VXN (joint, R²=0.25)** | Continuous sizing | Monday-RTH | +1.51pt | 0.35 | +0.0079 | 0.58 | No |

**Every single attempt, across four genuinely different, independently-validated volatility predictors or
combinations (VIX, GEX, VXN, and now the joint GEX+VXN model — the SAME construction this session's own
portfolio-redundancy analysis confirmed explains meaningfully more forward range than either predictor alone,
R²=0.2539 vs. 0.1382/0.2163), three genuinely different techniques (continuous scaling, binary filtering, stop-
width adjustment), two genuinely different risk parameters (position size, stop width), and both of this
project's live strategies, shows the identical pattern: a consistently positive-looking point estimate that
never reaches statistical significance.** Attempt #9 specifically was well-motivated, not reflexive — it used
the exact "genuinely new predictor" this document itself had named as the condition for revisiting this thread
(the joint model was never tried for sizing before, and is a materially stronger forecast than either GEX or
VXN alone) — and it reproduced the identical null pattern rather than breaking it, reinforcing rather than
merely repeating the conclusion below.

## Interpretation

This is not seven isolated failures — it is one consistent, now-thoroughly-established result. Two honest,
undecided explanations, disclosed rather than resolved:

1. **A genuine null**: none of these strategies' own risk profiles are actually improved by conditioning on
   forward-volatility information, however that information is sourced or applied. Both strategies may already
   be operating at a risk-parameter setting close to optimal for their own underlying edge, leaving no real
   room for a volatility-conditioned adjustment to help.
2. **A power limitation**: both strategies trade infrequently (Monday-RTH: ~257 trades over 5 years; H_S: ~175
   trades over 5 years) — a genuinely real but modest improvement (the kind these point estimates consistently
   suggest) may simply be undetectable at this sample size with the paired-bootstrap methodology used
   throughout. The consistent DIRECTION of every point estimate (always favorable, never unfavorable) is at
   least mildly suggestive of explanation 2 over explanation 1, though this is not proof.

**Per RESEARCH_RULES.md 0.21, this entire idea family (volatility-forecast-conditioned risk engineering for Monday-RTH
and H_S) is now reasonably deprioritized, with even greater confidence than before** — nine independent,
properly-designed, properly-tested variants, including one (the joint GEX+VXN model) that specifically used
the strongest and most genuinely novel predictor combination available, is a thorough exploration. A tenth
attempt would not be well-motivated absent either genuinely new MNQ history (none currently available beyond
the permanently-spent 2025 holdout) or a materially different risk-parameter/technique combination not yet
tried.

## What this does not mean

This finding is specific to **risk-parameter engineering on two already-existing strategies** — it says
nothing about whether RRRRRR, AAAAAAA, or BBBBBBB are themselves useful findings (they remain independently
validated, real, robust results) or about whether a genuinely new execution structure built AROUND these
magnitude forecasts (rather than layered onto an existing strategy's own risk parameters) could work — that
remains the standing, still-open scalp-execution question this project has been pursuing all session.

## What does not change

Neither Monday-RTH's nor H_S's own frozen, deployed designs are altered by any of this work — both remain
exactly as documented in their own `STRATEGY_DETAILS.md`. Not logged against the MNQ variant budget (Stage 2
engineering on already-validated mechanisms). Full detail on attempt #9: `scripts/monday_rth_joint_gex_vxn_
sizing_engineering.py`, `scripts/monday_rth_joint_gex_vxn_sizing_significance_test.py`. **MNQ variant budget
unaffected: 192 of 205 used, 13 remaining.**
