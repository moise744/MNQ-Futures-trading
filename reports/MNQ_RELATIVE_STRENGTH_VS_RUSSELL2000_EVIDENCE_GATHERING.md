# MNQ Relative Strength vs. Russell 2000 — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.162)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

Continuing the fourth-independent-edge search: MNQ's own relative strength against the Russell 2000 (small-cap index) — a genuine large-cap-growth vs. small-cap "risk appetite" spread, distinct from the already-tested QQQE breadth-divergence screen (v22.112, internal Nasdaq concentration, NULL) and the already-tested MNQ-vs-SPX screen (v22.44, broad large-cap market, NULL). Russell 2000 draws from a genuinely different economic segment (smaller, more credit-sensitive firms) than either prior pairing.

**Mechanism, named loser:** RISK-APPETITE/MOMENTUM (flight-to-quality persists while its macro driver persists) vs. REVERSION (a well-known, heavily-monitored relative-value spread that competitive flow keeps mean-reverting) — both tested equally.

## 2. Construction

`scripts/mnq_relative_strength_vs_russell2000_evidence_gathering.py`. Daily resolution (no intraday Russell 2000 data owned). Causal trailing 5-day and 10-day relative strength (MNQ log return minus Russell 2000 log return); forward 1/3/5-day MNQ return.

## 3. Result — a clean null

No cell significant at either window across either block (closest: validation, 10-day window, 5-day horizon, r=+0.0686, p=0.0573, a near-miss — but development's own same-cell result is oppositely signed and non-significant, r=−0.0481, p=0.1843, so no dev support exists for that near-miss). Sign is inconsistent across horizons within each block and between blocks throughout.

## 4. Classification

**NULL.** The large-cap-growth vs. small-cap risk-appetite spread shows no detectable forward-return relationship with MNQ at daily resolution over 1-5 day horizons — a third cross-index relative-strength pairing tested (after QQQE and SPX), all three NULL.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
