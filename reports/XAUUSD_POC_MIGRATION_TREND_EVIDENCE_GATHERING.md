# XAU/USD Point-of-Control Multi-Day Migration Trend — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.175)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

A genuinely fresh cross-instrument test of the just-tested MNQ POC migration-trend screen (v22.174, MARGINAL) — built fresh, independently, per Part I §2/§22's own cross-asset-independence requirement, no assumption the MNQ result transfers. Neither the POC level-crossing question nor the migration-trend question has ever been tested on XAU/USD before this screen.

**Data-scope disclosure (Part I §3)**: XAU/USD's own volume is Dukascopy's broker-specific tick-derived measure, not a consolidated market-wide tape — labeled `OHLC+volume(broker-specific)` throughout.

**Mechanism, named loser, both tested equally**: identical framing to the MNQ screen — GENUINE VALUE-SHIFT/CONTINUATION vs. SNAP-BACK/MEAN-REVERSION.

## 2. Construction

`scripts/xauusd_poc_migration_trend_evidence_gathering.py`. NY-session daily bars; coarse volume-profile POC per day (typical price binned into $0.50 buckets, chosen fresh for gold's own price scale); 3-day-consistent migration event (identical definition to the MNQ screen); target = following day's own close-to-close return, signed onto migration direction.

## 3. Result

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 206 | +0.000246 | 0.720 | Continuation (ns) |
| Validation (2023-2025) | 225 | −0.000513 | 0.503 | Snap-back (ns) |

No significance in either block, and the sign flips entirely between blocks — the mechanism does **not** replicate on XAU/USD.

## 4. Classification

**NULL.** MNQ's own effect (already only MARGINAL, not two-gate-passing) does not generalize to a second instrument — informative about scope, not evidence against MNQ's own finding, which stands unchanged.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
