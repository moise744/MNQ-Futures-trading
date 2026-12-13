# Phase 5 — Hypothesis IIIIII Pre-Registration: H_CCCCCC's Own Signal, Restricted to the TOP TERCILE of Overshoot Magnitude, With a Genuine Execution Design

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 3 (validation) is run (RESEARCH_RULES.md 0.7/0.20). MNQ variant budget before this trial: 163
of 175 used, 12 remaining.

## 0. Why this trial, and why now

H_GGGGGG's own already-published characterization (`scripts/characterize_cccccc_overshoot_magnitude.py`)
found a tercile split materially stronger than the simple binary `overshoot > 0` split that H_GGGGGG/H_HHHHHH
already formalized: the **top tercile alone** of overshoot magnitude averages **+91.92pt at an 85.0% win
rate (p=0.0000)** on the full 2020-2024 sample — versus the binary split's own already-validated +45.45pt
(full-sample, unconditioned by year). A **dev-block-only** tercile check confirmed the identical pattern
(large tercile: +84.58pt, p=0.0000; small/medium: no real edge), ruling out a full-sample-only artifact —
this is genuinely "already examined during Discovery" per RESEARCH_RULES.md 0.20's explicit allowance, exactly the
same basis H_GGGGGG's own Gate 1 already relied on.

**This trial goes directly to a genuine executed-trade design**, combining the tercile filter with
H_FFFFFF's own already-twice-independently-validated stop/hold design (0.5×ATR(20), 10-minute hold) —
mirroring H_HHHHHH's own precedent of applying that same already-proven execution design to a newly-
characterized, stronger signal population rather than re-deriving new parameters. This is a legitimate
combination (RESEARCH_RULES.md 0.19 — a new, more restrictive filter, combined with an already-independently-
validated execution design, applied for a THIRD time without modification), not a re-specification of
H_CCCCCC, H_GGGGGG, or H_HHHHHH, all of which remain untouched and independently closed.

## 1. Mechanism (RESEARCH_RULES.md 0.6, a further refinement of H_CCCCCC's/H_GGGGGG's own)

A further sharpening of H_GGGGGG's own already-validated refinement (0.6): among confirmed touches (the
touch bar's own close ends up beyond the level), a LARGER overshoot reflects a more decisive, higher-
conviction break — a bar closing only marginally beyond the level may still represent a contested,
low-conviction test of the resting stop-order concentration, while a bar closing substantially beyond it
signals that concentration has been overwhelmed outright. **Named loser**: a trader treating every confirmed
touch identically regardless of how decisively the touch bar's own close cleared the level, missing that a
narrow, marginal confirmation carries materially less informational weight than a decisive one.

## 2. Novelty check (RESEARCH_RULES.md 0.22)

Full log searched (`reports/variant_budget_log.jsonl`, 168 prior entries). Genuinely distinct from every
prior trial: H_GGGGGG/H_HHHHHH both used the simple binary `overshoot > 0` threshold; neither tested a
magnitude-tercile restriction. This is a legitimate new hypothesis variant (RESEARCH_RULES.md 0.19 — a materially
more restrictive filter, not a parameter tweak), not a re-specification of any prior trial.

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31 (already examined
  during Discovery, per RESEARCH_RULES.md 0.20's explicit allowance), validation block 2024-01-01 → 2024-12-31
  (genuinely blind, untouched until Gate 3).
- **Base signal**: H_CCCCCC's own frozen construction — first touch each session of the prior trading day's
  own RTH high (resistance) or low (support).
- **Magnitude filter (the new element)**: `overshoot = direction × (touch_bar_close − touch_price)`,
  identical definition to H_GGGGGG's own. Restrict to the **top tercile** of `overshoot`, with the tercile
  boundary computed from **DEV-BLOCK-ONLY** data (among ALL touch events, confirmed or not, in the dev block)
  and **frozen** — applied unchanged to the validation block (matching the already-established
  WWW/XXX/KKK/AAAAAA precedent: a threshold derived once, from dev data only, never re-derived from
  validation's own distribution).
- **Entry**: at the touch price itself. **Direction**: LONG on a resistance touch, SHORT on a support touch.
- **Stop**: **0.5× ATR(20)** — reused unchanged from H_EEEEEE/H_FFFFFF/H_HHHHHH.
- **Exit**: **10 minutes** after the touch bar (H_FFFFFF's/H_HHHHHH's own already-confirmed horizon), or the
  stop, whichever comes first.
- **Same-day overlap-skip logic**: unchanged, reused verbatim.
- **Statistical test**: `block_bootstrap_mean` (block_size=1, n_bootstrap=2000, seed=0) — unchanged.

## 4. Decision rule (frozen)

- **Predicted sign: POSITIVE** — unchanged. **Materiality floor: 2.0 points** — unchanged.
- **Gate 1 (dev block)**: mean trade return `> 0` **AND** `p < 0.05`.
- **Gate 2 (dev block)**: mean trade return `> 2.0pt`.
- **Gate 3 (validation block, genuinely blind — run ONLY if Gates 1 AND 2 both pass)**: apply the exact
  frozen dev-derived tercile threshold to the validation block; within the resulting subset, mean trade
  return `> 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if Gates 1, 2, and 3 all pass.**

## 5. Variant budget

To be logged as `H_IIIIII_cccccc_top_tercile_overshoot_execution_mnq` once run. MNQ variant budget before
this trial: 163 of 175 used, 12 remaining.
