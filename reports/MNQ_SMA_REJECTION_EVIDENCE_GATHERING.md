# MNQ SMA Rejection — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.276)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

A genuinely fresh construction using one of the most widely-taught classical technical indicators never yet tested as its own dedicated screen anywhere in this program's revision history: a SIMPLE MOVING AVERAGE (SMA) used as a dynamic support/resistance rejection level. Distinct from every prior level-based screen (all used a fixed prior-session extreme/point, a swing point, or a volume-weighted level like VWAP/POC/Value-Area — none used a plain trailing SMA of closes). Staleness-gate expectation disclosed up front — one of the most widely-known indicators in existence.

**Mechanism, both tested equally**: REJECTION (a trend tests its own trailing SMA and, failing to close through, the SMA acts as genuine dynamic support/resistance and the pre-existing trend resumes — the classical "buy the pullback" account) vs. the comparison group where the rejection instead reflects nothing more than selection on already-persisting trends.

## 2. Construction

`scripts/mnq_sma_rejection_evidence_gathering.py`. RTH-only, pure OHLC. SMA = rolling 20-bar mean of closes, lagged by one bar. A TEST event fires when a bar's own range contains the SMA level; REJECTION = the bar's own close ends up on the same side of the SMA as the prior bar's close (direction = the side being defended). Forward return signed onto that direction, 5/10/15-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 33,996 | +0.000021 | **0.0287 (SIG, continuation)** |
| Development | 10m | 33,996 | +0.000025 | 0.0720 (ns, continuation) |
| Development | 15m | 33,996 | +0.000021 | 0.2467 (ns, continuation) |
| Validation | 5m | 35,090 | +0.000005 | 0.5720 (ns, continuation) |
| Validation | 10m | 35,090 | −0.000008 | 0.4567 (ns, reversal) |
| Validation | 15m | 35,090 | −0.000005 | 0.7387 (ns, reversal) |

Only one cell (development 5m) clears significance, and only barely (p=0.0287) with a negligible magnitude (0.002bp) — it does not hold at 10m or 15m within the same block. Validation shows no significance anywhere and mildly flips sign by 10m/15m. This is a decisively weak result, not a real development-block effect fading in validation — the SMA-rejection level shows essentially no detectable directional content.

## 4. Classification

**NULL** — consistent with the staleness gate for one of the most widely-known technical indicators in existence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
