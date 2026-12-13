# MNQ VWAP Slope Reversal — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.337+)
**Status:** Track B, a genuinely fresh BASE mechanism (a smoothed trend-following use of VWAP, not a level/deviation reference). Budget-free Discovery-phase, no variant budget consumed. **NULL.**

## 1. Motivation

Tests the session's own causal cumulative VWAP **slope** (rate of change), not its level or deviation — genuinely distinct from every prior VWAP screen this program has run (deviation from VWAP, v22.25/49-50; rejection wick at VWAP, v22.113; VWAP band absorption, v22.244; open vs. prior VWAP, v22.214; VWAP-TWAP spread, v22.284 — all use VWAP as a level or reference point). This uses VWAP as a smoothed trend-following indicator and asks whether its own slope reversing sign marks a genuine turning point.

**CONTINUATION account:** a VWAP slope flip reflects a genuine shift in the session's own volume-weighted center of gravity, plausibly driven by real large-order flow now going the other way, and should continue. **REVERSAL/WHIPSAW account:** a VWAP slope flip this early is noisy and mean-reverting, the "flip" itself often marking an overextension that promptly reverses back. Both tested equally.

## 2. Construction

`scripts/mnq_vwap_slope_reversal_evidence_gathering.py`. RTH-only, OHLC+volume. Causal within-day cumulative VWAP; slope = VWAP[t] − VWAP[t−5]. A flip event fires at the bar immediately after the slope's own sign change, once that new sign is confirmed to hold for one additional bar (fully causal, no forward lookahead). Forward return signed onto CONTINUATION (matches the new slope sign) and REVERSAL (back toward the old slope sign).

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=4,827) | ns at all 3 (5m p=0.88, 10m p=0.86, 15m p=0.75) | mirror image, ns at all 3 |
| Validation (n=4,975) | ns at all 3 (5m p=0.21, 10m p=0.37, 15m p=0.08 near-miss) | mirror image, ns at all 3 |

No cell approaches significance in either block on a well-powered sample (~4,800-5,000 events per block). Development shows essentially zero effect at every horizon; validation's own 15m cell is a mild near-miss (reversal-leaning) with no development-block corroboration.

## 4. Classification

**NULL.** A genuinely fresh use of VWAP as a trend-following slope, not a level, showing no detectable directional tendency in either direction.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
