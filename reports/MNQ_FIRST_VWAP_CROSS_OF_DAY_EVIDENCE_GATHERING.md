# MNQ First VWAP Cross of the Day — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.341+)
**Status:** Track B, a sixth fresh BASE mechanism this session — the discrete, one-time-per-day first crossing of the session's own VWAP. Budget-free Discovery-phase, no variant budget consumed. **NULL.**

## 1. Motivation

Tests the FIRST time each RTH session's own close crosses the session's own causal cumulative VWAP — a discrete, one-time-per-day event, genuinely distinct from every prior VWAP screen (deviation-from-level, rejection-wick, band-absorption, slope, TWAP-spread — none test the first crossing specifically).

**CONTINUATION/TREND-CONFIRMATION account:** the first crossing reflects a genuine, still-developing directional bias that should persist. **REVERSAL/OVERSHOOT account:** an early single crossing is noisy (VWAP is still thinly formed early in the session) and more likely a temporary overshoot that reverts. Both tested equally.

## 2. Construction

`scripts/mnq_first_vwap_cross_of_day_evidence_gathering.py`. RTH-only, OHLC+volume. Causal within-day cumulative VWAP; the first-cross event fires at the first bar of the session whose own close falls on the opposite side of VWAP from the immediately preceding bar.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=764) | ns at all 3 (5m p=0.51, 10m p=0.18, 15m p=0.48), leans continuation | mirror image |
| Validation (n=768) | ns at all 3 (5m p=0.28, 10m p=0.23, 15m p=0.91), leans reversal (opposite dev) | mirror image |

No cell approaches significance in either block. Development leans weakly toward continuation; validation leans weakly toward reversal — a genuine sign inconsistency, not a fading real effect.

## 4. Classification

**NULL.** Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
