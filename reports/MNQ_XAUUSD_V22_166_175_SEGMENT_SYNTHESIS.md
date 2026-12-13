# MNQ/XAU-USD Segment Synthesis: v22.166–175

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.176)
**Status:** Framework-only synthesis. No new hypothesis tested, no result altered, not logged against any variant budget.

## 1. Scope

This synthesis covers 10 Discovery-phase screens (v22.166–175), the first segment of work following the owner's own explicit, permanent instruction to return to and remain exclusively on MNQ and XAU/USD, with no further FX work of any kind (see `feedback_never_return_to_fx_project.md`).

## 2. Tally

| Classification | Count | Screens |
|---|---|---|
| PROMISING/EXPLORATORY (magnitude) | 2 | Short-horizon range-persistence, MNQ (v22.166) and XAU/USD (v22.167) |
| MARGINAL | 1 | POC multi-day migration trend, MNQ (v22.174) |
| NULL | 7 | Surprise-expansion-after-compression (v22.168); gold Managed Money COT (v22.169); gold Commercial COT (v22.170); gold OI-change/volatility (v22.171); Low Volume Node crossing (v22.172); raw-volume divergence at extreme (v22.173); POC migration trend on XAU/USD (v22.175) |

## 3. Central findings

**Two new, decisively-validated magnitude classifiers** join the program's toolkit: short-horizon realized-range persistence, independently confirmed on both MNQ and XAU/USD with 6/6-year replication on each — the cleanest possible replication shape, matching the program's own existing clustering-ratio (v22.1) and VPIN (v22.160) classifiers in evidentiary quality. All are Question A (magnitude) only; none makes a directional claim.

**New reusable data infrastructure**: gold futures COT data (`data/cot_gold/gold_cot_2019_2025.csv`, `gold_cot_commercial_2019_2025.csv`) extended fresh through 2025 from CFTC's own public archive, enabling genuinely new tests under the current program's own methodology (not reopenings of the archived, frozen H26/H34 ledger, per Part II §II.13). Both major disaggregated-COT participant categories (Managed Money, Commercial) plus a fresh open-interest-change/volatility construction were tested — all three NULL. Only the Swap Dealer category remains unextended, a lower-priority candidate given the already-NULL MNQ Dealer-COT precedent (v22.42).

**A clean, well-documented methodological event**: the Low Volume Node screen (v22.172) produced a striking pooled result — development non-significant and reversion-leaning, validation significant at *all three* horizons in the *opposite* (continuation) direction. This is an even more suspicious shape than the ordinary same-sign dev-insignificant/validation-significant asymmetry Part I §10 already flags. Escalated immediately to a year-by-year check per standing discipline, which found the pooled validation significance traced substantially to 2024 alone — 4 of 6 years actually lean the opposite direction from the pooled validation read, with the two significant years (2020 and 2024) disagreeing in sign. A clean demonstration that the split-sample/year-by-year discipline continues to work exactly as designed on brand-new constructions.

**Families now closed on MNQ**: all three major Market/Auction Profile volume-based levels (POC crossing v22.47, Value Area re-entry v22.75, LVN crossing v22.172 — all NULL); both divergence-classifier framings tested ("does volume/flow confirmation discriminate a fresh price extreme's own forward behavior" — A/D-line v22.29 and raw volume v22.173, both NULL, both surfacing the identical underlying generic mild-reversal texture independent of the divergence classifier used); gold COT-positioning in all forms tested (Managed Money, Commercial, OI-change, all NULL).

## 4. Standing recommendation

Macro/cross-asset linear-correlation screens are now heavily mined on both instruments (CBOE SKEW, real yield, dollar index, breadth divergence, cross-index lead-lag, mega-cap earnings, yield curve, gold COT ×3) and face genuine diminishing returns without new data. Future work should favor genuinely structural/microstructure constructions per Part I §16's own MARKET STATE → EVENT → REACTION shape.

The fourth-independent-DIRECTIONAL edge remains the program's own open task. Three solid magnitude classifiers now exist (clustering-ratio, VPIN, range-persistence), but no new directional SUPPORTED/PROMISING candidate emerged this segment. `MNQ_CAA1`, `MNQ_SMBR1` (blocked for live deployment), `MNQ_MDEHV1`, and `XAUUSD_ARLB1` remain the program's own best directional candidates, all pre-dating this segment.

Full pytest suite reconfirmed 270 passed throughout this segment. MNQ-OHLC variant budget: 3/60 used, 57 remaining. XAU/USD-OHLC variant budget: 1/60 used, 59 remaining — unchanged this segment.
