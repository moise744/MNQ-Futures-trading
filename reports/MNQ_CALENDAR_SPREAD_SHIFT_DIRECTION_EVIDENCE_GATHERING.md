# MNQ Calendar-Spread Shift Direction — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.239)
**Status:** Track B (owner-directed 2026-09-08/09, "continue" standing instruction 2026-09-09). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL.**

## 1. Motivation

A genuinely fresh, MNQ-specific, causal, real-time-observable data channel never tested in this program: the front-vs-next-month MNQ futures calendar spread (`data/mnq_calendar_spread_2020_2023.csv`, daily close). Mechanism-independent of both frozen candidates and of every prior Track B screen. Coverage limitation disclosed up front: the file covers only 2020-01 through 2023-12 (no 2024-2025), so a narrower within-window split was used, matching the already-established precedent for other narrow-coverage series in this program (VIX9D, SMH).

**Mechanism, named loser, both tested equally** (deliberately agnostic on the a-priori sign, since a defensible carry-cost-theory prediction requires dividend/rate assumptions this environment cannot independently verify): an abnormally large day-over-day shift in the calendar spread reflects a genuine change in relative positioning/demand between the near-term (front) and deferred (next) contract — CONTINUATION (the shift reflects fresh, front-month-specific information or positioning that also moves the underlying) vs. MEAN-REVERSION (the shift reflects a temporary curve-arbitrage dislocation, uncorrelated with or opposed to the underlying's own subsequent direction).

## 2. Construction

`scripts/mnq_calendar_spread_shift_direction_evidence_gathering.py`. The spread's raw LEVEL was deliberately not used directly — it trends strongly with the macro rate/dividend-yield backdrop across 2020-2023 (mean $59, std $80, ranging from −$18.65 to +$215.5) and jumps mechanically at each of 17 quarterly rollovers in the file — using the level would risk exactly the kind of macro-trend or roll-jump confound this program's own methodology exists to catch. Instead: the raw day-over-day CHANGE in spread_close, computed only between consecutive observations of the SAME contract pair (never across a roll — the first observation of each new pair is dropped), causally z-scored against a trailing 20-observation window. Top/bottom decile defines an extreme-shift event; forward 1/3/5-trading-day MNQ return (continuous front-month OHLCV) signed onto the spread change's own sign. Dev 2020-2021, validation 2022-2023.

## 3. Result — a clean null, with an outright sign flip at the longer horizons

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Development | 1d | 76 | +0.001590 | 0.4920 (continuation, ns) |
| Development | 3d | 76 | −0.003042 | 0.0787 (mean-reversion, ns, near-miss) |
| Development | 5d | 76 | −0.001788 | 0.4820 (mean-reversion, ns) |
| Validation | 1d | 97 | +0.000187 | 0.9500 (continuation, ns) |
| Validation | 3d | 97 | +0.001532 | 0.5167 (continuation, ns) |
| Validation | 5d | 97 | +0.003551 | 0.2373 (continuation, ns) |

No cell reaches significance in either block. Only the 1-day horizon is sign-consistent across blocks (both weakly lean continuation, neither significant); at 3d and 5d the sign flips outright between blocks (development leans mean-reversion, validation leans continuation) — a genuine inconsistency, not a fading real effect.

## 4. Classification

**NULL.** No detectable relationship between an abnormal calendar-spread shift and MNQ's own forward direction at any tested horizon.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
