# Phase 5 — Hypothesis AAAAAA Pre-Registration: H_ZZZZZ's Own Signal, Magnitude-Filtered, With a Genuine Execution Design (Entry/Stop/Exit)

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 3 (validation) is run (RESEARCH_RULES.md 0.7/0.20). This is the first trial under the newly
raised 175-trial MNQ ceiling (RESEARCH_RULES.md v17.342) — MNQ variant budget before this trial: 155 of 175 used, 20
remaining.

## 0. Why this trial, and why now (owner's own explicit standing instruction)

The owner directed, verbatim: "ZZZZZ should be our first priority when we have authorization for a fresh
formal trial, especially the magnitude-filtered subset because the strongest signals showed +34.63pt at
64.4% wins while the smallest tercile had no edge... For every future step, stay rigorous: no declaring an
edge from characterization alone. We need entry, stop, target, time limit, costs, validation, and ultimately
a genuinely intraday-closeable strategy."

Two full rounds of budget-free characterization (RESEARCH_RULES.md v17.340, v17.341;
`reports/PHASE6_DIRECTIONAL_CANDIDATES_COMPREHENSIVE_CHARACTERIZATION.md`,
`reports/PHASE6_ZZZZZ_EXECUTION_DESIGN_CHARACTERIZATION.md`) preceded this trial and directly motivate every
construction choice below — this is not a guessed design. Key facts established (all on already-published,
already-closed H_ZZZZZ dev-block-derived material, not the validation block):

- H_ZZZZZ's own top-magnitude tercile shows mean final outcome ≈+33-34pt vs. the full sample's ≈+15pt — the
  magnitude filter roughly doubles the raw edge's own size.
- The event-day-proximity angle was investigated and found NOT well-motivated as a filter (corrected result:
  near-event days perform slightly *better*, not worse, once the bug in the first characterization pass was
  fixed) — dropped, not incorporated here.
- The top tercile's own Max Adverse Excursion (MAE) profile is essentially UNCHANGED from the full sample
  (median MAE ≈−54pt vs. ≈−56pt) — the magnitude filter grows the edge's size but does nothing for its own
  intraday drawdown risk. A tight (10-25pt) stop would trigger on 68-79% of qualifying days, before the
  eventual favorable resolution — a tight stop is therefore explicitly NOT used here (0.1's "never tighten a
  stop to fit a target" principle, applied at the execution-design stage).
- Time structure: the edge does not clearly plateau before the RTH close — a separate fixed profit target
  would risk cutting the trade off early; exiting at the close is the more defensible default.

## 1. Mechanism (RESEARCH_RULES.md 0.6, inherited from H_ZZZZZ, extended to the execution layer)

Unchanged from H_ZZZZZ's own mechanism (0.6): a large early (overnight-gap-plus-opening) directional move on
genuinely THIN relative volume reflects committed directional capital that has not yet attracted broad
participation, leaving room for later-arriving participants to extend the move. **This trial adds one further,
mechanism-consistent refinement, not a new mechanism**: among ZZZZZ's own qualifying (low-volume) population,
a LARGER early move is a stronger signal of genuine informational content (more decisive commitment) than a
smaller one — directly consistent with, and now converted into a testable execution filter from, the already-
established finding that signal magnitude is a real, significant discriminator of ZZZZZ's own reliability
(r=+0.109, p=0.0066, Part 4 of the Round-1 characterization). **Named loser**: a participant treating every
qualifying (thin-volume) early move identically regardless of its own magnitude, missing that a decisively
large move on thin volume carries more informational weight than a marginal one.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Full log searched (`reports/variant_budget_log.jsonl`, 160 prior entries as of this writing). Genuinely
distinct from every prior trial: (a) H_ZZZZZ itself tested only the unconditioned low-volume subset (no
magnitude restriction) via a pure correlation test, with no entry/stop/exit at all; (b) no prior trial in this
project applies a magnitude-tercile restriction to H_ZZZZZ's own predictor; (c) no prior trial builds an
actual executed-trade backtest (entry price, ATR-scaled stop, timed exit) on any member of the
UUUUU/YYYYY/ZZZZZ family — every trial in that family to date has been a raw-edge correlation test only
(RESEARCH_RULES.md 0.2's own EDGE-before-SIGNAL/ENTRY-before-EXECUTION sequencing: this is the first EXECUTION-layer
trial in this specific line, following the already-established raw edge). This is a genuinely new hypothesis
variant (RESEARCH_RULES.md 0.19 — a materially different construction, not a re-specification of H_ZZZZZ, which
remains untouched and independently closed).

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31, validation block
  2024-01-01 → 2024-12-31 (genuinely blind, untouched until Gate 3).
- **Base signal population**: H_ZZZZZ's own already-frozen construction, reused byte-for-byte (RESEARCH_RULES.md
  0.11): `total_early_move = overnight_gap + opening_move` (H_YYYYY's own implementation), restricted to days
  where the opening-window's own relative volume ratio (`causal_rolling_ratio`, `ROLLING_WINDOW=20`, H_UUUUU's
  own implementation) is below H_ZZZZZ's own **already-frozen** dev-block-derived median threshold (this
  threshold is NOT re-derived here — it is read directly from H_ZZZZZ's own already-closed, already-published
  result, since re-deriving it from a different sample window would itself be a change to an already-frozen
  quantity).
