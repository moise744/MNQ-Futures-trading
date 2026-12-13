# Phase 5 — Hypothesis BBBBBB Pre-Registration: H_XXXXX's Own Signal, With a Genuine Execution Design (Entry/Stop/Exit)

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 3 (validation) is run (RESEARCH_RULES.md 0.7/0.20). MNQ variant budget before this trial: 156
of 175 used, 19 remaining.

## 0. Why this trial, and why now (owner's own explicit standing instruction)

The owner directed, verbatim: "Keep XXXXX as the genuinely independent alternative — don't discard it just
because it is less frequent... For every future step, stay rigorous: no declaring an edge from
characterization alone. We need entry, stop, target, time limit, costs, validation." H_XXXXX (streak-length-
exhaustion reversal, ≥3-day streak) is this project's own only confirmed-independent directional signal — its
own predictor correlates with H_UUUUU's/H_YYYYY's/H_ZZZZZ's own predictor at essentially the chance rate
(r=−0.009, p=0.75), unlike those three, which are the same signal under three names (r=+0.988/+1.000).
H_XXXXX's own raw correlation test was already closed NOT SUPPORTED (a genuine near-miss, correctly signed
both dev and validation, p=0.056 dev / p=0.459 validation) — this trial, mirroring H_AAAAAA's own approach
one step earlier in this session, moves XXXXX from a raw correlation test to a genuine executed-trade design,
informed by a fresh, dedicated MAE characterization run specifically for this purpose
(`scripts/characterize_xxxxx_mae_execution.py`, budget-free, RESEARCH_RULES.md 0.14).

**Key facts established by that characterization, directly motivating every construction choice below**:
- XXXXX's own reversal trade starts genuinely underwater — mean aligned move reaches its own worst point
  around −2.72pt at +30 minutes, not recovering to positive territory until roughly +90 minutes.
- XXXXX's own Max Adverse Excursion (MAE) profile is even wider than H_ZZZZZ's own: median MAE −72.25pt, mean
  MAE −96.14pt (vs. ZZZZZ's own −55.62pt/−80.01pt on the full sample). A tight (5-25pt) stop would trigger on
  81-93% of qualifying days — even less workable than ZZZZZ's own already-established tight-stop problem.
- The edge does not clearly plateau before the RTH close (final mean aligned move +18.10pt at +390 minutes,
  the last checkpoint measured, itself the full next trading day).

## 1. Mechanism (RESEARCH_RULES.md 0.6, inherited from H_XXXXX unchanged)

Unchanged from H_XXXXX's own already-closed mechanism (0.6): a directional move sustained for several
consecutive days progressively depletes the pool of fresh, uncommitted participants willing to extend it
further, while the pool of still-uncommitted counter-trend capital available to reverse the move grows
correspondingly larger. **Named loser**: a trend-following participant entering on the Nth consecutive day of
an already-extended run, extrapolating persistence from a streak statistically closer to its own exhaustion
point than a fresh first-day move.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Full log searched (`reports/variant_budget_log.jsonl`, 161 prior entries as of this writing). Genuinely
distinct from every prior trial: H_XXXXX itself tested only a pure correlation/mean test with no entry, stop,
or exit at all. No prior trial builds an actual executed-trade backtest on H_XXXXX's own signal. This mirrors
H_AAAAAA's own already-established execution-layer-trial pattern (RESEARCH_RULES.md 0.2's EDGE-before-SIGNAL/ENTRY-
before-EXECUTION sequencing), applied here to a different, genuinely independent base signal — not a
re-specification of H_AAAAAA, which remains untouched and independently closed.

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31, validation block
  2024-01-01 → 2024-12-31 (genuinely blind, untouched until Gate 3) — identical to H_XXXXX's own already-
  established split.
- **Base signal**: H_XXXXX's own already-frozen construction, reused byte-for-byte (RESEARCH_RULES.md 0.11):
  `scripts/streak_length_reversal_evidence_gathering.py`'s `build_daily_moves`/`build_streak_panel`, restricted
  to `prior_streak_len >= 3` (`STREAK_THRESHOLD`, matching H_XXXXX's own frozen value exactly — not re-derived
  or adjusted here).
- **Entry**: at the qualifying day's own RTH open (09:30 ET) — the day immediately following the ≥3-day
  streak, exactly as H_XXXXX's own `date` field already represents (fully causal: the streak is entirely known
  before this day's own open) — in the **reversal** direction, `-prior_streak_sign`.
- **Stop**: **1.5× ATR(20)** away from the entry price, in the adverse direction — identical ATR construction
  to H_AAAAAA's own `build_daily_atr` (RTH-session-bounded daily true range, rolling 20-day mean, shifted by
  one day so the value is strictly causal). Reused directly from this project's own already-established,
  repeatedly-reused convention (H_WWW→H_XXX, H_IIII, H_KKKKK, H_PPPP, H_GGGGG, H_AAAAAA all use identically
  1.5×ATR(20)) — **not** fit to this specific hypothesis's own just-computed MAE table, per RESEARCH_RULES.md 0.7's
  discipline against deriving an execution parameter from the very data it will be tested on.
- **Exit**: if the stop is not hit first, exit at the RTH close (16:00 ET) of the SAME trading day (the day
  after the streak). No separate fixed profit target (per the time-structure characterization finding that the
  edge does not clearly plateau before the close). Same-day only, satisfying RESEARCH_RULES.md 0.23's closeout
  requirement — again explicitly disclosed, per 0.25 point 4, as a session-length hold rather than a fast
  scalp, the same honest tension already flagged for H_AAAAAA.
- **Signal density / sequential-construction check** (per the established JJJ/H47 lesson): H_XXXXX's own
  qualifying subset is n≈300 out of ~1,250 total trading days in the full 2020-2024 sample (roughly one
  qualifying day in four) — structurally incapable of producing overlapping positions, since each trade opens
  and closes within a single trading day. No pooling-vs-sequential ambiguity exists.
- **Statistical test**: `engine.features.significance.block_bootstrap_mean` (block_size=1, n_bootstrap=2000,
  seed=0) on the per-trade point return series, matching H_AAAAAA's own and H_XXX's own established
  convention exactly.

## 4. Decision rule (frozen)

- **Predicted sign: POSITIVE** (the reversal trade, betting against the streak, is expected to be profitable
  on average — matching H_XXXXX's own predicted direction for `-aligned_move`).
- **Materiality floor: 2.0 points** — identical to H_AAAAAA's own, RESEARCH_RULES.md 0.4's already-established
  HIGH-cost-tier round-trip figure for MNQ.
- **Gate 1 (dev block, 2020-2023)**: mean trade return `> 0` **AND** `p < 0.05` (block-bootstrap).
- **Gate 2 (dev block)**: mean trade return `> 2.0pt` (the materiality floor).
- **Gate 3 (validation block, 2024, genuinely blind — run ONLY if Gates 1 AND 2 both pass)**: mean trade
  return `> 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if Gates 1, 2, and 3 all pass.**

## 5. Variant budget

To be logged as `H_BBBBBB_xxxxx_streak_reversal_execution_mnq` once run. MNQ variant budget before this
trial: 156 of 175 used, 19 remaining.
