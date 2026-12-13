# MNQ CLV Illiquidity-Regime Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.412)
**Track:** Track B, autonomous continuation — Phase 3/4 of the owner-directed research-strategy revision (v22.408)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

A third genuinely distinct regime/conditional-state test on the program's own current-best lead, LOW-CLV/REVERSAL (v22.407/409, PROMISING/EXPLORATORY) — after trend-vs-range conditioning (v22.410, NULL) and volatility-level conditioning (v22.411, NULL), both closed without a clean discrimination. This test uses a genuinely distinct state dimension: microstructure illiquidity, via Roll's (1984) implied bid-ask spread — already validated in this program as both a forward-volatility magnitude classifier (v22.290-291) and a day-to-day illiquidity-persistence classifier (v22.399).

Mechanism, both tested with equal seriousness: a day closing near its own low (LOW-CLV) under HIGH illiquidity (an unusually wide Roll-implied spread that day, relative to its own trailing 20-day average) plausibly reflects a mechanical, thin-liquidity dislocation — price pushed to an extreme by a lack of resting counterparties, not genuine conviction — favoring a STRONGER reversal once liquidity normalizes. The alternative: a LOW-CLV close under LOW illiquidity (an orderly, well-supported session) reflects genuine, broadly-participated selling pressure that is MORE likely to persist, not reverse.

## 2. Construction

Reuses `build_daily()` from the CLV screen (v22.407) verbatim for the CLV/next-day-return panel, and `build_panel()` from the Roll-spread magnitude screen (v22.290) verbatim for the per-bar Roll estimator, aggregated to one mean value per RTH trading day. Illiquidity regime = today's own mean roll_spread relative to a trailing 20-day rolling average (shifted one day) — known at the same causal timing as CLV itself (both are only knowable at today's own close). Terciled within each block. Applied to LOW-CLV (the established lead); HIGH-CLV (already NULL unconditioned) checked for completeness only.

## 3. Result — a genuine cross-block ordering instability, not a clean discrimination

| Block | LOW-CLV subgroup | n | P(continuation) | prob p | mean | ret p |
|---|---|---|---|---|---|---|
| Dev | HIGH-illiquidity | 115 | 0.4696 | 0.3353 | −10.25bp | 0.1913 |
| Dev | LOW-illiquidity | 63 | 0.3810 | **0.0280** | −23.94bp | **0.0033** |
| Val | HIGH-illiquidity | 103 | 0.3689 | **0.0013** | −23.56bp | 0.0593 |
| Val | LOW-illiquidity | 70 | 0.4714 | 0.7787 | −0.50bp | 0.9893 |

Development's own significant subgroup is LOW-illiquidity — the *opposite* of the pre-registered mechanism's own prediction (mechanical dislocation was predicted to favor HIGH-illiquidity, not low). Validation's own significant subgroup is HIGH-illiquidity — matching the pre-registered prediction, but it is a *different* subgroup than the one that was significant in development. Neither subgroup is significant in both blocks simultaneously.

**Year-by-year**: HIGH-illiquidity only 2025 individually significant; LOW-illiquidity only 2020 individually significant. Neither group shows a stable cross-year pattern.

## 4. Classification

**NULL for the discrimination hypothesis** — matches the same non-generalizing cross-block ordering-flip shape already documented repeatedly in this program (v22.2, v22.74, v22.109, v22.211, v22.331, v22.410).

## 5. Interpretation

A fourth consecutive regime-conditioning NULL on the CLV lead's own line of inquiry (after v22.410 trend-vs-range, v22.411 volatility) — three genuinely distinct state dimensions (trend, volatility level, illiquidity) have now each failed to cleanly discriminate the LOW-CLV/REVERSAL edge. The edge appears fairly uniform across every regime dimension tested so far, the same texture `MNQ_CAA1` itself showed across five independent conditioning attempts (v22.19-21) before its own formal registration on the unconditioned construction. This is a reasonable stopping point for further regime-conditioning of this specific candidate; the unconditioned LOW-CLV/REVERSAL result (v22.407/409) remains the cleanest evidence and is entirely unaffected by this null.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
