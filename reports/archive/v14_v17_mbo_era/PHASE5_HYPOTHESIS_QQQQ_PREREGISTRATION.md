# MNQ — Phase 5 — Hypothesis QQQQ Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the ninth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25).
MNQ variant budget: 119 of 135 used before this trial, 16 remaining — 15 remaining after this one.

---

## 1. Mechanism and motivation

**"Golden Hour" (10:15–11:15 ET) directional persistence — a genuinely fresh mechanism class (session-
specific institutional-flow-driven continuation), not a further extension-price-geometry variant.**

**Disclosed scope-checks performed before designing this hypothesis, per RESEARCH_RULES.md 0.22**: a full-text audit
of `reports/variant_budget_log.jsonl` and this project's own research-map documents found Hypothesis C
(opening-range breakout, 30-minute range, 10:00–14:00 ET signal window, 15/30/60/120-minute horizons) was
already tested and decisively falsified early in this project's history — no horizon close to significant,
sign alternating across horizons, a clean noise signature. This project's own `NEXT_EDGE_DISCOVERY_DIRECTION_
EVALUATION.md` explicitly flagged a prior candidate as "Hypothesis C in different language... already tested
and falsified," a standing caution against re-litigating this specific idea under new surface parameters. **An
opening-range breakout construction was seriously considered for this trial and explicitly rejected for this
reason** — this hypothesis is deliberately a different session window (mid-morning, not the opening range
itself), a different underlying mechanism (institutional flow during a specific later window, not information
synthesis at the cash open), and a different construction (within-window directional persistence, not a
breakout of a pre-defined range).

**Mechanism**: sourced from the Kathy Lien Research Foundation corpus's own "Golden Hour" concept (10:15–11:15
ET), attributed to European institutional trading desks closing out positions during this window, producing a
real, informationally-driven flow — distinct in kind from the already-falsified generic momentum/extension
signals tested elsewhere in this family (VVV/YYY/CCCC/OOOO), which had no specific session, institutional, or
informational story attached, only a generic "recent price action" claim. This hypothesis is a genuinely
different KIND of claim: a *specific, named, institutionally-motivated* session window's own directional
persistence, not a same-timeframe, all-day price-geometry pattern.

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: the "Golden Hour" window itself is named in
the source corpus, but the specific test construction here — a within-window persistence correlation between
an early sub-window move and the remainder of the window's own net move — is an original, independently-
specified statistical test, not a reproduction of any named BK trading system or indicator.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: participants who fade the early portion of this window's own move
(reading it as a temporary technical extension rather than genuine institutional flow) are the structural
losers if the window's own move is in fact driven by real, persistent closing-flow demand that continues for
the balance of the hour, not immediately mean-reverting.

**Data**: MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11).

## 2. Construction, fixed in advance

- **Window**: 10:15–11:15 ET (America/New_York), RTH days only.
- **Predictor**: the signed net move of the window's own first 5 minutes (10:15–10:20 ET close minus 10:15 ET
  open).
- **Target**: the signed net move of the window's own remaining 55 minutes (11:15 ET close minus 10:20 ET
  close).
- **Predicted relationship**: **positive correlation** (persistence/continuation — the early move predicts the
  same-direction remainder of the window), tested via `block_bootstrap_correlation`.
- **This is a raw-edge test (RESEARCH_RULES.md 0.2)**, not yet an entry/execution-layer construction — no stop, no
  position sizing, no specific entry timing beyond the window boundaries themselves. If this raw-edge test
  passes, a follow-up entry/execution design (matching this family's own established isolated-variable
  practice) would be a legitimate, separately-pre-registered next step.
- **Sample/split**: development block (2020-2023), validation block (2024) only if the dev gate passes.

## 3. Decision rule

**Gate 1 (dev, statistical)**: `block_bootstrap_correlation`, PASS requires p<0.05 AND correctly signed
(positive).

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction on 2024, PASS requires
p<0.05 AND correctly signed.

**SUPPORTED (as a raw edge) requires both gates.** This is a two-gate raw-edge test, not the three-gate
signal-plus-execution structure used elsewhere in this family, since no stop/entry/exit mechanics are being
tested here (matching RESEARCH_RULES.md 0.2's own explicit sequencing: raw edge first, entry/execution only once the
raw edge is credible).

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The window boundaries (10:15–11:15 ET), the early-
sub-window split (first 5 minutes vs. remaining 55), and the predicted sign are all frozen as of this
document.
