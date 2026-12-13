# Phase 5 Pre-Registration — Hypothesis EEEEEEE: RTH-Only Day-to-Day Return Autocorrelation (Mean Reversion)

**Status: FROZEN before the validation block is touched (RESEARCH_RULES.md 0.20).** Sourced per the owner's own explicit
direction ("read research papers, academic papers... all angles") — motivated by real, peer-reviewed academic
literature on the distinct behavior of intraday vs. overnight index returns, and by an already-disclosed
Discovery-phase observation from this project's own prior work that this exact construction has never been
formally tested as its own hypothesis.

## 1. Candidate and novelty check

**Academic source**: Lou, Polk & Skouras (2019), "A Tug of War: Overnight versus Intraday Expected Returns,"
*Journal of Financial Economics* — documents that aggregate equity-index returns realized during the regular
trading session (RTH) behave systematically differently from returns realized overnight, a well-cited finding
in the intraday/overnight return-decomposition literature (also see Della Corte & Kosowski's "Overnight-
Intraday Reversal Everywhere" and the NY Fed's "The Overnight Drift" — both already cited once in this
project's own `CONDITIONAL_OVERNIGHT_REVERSAL_EVIDENCE_GATHERING.md`, which tested a *different* claim: does
today's *overnight* return predict today's *same-day intraday* return — found no support, r=+0.050, p=0.110,
wrong-signed relative to a reversion prediction). **This hypothesis tests a structurally distinct question**:
does *yesterday's own RTH-only return* predict *today's own RTH-only return* — a pure one-day-lagged
autocorrelation of the intraday component specifically, never mixing in an overnight leg on either side.

**Novelty, explicitly disclosed and confirmed via direct source-document search**: `reports/PHASE5_HYPOTHESIS_
WWWWW_PREREGISTRATION.md` §2 states this exact construction directly: *"the raw AR(1) daily-return
autocorrelation itself (yesterday's own `rth_move` → today's own `rth_move`, unconditioned, never itself
formally pre-registered as its own hypothesis in this project's 155-trial history) shows r=−0.0645, p=0.0387 —
a real but WEAKER pattern than WWWWW's own r=−0.0897, p=0.0039."* WWWWW went on to show, via a joint
regression, that its own VWAP-relative predictor (`prior_close_vs_vwap`) **dominates and subsumes** this
simpler AR(1) pattern — but WWWWW itself was ultimately **NOT SUPPORTED** (decisive validation-block reversal,
r=+0.0818 wrong-signed). Whether the simpler, dominated AR(1) pattern *independently* clears validation on its
own terms — a genuinely distinct, never-before-asked question — has never been tested. This is a legitimate,
new hypothesis (RESEARCH_RULES.md 0.19), not a re-specification of WWWWW (RESEARCH_RULES.md 0.7/0.22): WWWWW's own frozen
disposition is untouched, and this trial is not chasing WWWWW's own failed result with a simplified variant —
it is independently testing a distinct predictor that was disclosed, but never itself formally gated, over a
month before this trial in this project's own written record.

**Mechanism and named loser (RESEARCH_RULES.md 0.6)**: day-to-day mean reversion in aggregate RTH index returns is
consistent with short-term liquidity-provision/inventory-cycle dynamics — a dealer or market-maker who absorbs
a one-sided directional flow during one session has a structural incentive to partially unwind that inventory
position over the following session(s), mechanically producing a modest reversal in the aggregate net RTH
return; alternatively, "fast money" momentum traders extending the prior day's own move into the next
session's early trading, followed by a fade once that flow is exhausted. **Named loser**: a trader who assumes
yesterday's own net intraday directional move signals genuine, persistent buying or selling pressure likely to
continue today, when in fact a modest, real reversion tendency exists in the aggregate. This is also directly
consistent with, not contradicting, this project's own already-repeatedly-confirmed finding that short-horizon
MNQ price dynamics tend toward reversal rather than continuation (Hypotheses VVV, YYY, CCCC, all closed with a
reversal-after-momentum pattern) — this hypothesis tests whether that same reversal-dominant character extends
to the coarser, one-full-trading-day lag as well.

## 2. Construction (frozen)

- **Data**: MNQ 1-minute continuous front-month RTH bars (09:30–16:00 ET). Reuses `build_rth_bars`
  (`scripts/phase5_hypothesis_sss_1min_volatility_expansion.py`) and `build_daily_close_vs_vwap`
  (`scripts/prior_day_vwap_close_direction_evidence_gathering.py`, which already computes `rth_move` per day
  as part of its own construction) verbatim — RESEARCH_RULES.md 0.11, no new data or feature-engineering code needed.
- **Predictor**: `prior_rth_move` — yesterday's own RTH close minus RTH open, lagged exactly one trading day
  (known well before today's own RTH open — no lookahead).
- **Target**: `rth_move` — today's own RTH close minus RTH open.
- **Test**: `block_bootstrap_correlation` (block_size=5, this project's own standard tool for a daily-cadence,
  potentially mildly autocorrelated sequential series — a materially more conservative choice than the raw
  `scipy.stats.pearsonr` WWWWW itself used for the identical underlying quantity).
- **Predicted sign**: NEGATIVE (mean reversion), matching the already-disclosed Discovery-phase dev-block
  observation and this project's own broader established reversal-dominant pattern.
- **Development block**: 2020-01-01 to 2023-12-31 (MNQ's standard dev window). The dev-block result is already
  known from WWWWW's own written disclosure (r=−0.0645, p=0.0387 via plain Pearson correlation) — reported
  here fresh via the project's own standard block-bootstrap tool for methodological consistency with every
  other hypothesis in this family, per RESEARCH_RULES.md 0.20's explicit allowance for Discovery-phase pre-observation.
- **Validation block**: 2024-01-01 to 2024-12-31, genuinely blind — never computed for this exact construction
  before this trial.

## 3. Decision rule (frozen)

- **Gate 1 (dev)**: PASS iff correctly signed (negative) AND p < 0.05, via `block_bootstrap_correlation`.
- **Gate 2 (validation, reached only if Gate 1 passes)**: PASS iff correctly signed (negative) AND p < 0.05.
- **Overall SUPPORTED** iff both gates pass. No threshold, lag structure, or block size may be adjusted after
  seeing any result (RESEARCH_RULES.md 0.7/0.20).

## 4. What this does and does not affect

Does not reopen or touch WWWWW's own frozen NOT SUPPORTED disposition, nor H_NN's, nor the
`CONDITIONAL_OVERNIGHT_REVERSAL_EVIDENCE_GATHERING.md` finding — three structurally distinct predictors on
three distinct evidentiary questions (RESEARCH_RULES.md 0.7/0.22). If SUPPORTED, this would be a raw EDGE-layer finding
only (RESEARCH_RULES.md 0.2) — a genuinely new, directly actionable daily-cadence directional signal, distinct in kind
from every already-validated magnitude forecast (GEX, VXN) and from TTTTTT's own already-closed multi-day
insider-flow signal, licensing but not performing signal/entry and execution-layer research in this same trial.
Logged against the newly-raised 205-trial MNQ variant-budget ceiling (185 of 205 used before this trial).
