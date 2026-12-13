# XAU/USD Gold Futures Open Interest Level → Forward Realized Volatility — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.253)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until you find something" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

Gold futures open interest LEVEL (not week-over-week change, v22.171, NULL) as a forward-realized-volatility magnitude predictor. Distinct from the already-tested change version: level captures the market's own standing participation/crowding, not the pace of new positioning.

**Mechanism, named loser, both tested equally**: elevated OPEN INTEREST LEVEL reflects a market with more standing positions to be actively managed, hedged, or forced to unwind on any given trigger, plausibly predicting a persistently more volatile regime vs. a contrarian/no-relationship account (OI level trends slowly with the broader market cycle and may simply proxy for calendar time). Explicitly Question A (magnitude) only.

## 2. Construction

`scripts/xauusd_gold_oi_level_volatility_evidence_gathering.py`. Reuses the already-extended gold COT data and XAU/USD daily-close infrastructure verbatim. OI level causally z-scored against a trailing 26-week window (isolating relative crowding from a long-run secular trend), publish-lag-adjusted identically to prior COT screens, vs. forward 5-day realized volatility.

## 3. Result — a clean null

| Block | n | r | p |
|---|---|---|---|
| Development | 143 | +0.0030 | 0.9717 (confirms direction, ns) |
| Validation | 142 | +0.0734 | 0.3853 (confirms direction, ns) |

Both blocks weakly lean the predicted direction (no sign flip) but neither approaches significance — a genuine absence of relationship, not merely underpowered given the modest but reasonable sample size.

## 4. Classification

**NULL.**

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