- **Magnitude filter (the new element in this trial)**: within that low-volume-filtered population, restrict
  further to the **top tercile of `|total_early_move|`**, computed **separately, from the DEV BLOCK'S OWN
  low-volume-filtered subset only**, and **frozen** — applied unchanged to the validation block's own
  low-volume-filtered subset (matching the exact convention already used for H_WWW→H_XXX's own stop-width
  isolation and H_KKKKK's own magnitude-conditioned construction: a threshold derived once, from dev data
  only, never re-derived from validation's own distribution).
- **Entry**: at the 10:00 ET bar's own open price (the same window-start convention already used throughout
  the UUUUU/YYYYY/ZZZZZ family), in the direction of `sign(total_early_move)`.
- **Stop**: **1.5× ATR(20)** away from the entry price, in the adverse direction — ATR(20) computed on
  RTH-session-bounded daily true range (high−low, |high−prior close|, |low−prior close|, max of the three),
  rolling 20-day mean, shifted by one day so the value used at any day's own 10:00 entry is strictly causal
  (known before that day's own open). This is this project's own already-established, repeatedly-reused
  convention (H_WWW→H_XXX, H_IIII, H_KKKKK, H_PPPP, H_GGGGG all use identically 1.5×ATR(20)) — reused directly,
  **not** fit to this specific hypothesis's own MAE table, per RESEARCH_RULES.md 0.7's discipline against deriving an
  execution parameter from the very data it will be tested on.
- **Exit**: if the stop is not hit first, exit at the RTH close (16:00 ET) of the SAME trading day. No separate
  fixed profit target (per the time-structure characterization finding that the edge does not clearly plateau
  before the close — a fixed target would risk cutting the trade off before its own resolution). Same-day
  only, satisfying RESEARCH_RULES.md 0.23's closeout requirement; explicitly disclosed, per 0.25 point 4, that this is
  a session-length hold (up to ~6 hours), not a short scalp — an honest characterization, not a deployment
  claim, of the tension already flagged in the Round-2 characterization report between this signal's own
  natural behavior and 0.25's scalping-speed execution mandate.
- **Signal density / sequential-construction check (per the established JJJ/H47 lesson — verify before
  trusting pooled P&L)**: this signal fires on at most one day roughly every 2-3 weeks within the qualifying
  subset (H_ZZZZZ's own top-tercile population is n≈205-207 out of a ~1,000-trading-day sample) — structurally
  incapable of producing overlapping positions, since each trade opens and closes within a single trading day
  and the next qualifying day cannot occur until at least the following session. No pooling-vs-sequential
  ambiguity exists here; trade-level returns are summed directly.
- **Statistical test**: `engine.features.significance.block_bootstrap_mean` (block_size=1, n_bootstrap=2000,
  seed=0) on the per-trade point return series, matching H_XXX's own established convention exactly.

## 4. Decision rule (frozen)

- **Predicted sign: POSITIVE** (continuation, matching H_ZZZZZ's own predicted direction).
- **Materiality floor: 2.0 points** — RESEARCH_RULES.md 0.4's own already-established HIGH-cost-tier round-trip figure
  for MNQ, used directly as the minimum bar for economic materiality (a principled, already-established
  number, not chosen after seeing this trial's own result).
- **Gate 1 (dev block, 2020-2023)**: mean trade return `> 0` **AND** `p < 0.05` (block-bootstrap).
- **Gate 2 (dev block)**: mean trade return `> 2.0pt` (the materiality floor).
- **Gate 3 (validation block, 2024, genuinely blind — run ONLY if Gates 1 AND 2 both pass)**: apply the exact
  frozen dev-derived magnitude-tercile threshold (and H_ZZZZZ's own already-frozen volume-ratio threshold) to
  the validation block; within the resulting subset, mean trade return `> 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if Gates 1, 2, and 3 all pass.**

## 5. Variant budget

To be logged as `H_AAAAAA_zzzzz_magnitude_filtered_execution_mnq` once run. MNQ variant budget before this
trial: 155 of 175 used, 20 remaining.
