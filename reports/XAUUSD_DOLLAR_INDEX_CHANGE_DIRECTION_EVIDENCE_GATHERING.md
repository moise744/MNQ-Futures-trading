# XAU/USD — Dollar Index (DTWEXBGS) Day-Over-Day Change → Forward Direction

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.90)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_dollar_index_change_direction_evidence_gathering.py`

## 1. Motivation

A genuinely fresh, fundamentally-grounded conditioning variable never tested on this active program's own track: the day-over-day change in the trade-weighted US Dollar Index (FRED DTWEXBGS) — gold's own price is denominated in USD, so dollar strength/weakness has one of the most direct, mechanical relationships to gold's own price of any macro variable tested, arguably more direct than the real-yield channel already tested (v22.87-89, mixed/null results).

## 2. Mechanism (named loser, Part II §II.6)

**Mechanical/inverse account**: dollar strength makes USD-denominated gold mechanically more expensive in other currencies, reducing non-USD demand and pressuring price; dollar weakness eases that constraint. A contrarian/already-priced-in account tested with equal seriousness. Per the staleness gate: the gold/dollar inverse relationship is widely known and could already be efficiently priced at the daily-change frequency tested here.

## 3. Construction

DTWEXBGS's own 1-day-lagged day-over-day change vs. XAU/USD's own forward 1/3/5-trading-day (NY-session) close-to-close return, signed onto the NEGATIVE of the dollar-index change's own direction (positive result = confirms the inverse account). Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Dev | 1d | 939 | +0.000042 | 0.9367 (confirms) |
| Dev | 3d | 939 | +0.000441 | 0.4973 (confirms) |
| Dev | 5d | 939 | +0.000292 | 0.7500 (confirms) |
| Val | 1d | 939 | −0.000407 | 0.1513 (contradicts) |
| Val | 3d | 937 | −0.000585 | 0.3647 (contradicts) |
| Val | 5d | 935 | −0.000903 | 0.2147 (contradicts) |

## 5. Interpretation

**A clean null.** No cell is significant, and the sign flips entirely between blocks — development weakly confirms the inverse account at all 3 horizons, validation weakly contradicts it at all 3 horizons — a genuine inconsistency, not a fade of a real effect. Consistent with the staleness gate's own expectation for a widely-known macro relationship at this short daily-change frequency.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
