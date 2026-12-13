# Phase 5 — Hypothesis DDDDDD Pre-Registration: H_CCCCCC's Own Signal, With a Genuine Execution Design (Entry/Stop/Exit)

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 3 (validation) is run (RESEARCH_RULES.md 0.7/0.20). MNQ variant budget before this trial: 158
of 175 used, 17 remaining.

## 0. Why this trial, and why now

H_CCCCCC (prior-day RTH high/low touch predicts continuation, 30-minute forward horizon) is this project's
strongest raw-edge finding this session — SUPPORTED on both gates, with the validation-block effect LARGER
than dev's own. Per RESEARCH_RULES.md 0.2's own sequencing rule, this raw edge is now credible and licenses
signal/entry and execution-layer research. This mirrors the already-established H_AAAAAA/H_BBBBBB pattern
(execution-layer trials on H_ZZZZZ/H_XXXXX), applied here to a materially stronger, and — per a fresh, budget-
free characterization pass — a materially more SCALP-COMPATIBLE signal.

**Key facts from that characterization** (`scripts/characterize_cccccc_execution_design.py`, budget-free,
RESEARCH_RULES.md 0.14, on the full 2020-2024 sample), directly motivating this design:

- **The effect is captured almost immediately**, unlike every other candidate this session: mean aligned
  continuation move is already +32.35pt by +5 minutes, +33.6pt by +30 minutes (the already-validated
  horizon), growing only modestly further out to +37-39pt by 4-6 hours. This is the first candidate this
  session whose own edge does not require a session-length hold to realize a large fraction of its value —
  directly relevant to RESEARCH_RULES.md §0.25's own scalping-execution mandate.
- **Both level types (resistance-long, support-short) independently show this same fast-materializing
  pattern**, not one type driving it.
