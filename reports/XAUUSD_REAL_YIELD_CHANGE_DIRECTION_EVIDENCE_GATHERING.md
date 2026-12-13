# XAU/USD — Real Yield (DFII10) Day-Over-Day Change → Forward Direction

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.89)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_real_yield_change_direction_evidence_gathering.py`

## 1. Motivation

The real-yield (FRED DFII10) day-over-day change construction just tested on MNQ (v22.87, MARGINAL), applied to XAU/USD directly. Arguably an even more directly motivated test here than on MNQ: gold is a zero-yielding asset, so "rising real yields raise the opportunity cost of holding a non-yielding store of value" is one of the single most widely-discussed real-yield relationships in all of macro finance. Built and tested fresh — no assumption the MNQ result transfers (Part I §2/§22).

## 2. Mechanism (named loser, Part II §II.6)

Rising real yields raise the opportunity cost of holding non-yielding gold relative to real assets that do yield (TIPS specifically), pressuring gold; falling real yields ease it. A contrarian/already-priced-in account tested with equal seriousness. Per the staleness gate: this is arguably THE most publicly-discussed gold-macro relationship, so a null result would not be surprising despite (or because of) its strong theoretical grounding.

## 3. Construction

Identical to the MNQ version — DFII10's own 1-day-lagged day-over-day change vs. XAU/USD's own forward 1/3/5-trading-day (NY-session) close-to-close return, signed onto the yield change's own direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Dev | 1d | 858 | +0.000386 | 0.1927 (contradicts) |
| Dev | 3d | 858 | +0.000379 | 0.5680 (contradicts) |
| Dev | 5d | 858 | +0.000947 | 0.3080 (contradicts) |
| Val | 1d | 863 | +0.000174 | 0.6567 (contradicts) |
| Val | 3d | 862 | −0.000093 | 0.7747 (confirms) |
| Val | 5d | 860 | −0.000100 | 0.9780 (confirms) |

## 5. Interpretation

**A clean null, and genuinely inconsistent with the classic account.** No cell is significant. Development leans the OPPOSITE direction from the widely-cited opportunity-cost account at all 3 horizons (though not significantly so); validation is mixed (1d contradicts, 3d/5d weakly confirms but with negligible magnitude). Unlike MNQ's own real-yield screen (v22.87, MARGINAL, 6/6 sign-consistent), XAU/USD shows no such consistency here.

**A genuinely informative negative result for one of macro finance's most famous relationships.** At the specific timescale and construction tested (1-day-lagged daily change, 1/3/5-day forward return), the simple real-yield-change-vs-gold relationship does not show up detectably in this sample — consistent with this being a slower-moving, more regime-dependent relationship (often discussed over months/years, e.g. 2022's real-yield spike vs. gold's own multi-month behavior) rather than a short-horizon daily predictor, or simply already efficiently priced at this frequency.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
