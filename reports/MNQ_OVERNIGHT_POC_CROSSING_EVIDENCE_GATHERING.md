# MNQ Overnight Point-of-Control Crossing — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.321+)
**Status:** Track B, fresh mechanism-inventory screen. Budget-free Discovery-phase, no variant budget consumed. **NULL.**

## 1. Motivation and pre-registration

The overnight session's own Point of Control (POC) — the volume-weighted "consensus fair value" price bucket, reusing the coarse binning already established for the RTH-day POC screen (v22.47, NULL) — computed over the overnight window (prior RTH close through today's RTH open) instead of the prior RTH day. Genuinely distinct from every prior overnight-level construction: overnight high/low (v21.6, MARGINAL), overnight VWAP (a linear average, v22.49/50, MARGINAL), and the already-tested prior-RTH-day POC (v22.47, NULL) and Value Area (v22.75, NULL). **Pre-registered**: MAGNET/REVERSION (RTH's own deeper liquidity pulls price back toward the overnight consensus) vs. CONTINUATION (a genuine RTH break from the overnight consensus reflects new information), both tested with equal seriousness.

## 2. Construction

`scripts/mnq_overnight_poc_crossing_evidence_gathering.py`. Overnight window and binary-search slicing reused verbatim from the overnight-VWAP screen (v22.49); POC binning reused verbatim from the RTH-POC screen (v22.47). The first RTH bar crossing the overnight POC level (relative to the RTH open's own side) defines the event, mirroring the established prior-day-level crossing convention.

## 3. Result

| Block | n | 5m p | 10m p | 15m p |
|---|---|---|---|---|
| Dev | 618 | 0.7713 (reversion) | 0.1847 (reversion) | 0.2293 (reversion) |
| Validation | 601 | 0.4913 (reversion) | 0.7253 (reversion) | 0.7740 (**continuation**) |

No cell significant at any horizon in either block. Development leans weakly reversion at all 3 horizons; validation leans weakly reversion at 5m/10m then flips to a negligible continuation lean at 15m — a genuine absence of effect, not a fading real one.

## 4. Classification

**NULL.** The overnight session's own volume-weighted consensus level shows no detectable directional reaction on crossing, distinct from but consistent with the already-NULL prior-RTH-day POC (v22.47) and Value Area (v22.75) results — a third instance of a volume-weighted (non-price-extreme) reference level showing no directional edge on MNQ, in contrast to the pure price-extreme levels (prior-day high/low) that produced `MNQ_CAA1`.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
