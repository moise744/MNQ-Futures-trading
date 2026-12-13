# Phase 5 — Hypothesis HHHHHH Pre-Registration: H_GGGGGG's Own Confirmed-Touch Signal, With a Genuine Execution Design

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 3 (validation) is run (RESEARCH_RULES.md 0.7/0.20). MNQ variant budget before this trial: 162
of 175 used, 13 remaining.

## 0. Why this trial, and why now

H_GGGGGG (H_CCCCCC's own signal, filtered to confirmed touches — the touch bar's own close ends up beyond the
level) is the strongest raw edge this project's entire MNQ Scalping Edge Discovery sub-direction has
produced: dev mean=+42.75pt (p=0.0000), validation mean=+55.64pt (p=0.0000), both substantially larger than
H_CCCCCC's own unconditioned edge. This trial converts that stronger raw edge into a genuine executed trade,
mirroring the already-established H_CCCCCC→H_DDDDDD/H_EEEEEE/H_FFFFFF execution-layer pattern.

**Execution parameters, deliberately reused rather than re-derived**: this trial uses the EXACT SAME
entry/stop/hold design already validated three times on the unconditioned signal — entry at the touch price,
**0.5×ATR(20)** stop (H_EEEEEE's/H_FFFFFF's own already-twice-confirmed multiple, not H_DDDDDD's wider 1.5×),
and a **10-minute hold** (H_FFFFFF's own already-confirmed shorter horizon, not the original 30-minute one).
Per RESEARCH_RULES.md 0.7's discipline against deriving a parameter from the very data being tested, no new stop or
hold value is chosen for this specific, stronger signal — reusing the already-independently-validated
"tightest and shortest" design that already cleared both gates twice on the weaker, unconditioned signal is
the more defensible choice than re-tuning parameters now that a materially larger raw edge has been found
(which would risk the appearance of picking parameters to flatter this specific result).

## 1. Mechanism (RESEARCH_RULES.md 0.6, inherited from H_CCCCCC/H_GGGGGG unchanged)

Unchanged (0.6, refined by H_GGGGGG): resting STOP orders cluster just beyond the prior trading day's own RTH
high/low; triggering them mechanically fuels continuation — but only once the SAME bar's own close confirms
the break actually occurred, rather than an intrabar pierce that fails to hold. This trial tests whether that
already-validated, stronger raw edge remains net profitable once a genuine, tight, short-hold execution
design is applied.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Full log searched (`reports/variant_budget_log.jsonl`, 167 prior entries). Genuinely distinct from every prior
trial: H_GGGGGG itself tested only a magnitude/direction t-test with no entry, stop, or exit at all.
H_DDDDDD/H_EEEEEE/H_FFFFFF each executed the UNCONDITIONED H_CCCCCC signal, never the confirmed-touch-filtered
population. This is a legitimate new hypothesis variant (RESEARCH_RULES.md 0.19 — a different underlying signal
population, combined with an already-established execution design), not a re-specification of any prior
trial, all of which remain untouched and independently closed.

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31, validation block
  2024-01-01 → 2024-12-31 (genuinely blind, untouched until Gate 3).
- **Base signal**: H_GGGGGG's own already-frozen construction, reused byte-for-byte (RESEARCH_RULES.md 0.11): first
  touch each session of the prior trading day's own RTH high/low, restricted to confirmed touches
  (`overshoot > 0` — the touch bar's own close ends up beyond the level, in the continuation direction).
- **Entry**: at the touch price itself. **Direction**: LONG on a resistance touch, SHORT on a support touch.
- **Stop**: **0.5× ATR(20)** — reused unchanged from H_EEEEEE/H_FFFFFF.
- **Exit**: **10 minutes** after the touch bar (H_FFFFFF's own already-confirmed horizon), or the stop,
  whichever comes first.
- **Same-day overlap-skip logic**: unchanged, reused verbatim from H_DDDDDD's/H_EEEEEE's/H_FFFFFF's own
  `build_trades` implementation (a still-open earlier trade blocks a new one that trading day).
- **Statistical test**: `block_bootstrap_mean` (block_size=1, n_bootstrap=2000, seed=0) — unchanged.

## 4. Decision rule (frozen)

- **Predicted sign: POSITIVE** — unchanged. **Materiality floor: 2.0 points** — unchanged, RESEARCH_RULES.md 0.4's
  own already-established HIGH-cost-tier round-trip figure.
- **Gate 1 (dev block)**: mean trade return `> 0` **AND** `p < 0.05`.
- **Gate 2 (dev block)**: mean trade return `> 2.0pt`.
- **Gate 3 (validation block, genuinely blind — run ONLY if Gates 1 AND 2 both pass)**: mean trade return
  `> 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if Gates 1, 2, and 3 all pass.**

## 5. Variant budget

To be logged as `H_HHHHHH_gggggg_confirmed_execution_mnq` once run. MNQ variant budget before this trial: 162
of 175 used, 13 remaining.
