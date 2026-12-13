# MNQ Prior-Day VWAP Heavy-Volume Absorption — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.260)
**Status:** Track B, refocused on genuinely fresh OHLC-native price-structure mechanisms per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A genuinely fresh reference LEVEL, directly following `MNQ_CAA1`'s own successful heavy-volume-absorption-test template (v22.6-11): yesterday's own COMPLETED session VWAP (a single, volume-weighted "fair value" scalar), never before used as a static reference level for the following day — distinct from `MNQ_CAA1` itself (prior-day HIGH/LOW extremes) and from the already-tested today's-own-still-forming intraday VWAP deviation screens (v22.25/49/113/114, all NULL/MARGINAL, none of which use a completed prior day's VWAP as a level for a new day).

**Mechanism, named loser, both tested equally** (mirroring `MNQ_CAA1`'s own two-hypothesis journey): FADE (a successfully-defended consensus price) vs. CONTINUATION (the early stage of a genuine re-pricing away from yesterday's own consensus).

## 2. Construction

`scripts/mnq_prior_day_vwap_absorption_evidence_gathering.py`. RTH-only, pure OHLC+volume. Yesterday's own VWAP computed from RTH volume and typical price; tolerance = 10% of yesterday's own RTH range (matching `MNQ_CAA1`'s own convention); high volume = top tercile of a causal 20-day volume ratio; a test bar's own high (low) comes within tolerance of the level without crossing it. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a clean null, sign-consistent but nowhere close to significance

| Block | Horizon | n | FADE mean | p |
|---|---|---|---|---|
| Development | 5m | 818 | −0.000010 | 0.9587 |
| Development | 10m | 818 | −0.000088 | 0.3673 |
| Development | 15m | 817 | −0.000066 | 0.4273 |
| Validation | 5m | 836 | −0.000009 | 0.7613 |
| Validation | 10m | 836 | −0.000080 | 0.2227 |
| Validation | 15m | 836 | −0.000091 | 0.2673 |

(CONTINUATION is the exact mirror of FADE by construction.) Fade-leaning at 10m/15m in both blocks, no sign flip — but no cell approaches significance anywhere.

## 4. Classification

**NULL.** Unlike the prior RTH day's own high/low, yesterday's own completed session VWAP does not show a detectable absorption/continuation tendency at these thresholds — informative about the scope of `MNQ_CAA1`'s own mechanism, further reinforcing that its own edge is specific to the prior-day extreme levels particularly, not a generic property of any objectively-defined prior-day reference (consistent with the already-established level-generalization findings, v22.23/24, v22.244).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
