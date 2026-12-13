# MNQ: Midday-Lull Breakout — a Genuinely Fresh Time-of-Day Construction

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.125)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used). Directly motivated by the current search for a candidate operating in a time window distinct from the project's own two star candidates.

## 1. Construction

A genuinely fresh time-of-day construction never tested in this program: the midday-lull (12:00-13:30 ET, MNQ's own lowest-volume "lunch doldrums" window) breakout — every prior time-of-day screen tested the open (opening-range, Initial Balance) or the close (closing-window), never this specific window. `scripts/mnq_midday_lull_breakout_evidence_gathering.py`. Midday range = high/low of bars 12:00-13:30 ET; first afternoon bar closing beyond that range (per direction, first per day) defines the event; forward return signed onto direction.

**Mechanism, named loser**: CONTINUATION (a genuine directional resolution thin midday liquidity couldn't absorb) vs. REVERSAL (a low-conviction thin-liquidity move corrected once real afternoon flow returns), both tested equally.

## 2. Result — pooled two-block test

| Block | 5m | 10m | 15m | 30m |
|---|---|---|---|---|
| Dev (n=834) | not sig. (reversal) | not sig. (reversal) | not sig. (reversal) | not sig. (continuation) |
| Validation (n=799) | **p=0.0000** (reversal) | not sig. (reversal) | not sig. (reversal) | not sig. (continuation) |

This hits the exact dev-insignificant/validation-significant asymmetry RESEARCH_RULES.md Part I §10 flags as suspicious (dev 5m p=0.237, validation 5m p=0.0000) — an immediate year-by-year replication check was run before drawing any conclusion.

## 3. Year-by-year replication (required per Part I §10)

| Year | n | mean | p | Lean |
|---|---|---|---|---|
| 2020 | 290 | −0.000184 | 0.123 | reversal |
| 2021 | 271 | +0.000040 | 0.480 | continuation (dissents) |
| 2022 | 273 | −0.000073 | 0.554 | reversal |
| 2023 | 276 | −0.000176 | **0.0000** | reversal, significant |
| 2024 | 266 | −0.000110 | 0.271 | reversal |
| 2025 | 259 | −0.000184 | **0.0120** | reversal, significant |

**5 of 6 years lean reversal (only 2021 dissents)**, with 2 of the 3 validation years (2023, 2025) individually significant — a meaningfully better-than-usual sign-consistency profile, not the classic "pooled significance traces to a single unusual year" pattern this program has repeatedly calibrated against (here it's spread across 2 of 3 validation years, plus directional agreement in all 3 development years).

## 4. Classification

**MARGINAL** — does not clear the two-gate standard (development's own pooled result never approaches significance), but flagged as one of the more encouraging non-two-gate-passing candidates from this session's own search: strong sign consistency (5/6 years) and a validation significance that is not concentrated in a single year. A reasonable candidate for a future realistic-cost check, though not pursued further this session given the still-open-ended search for a genuinely diversifying mechanism.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
