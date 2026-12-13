# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis R Pre-Registration: Monday-to-Tuesday Reversal ("Turnaround Tuesday")

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 18 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely distinct construction from Hypothesis Q, not a re-specification

Hypothesis Q tested the *unconditional* mean of Monday's own daily return against the mean of Tuesday-Friday
(NOT SUPPORTED — a noisy sign-flip). **This hypothesis tests a structurally different claim: the classic
"Turnaround Tuesday" reversal pattern** (Kathy Lien seed #85, `FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`
line 3592) — not whether Monday itself is unusual, but whether **Monday's own return predicts the immediately
following Tuesday's own return with a *reversal* (negative correlation) sign**: a down Monday tends to be
followed by an up Tuesday, and vice versa. This is a genuinely different statistical object (a lag-1
correlation between two specific consecutive weekdays) from Q's own simple two-group mean-difference test, and
does not reuse or reinterpret any of Q's own already-seen results (RESEARCH_RULES.md 0.7 — this hypothesis was
conceived and would have been designed identically whether Q had passed or failed).

**Mechanism**: per the original seed, a Monday selloff (itself sometimes attributed to weekend-news
accumulation, the same disclosed-uncertain mechanism as Hypothesis Q's own) is followed by profit-taking or
short-covering into Tuesday, producing a partial mean-reversion. **Disclosed honestly**: the seed's own source
material made this observation in an equity-index context specifically (Dow/S&P), not FX — tested fresh on
USD/JPY per RESEARCH_RULES.md 0.12's non-transfer principle.

**Named participant**: not a specific counterparty — a diffuse profit-taking/short-covering mechanism following
an initial directional move, an explicit, disclosed departure from this track's usual "name the loser"
standard, consistent with how the Monday-effect family's own prior two hypotheses were already handled.

**Sign, stated in advance**: **negative correlation** — Monday's own daily return and the immediately following
Tuesday's own daily return are negatively correlated (large in magnitude in one direction on Monday predicts a
partial reversal on Tuesday).

## 2. Construction — frozen

For each week in the sample, take Monday's own daily return `monday_ret` (`ln(close[Mon]) − ln(close[Mon-1])`)
and the immediately following Tuesday's own daily return `tuesday_ret` (`ln(close[Tue]) − ln(close[Mon])`),
paired by **positional adjacency in the daily-resampled trading-day series** (i.e., the row immediately
following a Monday row that is itself classified as Tuesday by day-of-week — this correctly and automatically
skips any week where a Monday or Tuesday holiday breaks the adjacency, without needing an explicit holiday
calendar). Weeks where the row immediately following a Monday is not a Tuesday (e.g., a Monday holiday shifted
the week's first trading day) are excluded from the pair set.

**Statistical tool**: `block_bootstrap_correlation` (Pearson correlation between the paired `monday_ret` and
`tuesday_ret` series), `block_size=5` (consistent with this track's own established default).

## 3. Sample period and split — identical to prior USD/JPY calendar hypotheses (0.19 consistency)

Dev 2008-01-01 to 2021-12-31, validation 2022-01-01 to 2024-12-31, holdout 2025-present reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_correlation`, α=0.05, one-tailed negative (r < 0). Gate 2 (validation
block): same construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy; given the weaker a priori
  mechanism certainty and equity-context source disclosed in §1, would warrant the same explicit
  "statistically real but less mechanism-grounded" framing this track already applies to comparable calendar
  findings).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_R_turnaround_tuesday_reversal"`, phase 5, trial 18 of the declared 40. Logged via
`engine/fxgold_usdjpy_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No single
specific named participant is asserted with certainty (§1). No claim that the source corpus's own equity-
specific Turnaround Tuesday observation transfers directly to USD/JPY (RESEARCH_RULES.md 0.12) — tested fresh. No
claim about Hypothesis Q's own (already NOT SUPPORTED) unconditional Monday-mean result — this is a
structurally distinct claim about lag-1 reversal, not Monday's own unconditional level.
