# MNQ — Reaction to Re-Entering the Prior Day's Own Volume-Weighted Value Area

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.75)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_value_area_reentry_evidence_gathering.py`

## 1. Motivation

A genuinely fresh Market/Auction-Profile construction never tested in this program: the prior RTH day's own volume-weighted "Value Area" (the classic 70%-of-volume range around the day's own Point of Control), distinct from the already-tested single-PRICE POC-crossing screen (v22.47, NULL) — this tests a RANGE-based level pair (Value Area High/Low), a materially different auction-theory construct. Reuses the already-built volume-profile binning approach verbatim from the POC-crossing screen (v22.47).

## 2. Mechanism (named loser, Part II §II.6)

**Magnet/reversion account**: when today's own RTH open sits outside yesterday's own value area, the first re-entry into that area reflects a genuine pull back toward yesterday's own consensus fair-value zone (classic auction-market theory's "excess reverts" reading), with traders who extrapolate the "excess" move outside value the losing side. **Rejection account**: price re-entering value only to fail and reverse back out reflects a genuine, still-unresolved search for new value. Both tested with equal seriousness.

## 3. Construction

RTH-only, pure OHLC+volume (a coarse, bar-level volume-profile approximation, the same disclosed limitation as v22.47's own POC construction). Prior day's own Value Area High/Low computed by expanding outward from that day's own POC bucket until 70% of total volume is captured. A day whose own RTH open sits outside [VAL, VAH] is eligible; the first bar re-entering the range defines the event. Forward return signed onto the re-entry's own direction (positive = continues into/through value, reversion; negative = rejection, reverses back out). Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Horizon | n | mean signed ret | p |
|---|---|---|---|---|
| Dev | 5m | 328 | −0.000164 | 0.0967 |
| Dev | 10m | 328 | −0.000247 | 0.1493 |
| Dev | 15m | 327 | −0.000155 | 0.2933 |
| Val | 5m | 310 | +0.000116 | 0.2380 |
| Val | 10m | 310 | +0.000083 | 0.7620 |
| Val | 15m | 310 | +0.000067 | 0.8093 |

## 5. Interpretation

**A clean null.** No cell in either block is significant. Development leans weakly toward rejection (reverses back out of value), while validation leans weakly toward reversion (continues into value) — the sign flips entirely between blocks, not a fade of a real effect. A genuine event-rarity power limitation is disclosed (only ~320 events per block, since requiring the RTH open to sit fully outside the prior day's own value area is a comparatively rare condition), but the sign instability itself, not merely low power, argues against a real underlying effect here.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
