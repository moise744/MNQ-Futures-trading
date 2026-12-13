# MNQ Volume-Bar Compression→Expansion Transition — Alternative-Sampling Directional Discovery Track

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.313+)
**Status:** Alternative-sampling directional discovery track for MNQ (owner-directed, 2026-09-10). Screen #7. Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

A "compression → expansion" mechanism (per the owner's own explicitly requested category), operationalized with no clean fixed-time-bar analogue: a regime TRANSITION in volume-bar FILL SPEED (not price range) — a run of consecutively SLOW-filling bars (calm regime) immediately followed by a sudden FAST-filling bar (a burst). Genuinely distinct from v22.309's own static FAST/SLOW decile split, which conditioned only on the current bar's own speed, without regard to the regime immediately preceding it.

**Mechanism, both tested equally**: CONTINUATION (genuine new impulse entering a quiet market, real follow-through) vs. REVERSAL/EXHAUSTION (a stop-hunt against thin resting liquidity that built up during the quiet period).

## 2. Construction

`scripts/mnq_volume_bar_compression_expansion_evidence_gathering.py`. Reuses `build_volume_bars()` verbatim. SLOW-regime = the trailing 5 bars' own mean duration z-score in the top tercile (per-block); EVENT = the very next bar's own duration z-score in the bottom decile (a sudden burst following that regime). Direction = sign(close − open) of the triggering bar. Forward return in volume-bar units (1/3/5 bars forward).

## 3. Result

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Development | 1 vol-bar | 493 | −0.000020 | 0.5653 (ns, reversal) |
| Development | 3 vol-bar | 493 | +0.000032 | 0.9367 (ns, continuation) |
| Development | 5 vol-bar | 493 | −0.000043 | 0.9973 (ns, reversal) |
| Validation | 1 vol-bar | 689 | +0.000055 | 0.3253 (ns, continuation) |
| Validation | 3 vol-bar | 689 | +0.000074 | 0.2060 (ns, continuation) |
| Validation | 5 vol-bar | 689 | +0.000163 | 0.1167 (ns, continuation) |

Development shows no real effect to begin with (mixed sign, best p=0.5653). Validation leans weakly continuation at all 3 horizons but never approaches significance.

## 4. Classification

**NULL** — no development-block signal to be skeptical about in the first place; not escalated (Part I §12).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
