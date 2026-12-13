# MNQ VWAP-TWAP Spread — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.283)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

A genuinely fresh OHLC+volume construction: the spread between the session's own cumulative VWAP and its own cumulative TWAP (an unweighted average of the same per-bar typical prices) — revealing WHERE within the session's own early price range volume has concentrated. Distinct from the A/D line (v22.29, a per-bar CLOSE-LOCATION-weighted running sum) and volume-weighted body location (v22.4, a per-bar, not cumulative-session, measure).

**Mechanism, both tested equally**: CONTINUATION (heavy volume at higher prices reflects genuine committed buying pressure that persists) vs. EXHAUSTION/REVERSAL (a large positive spread instead reflects a buying climax that mean-reverts).

## 2. Construction

`scripts/mnq_vwap_twap_spread_evidence_gathering.py`. RTH-only, OHLC+volume. Cumulative TWAP (unweighted mean of typical price) and cumulative VWAP (volume-weighted), both reset daily. Spread measured at 10:30 ET (60 minutes into RTH) predicts the remainder of the session's own return, signed onto the spread's own sign. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | n | mean_signed_ret | p |
|---|---|---|---|
| Development | 774 | +0.000106 | 0.7100 (ns, continuation) |
| Validation | 773 | −0.000300 | 0.2167 (ns, reversal) |

Neither block approaches significance, and the sign flips entirely between blocks — a genuine inconsistency, not a fade of a real effect.

## 4. Classification

**NULL** — no detectable directional relationship between the session's own early VWAP-TWAP spread and its own remaining-session return.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