- **The Max Adverse Excursion (MAE) profile within the validated 30-minute horizon is dramatically tighter
  than every other candidate tested this session**: median MAE −14.00pt, mean −8.16pt (vs. H_ZZZZZ's own
  −55.62pt and H_XXXXX's own −72.25pt on their own respective full samples) — a materially different, more
  scalp-compatible risk profile.
- **Realistic cost-tier viability**: the gross effect (+32 to +39pt across every tested horizon) comfortably
  survives even MNQ's own HIGH-tier round-trip cost (2.0pt, RESEARCH_RULES.md 0.4) by a wide margin at every horizon
  checked.

**Stop and exit design, chosen for consistency, not by eyeballing this specific MAE table**: per RESEARCH_RULES.md
0.7's discipline against deriving an execution parameter from the very data it will be tested on, this trial
reuses the SAME 1.5×ATR(20) stop already used, unmodified, for H_AAAAAA and H_BBBBBB — even though the
characterization above suggests a materially tighter stop could work for this specific signal, choosing a new,
smaller stop distance now would itself be a form of overfitting (selecting the parameter after seeing this
exact hypothesis's own favorable MAE distribution). Likewise, the exit horizon reuses the EXACT 30-minute
window the raw edge was already pre-registered and validated at (H_CCCCCC's own frozen construction) — not a
new horizon chosen because the characterization shows the edge keeps growing further out. A head-to-head
comparison against a longer hold (e.g., to the RTH close) is named as a legitimate, distinct future trial,
not bundled into this one.

## 1. Mechanism (RESEARCH_RULES.md 0.6, inherited from H_CCCCCC unchanged)

Unchanged from H_CCCCCC's own already-validated mechanism (0.6): a concentration of resting STOP orders
clusters just beyond the prior trading day's own RTH high/low; triggering them mechanically fuels continuation
through the level rather than absorbing and reversing the approach. **Named loser**: a trader assuming
yesterday's high/low is a stable level that will cause a bounce, fading the first touch, when in fact the
concentration of resting stop orders just beyond it gets triggered and fuels further continuation.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Full log searched (`reports/variant_budget_log.jsonl`, 163 prior entries as of this writing). Genuinely
distinct from every prior trial: H_CCCCCC itself tested only a magnitude/direction t-test with no entry,
stop, or exit at all (the touch price itself served as the reference point for a forward-close measurement,
not a tradeable entry with risk management). No prior trial builds an actual executed-trade backtest on
H_CCCCCC's own signal. This is the THIRD execution-layer trial this session (after H_AAAAAA on H_ZZZZZ,
H_BBBBBB on H_XXXXX), applied here to a third, distinct, already-validated raw edge — not a re-specification
of either prior trial.

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31, validation block
  2024-01-01 → 2024-12-31 (genuinely blind, untouched until Gate 3) — identical to H_CCCCCC's own already-
  established split.
- **Base signal**: H_CCCCCC's own already-frozen construction, reused byte-for-byte (RESEARCH_RULES.md 0.11):
  `scripts/prior_day_high_low_reversion_evidence_gathering.py`'s `build_daily_levels`/`find_first_touches` —
  the first touch each session of the prior trading day's own RTH high (resistance) or low (support).
- **Entry**: at the touch price itself (the prior day's own high or low level, exactly as the level is
  defined) — a stop-order-style fill assumption, matching the raw edge's own already-validated reference
  point exactly.
- **Direction**: **LONG** on a resistance touch (betting on continuation upward through the prior day's own
  high); **SHORT** on a support touch (continuation downward through the prior day's own low) — matching
  H_CCCCCC's own corrected, already-validated predicted direction exactly.
- **Stop**: **1.5× ATR(20)** away from the entry price, in the adverse direction — identical ATR construction
  to H_AAAAAA's/H_BBBBBB's own `build_daily_atr` (RTH-session-bounded daily true range, rolling 20-day mean,
  shifted by one day, strictly causal). Reused directly, unmodified, per the consistency rationale in §0.
- **Exit**: if the stop is not hit first, exit **30 minutes** after the touch bar — the exact horizon
  H_CCCCCC's own raw edge was pre-registered and validated at, not a new number.
- **Signal density / sequential-construction check** (per the established JJJ/H47 lesson): H_CCCCCC's own
  qualifying subset is large (n≈1,009 dev-block touch events) but each trade closes within 30 minutes of its
  own entry, and multiple touch events on the SAME calendar day (at most 2 — one resistance, one support) do
  not overlap in direction or, typically, in time (the first touch of each level type only). A trade-level
  overlap check is performed directly in the implementation (skip a new touch if a still-open position from
  an earlier touch on the same day has not yet closed) rather than assumed away, given this signal's own
  higher density relative to prior candidates this session.
- **Statistical test**: `engine.features.significance.block_bootstrap_mean` (block_size=1, n_bootstrap=2000,
  seed=0) on the per-trade point return series, matching H_AAAAAA's and H_BBBBBB's own established convention.

## 4. Decision rule (frozen)

- **Predicted sign: POSITIVE** (continuation, matching H_CCCCCC's own already-validated predicted direction).
- **Materiality floor: 2.0 points** — identical to H_AAAAAA's and H_BBBBBB's own, RESEARCH_RULES.md 0.4's
  already-established HIGH-cost-tier round-trip figure for MNQ.
- **Gate 1 (dev block, 2020-2023)**: mean trade return `> 0` **AND** `p < 0.05` (block-bootstrap).
- **Gate 2 (dev block)**: mean trade return `> 2.0pt` (the materiality floor).
- **Gate 3 (validation block, 2024, genuinely blind — run ONLY if Gates 1 AND 2 both pass)**: mean trade
  return `> 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if Gates 1, 2, and 3 all pass.**

## 5. Variant budget

To be logged as `H_DDDDDD_cccccc_level_continuation_execution_mnq` once run. MNQ variant budget before this
trial: 158 of 175 used, 17 remaining.
