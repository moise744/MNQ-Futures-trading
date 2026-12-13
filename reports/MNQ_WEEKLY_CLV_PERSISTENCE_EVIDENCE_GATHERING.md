# MNQ Weekly Close-Location-Value Persistence — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.254)
**Status:** Track B (owner-directed, standing fully autonomous "continue and never stop until you find something" instruction, 2026-09-09). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A weekly-granularity analogue of the already-tested daily close-location-value (CLV) construction (v22.234, NULL on both MNQ and XAU/USD) — genuinely distinct question, never tested at this timeframe: where did the week close within its own week's own range, and does that predict the FOLLOWING week's own direction? Distinct from every other already-tested weekly construction (Monday-range breakout, v22.127 NULL; week-over-week RETURN persistence, v22.242 NULL; Friday close-unwind, v22.71/111 NULL) — none of these use the week's own close position within its own range, a fundamentally different piece of information from the week's own net return alone.

**Mechanism, named loser, both tested equally**: a week closing near its own HIGH reflects sustained buying pressure into the close, plausibly predicting CONTINUATION into the following week vs. REVERSAL (exhaustion after failing to hold intra-week levels).

## 2. Construction

`scripts/mnq_weekly_clv_persistence_evidence_gathering.py`. RTH-only, pure OHLC. Weekly CLV = (week's own close − week's own low) / (week's own high − week's own low), centered at zero; top/bottom decile defines an extreme-close-position week; target = the FOLLOWING week's own full RTH-session return, signed onto the CLV's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a genuine sign flip, small sample

| Block | n weeks total | n extreme | mean | p |
|---|---|---|---|---|
| Development | 157 | 32 | +0.006466 | 0.0607 (continuation, near-miss) |
| Validation | 156 | 32 | −0.002482 | 0.6100 (reversal, ns) |

The sign flips between blocks — development shows a near-miss continuation lean, validation shows no signal at all and leans the opposite direction. Given only ~32 events per block (~5-6/year), a year-by-year check was not run (too few events per year to be informative).

## 4. Classification

**NULL.** No consistent, replicated relationship between a week's own close-location-value and the following week's own direction.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
