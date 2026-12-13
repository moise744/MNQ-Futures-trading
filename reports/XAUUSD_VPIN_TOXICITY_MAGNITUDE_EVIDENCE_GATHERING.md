# XAU/USD VPIN (Order-Flow Toxicity) Magnitude — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.198)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

Cross-instrument replication of the VPIN (Volume-Synchronized Probability of Informed Trading) magnitude classifier already validated on MNQ (v22.160, PROMISING/EXPLORATORY). Never attempted on XAU/USD before this screen. Built and parameterized independently, no assumption the MNQ result transfers.

**Data-scope disclosure (Part I §3)**: XAU/USD's own volume is Dukascopy's broker-specific tick-derived measure — labeled `OHLC+volume(broker-specific)` throughout.

**Mechanism (Question A only)**: identical to the MNQ screen — elevated VPIN (order-flow toxicity via Bulk Volume Classification on a volume clock) precedes liquidity withdrawal/elevated volatility.

## 2. Construction

`scripts/xauusd_vpin_toxicity_magnitude_evidence_gathering.py`. Identical Bulk Volume Classification methodology as v22.160, applied to the full (24-hour) XAU/USD corpus; volume-clock buckets sized from a trailing 20-calendar-day average, ~50 buckets/day.

## 3. Result — a clean, decisive fade/flip

| Block | n elevated-VPIN events | 5m | 10m | 15m |
|---|---|---|---|---|
| Development (2020-2022) | 4,453 | r=+0.1032 (p=0.0000) | r=+0.1059 (p=0.0000) | r=+0.1084 (p=0.0000) |
| Validation (2023-2025) | 4,559 | r=−0.0089 (p=0.722) | r=−0.0258 (p=0.399) | r=−0.0365 (p=0.267) |

Development is decisively significant at all three horizons. Validation fades completely and flips sign (weakly negative, not significant) at every horizon.

## 4. Classification

**NULL.** MNQ's own VPIN finding does not replicate on XAU/USD — a genuine sign flip, not merely a fade, so this does not clear even this program's own MARGINAL bar. Does not alter MNQ's own v22.160 classification, which stands unchanged on its own independent record. Informative about scope: VPIN's own informational content may depend on features of MNQ's own market structure (a centrally-cleared, exchange-traded futures contract with a genuine consolidated tape) that do not carry over to XAU/USD's own decentralized, broker-specific OTC quoting environment.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
