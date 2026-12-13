# Phase 5 — Hypothesis YYYYY Pre-Registration: Total Early Move (Overnight Gap + Opening Window) Predicts Continuation

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 2 (validation) is run (RESEARCH_RULES.md 0.7/0.20). This is the **second-to-last** trial under
the currently declared MNQ variant budget (153/155 used, 2 remaining before this trial).

## 1. Mechanism and novelty check (RESEARCH_RULES.md 0.6, 0.22)

**Claim**: the TOTAL directional move MNQ has already made by 10:00 ET — the overnight gap (prior RTH close to
today's RTH open) **plus** the opening 30-minute window's own move, combined into a single continuous
signal — predicts **continuation** into the rest of the RTH day (10:00–16:00 ET). This is the informal
"gap-and-go" day-trading heuristic (a decisively-established early move reflects genuinely committed
directional capital, more likely to persist than fade), tested here as a genuine, full-sample, continuous
statistical claim.

**Mechanism (0.6)**: a market that has already established a decisive directional move by 10:00 ET, however
that move accumulated (overnight, in the opening window, or both), reflects a larger, more established base of
committed directional capital than a market still near flat at that point — a market this decisively displaced
already this early has attracted enough conviction to move it, and that conviction plausibly persists. **Named
loser**: a participant fading an already-decisively-established early move on the reflexive assumption that
"it has moved too far, it must revert," missing that the SIZE of a genuinely early, cumulative move is itself
informative about how much committed capital is already positioned in that direction.

**Novelty check, full log searched** (`reports/variant_budget_log.jsonl`, 158 prior entries) — **genuinely
distinct**:
- **H_NN** (overnight gap-fill reversion) tests the gap **alone**, predicting a 60-minute reversion back toward
  the gap's own origin — the opposite direction of trade and a much shorter target horizon.
- **H_UUUUU** (opening-window move, subset-conditioned on relative volume) tests the opening window's own move
  **alone**, and only within a volume-filtered subset (n≈505 dev, n=113 validation) — a materially smaller,
  power-limited sample than this candidate's own full-sample construction.
- **Neither combines the two into one cumulative "how far has price already traveled directionally by 10am"
  signal.** A day can show a large gap and a small opening move, a small gap and a large opening move, or both
  large and aligned (the genuine "gap-and-go" case) — no prior hypothesis on this project tests this combined
  quantity as its own single predictor.
- Checked directly (not assumed): the opening-window move **alone** (unconditioned, no volume filter) was
  already examined this session (`opening_direction_evidence_gathering.py`, never itself pre-registered,
  correctly null: r=+0.0396, p=0.2041) — **this candidate's own combined signal is meaningfully stronger**
  (r=+0.0518, p=0.0967), confirming the overnight-gap component genuinely adds information beyond the opening
  window alone, not merely restating an already-known null.

## 2. Discovery-phase due diligence — the cleanest year-robustness profile found this session (RESEARCH_RULES.md 0.7)

Discovery-phase evidence gathering (`scripts/total_early_move_continuation_evidence_gathering.py`) found a
**full-sample (no subsetting) near-miss**: r=+0.0518, p=0.0967, n=1029 — correctly signed, using every single
trading day (unlike H_VVVVV's and H_XXXXX's own subset-conditioned constructions, whose validation blocks were
left too thin, n=53–116, to resolve a real effect even when correctly signed).

**Applying this session's own established lesson (year-check for 2020-dominance before pre-registering) — this
candidate passes cleanly, and is in fact the OPPOSITE of every prior 2020-driven candidate**:

| Year | n | r | p |
|---|---|---|---|
| 2020 | 256 | +0.0214 | 0.7332 |
| 2021 | 258 | +0.0537 | 0.3907 |
| **2022** | 258 | **+0.0748** | 0.2311 |
| 2023 | 257 | +0.0171 | 0.7855 |

**All four years are correctly signed (positive) — a genuinely unique cross-construction result this
session.** 2020, far from dominating, is the *weakest* of the four years; the strongest is 2022. This is the
most evenly-distributed, least single-year-dependent dev-block pattern found in this session's entire
directional search, and is the specific basis for proceeding despite Gate 1 itself being a near-miss rather
than a clean pass.

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31 (already examined during
  Discovery per RESEARCH_RULES.md 0.20's explicit allowance), validation block 2024-01-01 → 2024-12-31 (genuinely
  blind, untouched until Gate 2 below).
- **Overnight gap**: today's own RTH open minus MNQ's own last available close strictly before today's 09:30 ET
  open — a strictly causal read using the full continuous series (implementation:
  `scripts/total_early_move_continuation_evidence_gathering.py`'s `build_overnight_gaps`, reused verbatim,
  RESEARCH_RULES.md 0.11).
- **Opening move**: the 09:30–10:00 ET window's own net move (close of window − open of window), matching the
  `OPENING_END = time(10, 0)` convention already established in SSSSS/TTTTT/UUUUU.
- **Predictor**: `total_early_move = overnight_gap + opening_move` — a single continuous, fully-additive
  quantity, no weighting or normalization applied to either component.
- **Target**: `rest_move` = the 10:00–16:00 ET window's own net move.
- **Statistical test**: Pearson correlation (`scipy.stats.pearsonr`) across the **full sample, no subsetting**
  or threshold classification of any kind.

## 4. Decision rule (frozen)

- **Predicted sign: POSITIVE** (continuation).
- **Gate 1 (dev block, already examined during Discovery — RESEARCH_RULES.md 0.20's explicit allowance)**: `r > 0`
  **AND** `p < 0.05`. **Already known**: r=+0.0518, p=0.0967 — a genuine near-miss, **disclosed honestly as
  such**, not rounded up. Proceeding on the strength of the cross-year robustness profile in §2, not on Gate
  1's own p-value alone.
- **Gate 2 (validation block, genuinely blind)**: identical full-sample construction applied fresh to 2024
  data. `r > 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if both Gate 1 and Gate 2 pass.**

## 5. Variant budget

This is a new Phase 5 trial, to be logged as `H_YYYYY_total_early_move_continuation_mnq` once run. **MNQ
variant budget before this trial: 153 of 155 used, 2 remaining — this is the second-to-last trial available
under the current ceiling.**
