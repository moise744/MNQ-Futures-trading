# XAU/USD: Copper Day-over-Day Change as a Direct Predictor ("Dr. Copper" vs. Gold's Safe-Haven Role)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.144)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used). Tested on independent merit.

## 1. Construction

A genuinely fresh cross-commodity construction never tested in this program: copper's own day-over-day change (already-owned data, 2020-2023 coverage) as a predictor of XAU/USD's own forward return. `scripts/xauusd_copper_change_direction_evidence_gathering.py`. Disclosed coverage limitation: narrower split used (dev 2020-2021, validation 2022-2023).

**Mechanism, named loser**: RISK-ON/SUBSTITUTION (rising copper signals growth optimism, reducing gold's own safe-haven demand — a negative relationship) vs. COMMODITY-SUPERCYCLE/INFLATION (both real assets rise together during a broad commodity upswing — a positive relationship), both tested equally.

## 2. Result

| Block | 1d | 3d | 5d |
|---|---|---|---|
| Dev (n=621) | not sig. (risk-on) | not sig. (risk-on) | not sig. (risk-on) |
| Validation (n=618-621) | not sig. (supercycle, near-miss p=0.10) | **p=0.0460 (supercycle)** | not sig. (supercycle, near-miss p=0.075) |

**The sign flips entirely between blocks** — development leans risk-on/substitution at every horizon, validation leans commodity-supercycle at every horizon (one individually significant cell, 3d). This is a genuine sign inconsistency, not the dev-insignificant/validation-significant-SAME-sign asymmetry Part I §10 flags as requiring a year-by-year check (which applies specifically when both blocks agree on direction) — here the blocks disagree on direction outright.

## 3. Classification

**NULL.** No stable, sign-consistent relationship between copper's own changes and XAU/USD's own forward return — the one significant validation cell is not supported by any consistent signal in development and does not represent a real, replicated effect.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
