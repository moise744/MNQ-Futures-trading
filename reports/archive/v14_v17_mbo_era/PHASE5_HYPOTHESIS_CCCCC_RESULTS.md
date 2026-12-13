# MNQ — Phase 5 — Hypothesis CCCCC Results

**Date:** 2026-08-23
**Status:** CLOSED — ★ SUPPORTED ★ — both gates pass, a fourth supported hypothesis this session, and a
genuine revision to the earlier "only VIX works" framing from the cross-market volatility-spillover
investigation.

---

## 1. Construction (unchanged from pre-registration)

XAU/USD's own realized trading range on UTC calendar day *t* (z-scored) predicting MNQ's own RTH range on the
next available MNQ trading day. Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_CCCCC_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **Gate 1 (dev, n=1,252)**: `gold_range_z` coefficient = **+19.94**, **p = 0.0000** — significant and
  correctly signed. R² = 0.028, raw Pearson r = +0.169. **PASS.**
- **Gate 2 (validation, n=313, 2024)**: coefficient = **+14.71**, **p = 0.0162** — significant and correctly
  signed. R² = 0.018, raw Pearson r = +0.136. **PASS.**
- Both gates clear α=0.05 independently, in the predicted direction, with no data reuse between them.

## 3. Decision and interpretation

**SUPPORTED — genuinely real, but a materially WEAKER effect than Hypothesis XXXX's own VIX-based result**,
both in magnitude (R² 0.028/0.018 here vs. XXXX's own 0.167/0.176) and in statistical margin (validation
p=0.0162 here, a real pass but far less overwhelming than XXXX's own p=0.0000 in both blocks). Still, this is
a genuinely supported, dev-and-validation-confirmed relationship — not a near-miss, not an artifact of one
block.

**This meaningfully revises, not merely repeats, this session's own earlier "cross-market volatility-
spillover investigation closed: only VIX works" conclusion** (`reports/PHASE5_HYPOTHESIS_ZZZZ_RESULTS.md`
§3). That investigation tested three sources, all *derivative-market-implied* measures in spirit (VIX and SKEW
are both options-implied; DGS10's own shock magnitude reflects the bond market's own instantaneous repricing) —
this trial tests a genuinely different *kind* of measurement: an asset's own **already-realized** trading
outcome, not a market's forward-looking implied expectation. **The honest, updated picture**: cross-market
volatility spillover into MNQ's own forward range is not exclusively an options-implied-volatility phenomenon
— a realized-volatility channel (via gold specifically) is also real, just weaker. A plausible, undecided
explanation: gold and equity-index volatility may share a common macro/risk-sentiment driver during periods of
genuine stress, with the relationship diluted on ordinary days when gold's own volatility reflects idiosyncratic
metal-market dynamics unrelated to broad equity risk.

**Explicitly scoped per RESEARCH_RULES.md 0.2: a raw EDGE-layer finding, not a trading signal.** No direction is
implied. Given the effect's own modest size, a natural follow-up question — does gold's own range add
information *beyond* VIX (a joint model, matching this session's own established BBBBB-style methodology) —
is a legitimate, well-motivated future candidate, not pursued in this same trial (RESEARCH_RULES.md 0.7).

**MNQ variant budget: 132 of 135 used, 3 remaining.**
