# MNQ Opening-Hour/Closing-Hour Sweep — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.264)
**Status:** Track B, refocused on genuinely fresh OHLC-native price-structure mechanisms per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **Classified MARGINAL.**

## 1. Motivation

A within-day session-transition construction, applying `XAUUSD_ARLB1`'s own successful mechanism shape (a range set during one window, swept during a later, distinct window) to MNQ's own RTH session structure: does the FINAL hour of RTH (15:00-16:00 ET) test/sweep the range set during the FIRST hour (09:30-10:30 ET)? Genuinely distinct from the Initial Balance bias screen (v22.52, NULL, tests midpoint side, not a sweep/fade of the range itself) and from the opening-range breakout screen (v19.11, NULL, tests breaks occurring at any point during the day, not specifically the session's own final hour).

**Mechanism, named loser, both tested equally**: FADE (the session's own final-hour liquidity, thinning as institutional participants wind down for the day, sweeps stops resting just beyond the morning's own range before any genuine follow-through) vs. CONTINUATION (a genuine break of the morning's own range late in the day reflects a real net directional resolution for the session, continuing into the close).

## 2. Construction

`scripts/mnq_opening_hour_closing_hour_sweep_evidence_gathering.py`. RTH-only, pure OHLC. Opening-hour range = 09:30-10:30 ET high/low; event = the first bar in the 15:00-16:00 ET window whose own close breaks that range; forward return measured to the RTH close (a natural, session-bounded horizon). Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a real development effect that flips sign in validation

| Block | n | CONTINUATION mean (to session close) | p |
|---|---|---|---|
| Development | 633 (352 up, 281 down) | +0.000447 | **0.0067 (SIGNIFICANT)** |
| Validation | 596 (339 up, 257 down) | −0.000174 | 0.1373 (not significant) |

Development decisively favors CONTINUATION. Validation is not significant, and its own point estimate flips sign (weakly favoring FADE) rather than simply fading toward zero — a somewhat weaker outcome than a plain fade.

## 4. Classification

**MARGINAL.** A real, significant development-block effect that does not hold in validation.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
