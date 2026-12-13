# MNQ — Phase 5 — Hypothesis TTTT Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the twelfth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md
§0.25). MNQ variant budget: 122 of 135 used before this trial, 13 remaining — 12 remaining after this one.

---

## 1. Mechanism and motivation

**Two-unit partial scale-out on LLLL's own frozen, statistically-real signal — a genuinely different
execution structure (splitting the position) from every trail-level variant already tested and closed
(MMMM/NNNN moved a single stop; this splits into two units with fundamentally different exit rules).**

**Why LLLL's own signal, not a fresh idea, per this round's own evidence**: seven fresh mechanism candidates
tested since the budget raise (MMMM/NNNN, OOOO/PPPP, QQQQ, RRRR/SSSS) all closed NOT SUPPORTED — several
failed Gate 1 outright, and RRRR's own genuine near-miss weakened rather than strengthened under a legitimate
power-increasing follow-up (SSSS). By contrast, **LLLL's own underlying signal (XXX's Bollinger-touch
reversion) has passed Gate 1 — a real, p<0.01, statistically significant result — in every single trial that
has tested it (WWW, XXX, KKKK, LLLL, MMMM, NNNN all showed Gate-1-significant, correctly-signed results)**. The
only obstacle has ever been Gate 2's materiality floor, missed by increasingly small margins as execution
design improved (WWW −0.241pt → XXX −0.007pt → LLLL −0.0042pt). This is this project's own strongest,
most-replicated statistical foundation to build further execution refinements on, not a speculative fresh
guess.

**Why this specific construction is genuinely NEW, not another trail-level tweak**: MMMM (locked-in-profit
trail) and NNNN (give-back trail) both moved a **single stop for the whole position** to a different level once
the midpoint was reached — that specific axis is explicitly closed (RESEARCH_RULES.md v17.278). This hypothesis
instead **splits the position into two equal units at entry**: Unit 1 takes a **fixed profit at the midpoint**
(a real, banked exit, not a moved stop); Unit 2 **keeps the original, untouched 1.5×ATR stop** for the full
10-minute hold, fully exposed to (and fully able to capture) the overshoot LLLL's own trail was designed to
harvest, but without diluting that upside by having already moved the risk level. This is a structurally
different mechanism (partial position exit vs. single-position stop management), not a parameter variant of
an already-tested axis.

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: the corpus's own repeatedly-logged two-unit
scale-out technique (exit half at a partial-profit level, hold the remainder with the *original*, unmoved
stop — explicitly distinguished in the corpus itself from moving the whole position's stop to breakeven,
seed #42/#103) is the inspiration — but this hypothesis applies it as an original, independently-specified
construction to LLLL's own signal and parameters, not a reproduction of any specific named BK system.

**Data**: MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11) — reuses XXX/LLLL's own already-verified
signal, band, and stop construction exactly.

## 2. Construction, fixed in advance

- **Signal, band, and original stop: byte-for-byte identical to XXX/LLLL/MMMM/NNNN.**
- **The ONLY change**: the position is split into two equal units at entry.
  - **Unit 1**: exits at a fixed take-profit equal to the band's own rolling midpoint (frozen at the signal
    bar), if reached during the hold — a real, banked partial exit, not a trailed stop. If the midpoint is
    never reached, Unit 1 exits identically to Unit 2 (see below).
  - **Unit 2**: holds with the **original, unmoved** 1.5×ATR(20) stop for the full 10-minute window,
    regardless of whether the midpoint is reached — fully exposed to (and able to capture) any overshoot,
    exactly as XXX's own original construction, untouched by the midpoint event.
  - **Trade return** = the equal-weighted average of Unit 1's own return and Unit 2's own return.
- **Hold**: maximum 10 minutes, unchanged.
- **Sample/split**: development block first (2020-2023), validation block (2024) only if both dev gates pass
  — matching this family's own established 3-gate structure.

## 3. Decision rule (matching this family's own established structure)

**Gate 1 (dev, statistical)**: `block_bootstrap_mean` on the blended trade return, PASS requires p<0.05 AND
correctly signed (positive).

**Gate 2 (dev, materiality)**: mean signed trade return must exceed the 0.5-point materiality floor.

**Gate 3 (validation, only reached if Gates 1 and 2 both pass)**: identical frozen construction on 2024, PASS
requires p<0.05 AND correctly signed.

**SUPPORTED requires all three gates.**

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The 50/50 unit split, the midpoint take-profit level for
Unit 1, and Unit 2's own unmoved original stop are all frozen as of this document.
