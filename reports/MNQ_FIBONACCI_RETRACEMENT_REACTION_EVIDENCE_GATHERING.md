# MNQ — 61.8% Fibonacci Retracement Reaction (Bounce vs. Break-Through)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.72)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_fibonacci_retracement_reaction_evidence_gathering.py`

## 1. Motivation

A genuinely fresh, classical technical-analysis construction never tested in this program: reaction at the 61.8% ("golden ratio") Fibonacci retracement level of the most recent confirmed swing leg — one of the most widely used discretionary tools in retail technical analysis. Per the staleness gate (Part II §II.7), a strong prior expectation of a null result applies, disclosed here before any result was seen. Reuses the already-tested K=3 fractal swing-point detector verbatim (Phase B screen 1, v19.6/v19.7/v19.8) as the source of confirmed swing highs/lows.

## 2. Mechanism (named loser, Part II §II.6)

**Bounce account**: enough discretionary traders watch the 61.8% retracement level that it becomes a genuine, self-fulfilling area of renewed buying/selling interest, resuming the original swing leg's own direction, with traders who chase the retracement itself the losing side. **Break-through account**: the level carries no genuine informational content, and a retracement reaching it is just as likely to continue past it. Both tested with equal seriousness.

## 3. Construction

RTH-only, pure OHLC. The K=3 fractal swing detector's own tracked levels define the current "leg" — whichever of the last confirmed swing high/low was set more recently sets the leg's own direction. The 61.8% retracement level of that leg is computed from the leg's high/low. An event fires the first time price (intrabar) reaches that level while the leg remains current. Forward return signed onto the original leg's own direction (positive = bounce-consistent). Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Horizon | n | mean signed ret | p |
|---|---|---|---|---|
| Dev | 5m | 37,041 | +0.000016 | **0.0233** |
| Dev | 10m | 37,041 | +0.000022 | **0.0113** |
| Dev | 15m | 37,041 | +0.000012 | 0.2120 |
| Val | 5m | 37,437 | −0.000004 | 0.5627 |
| Val | 10m | 37,437 | −0.000001 | 0.9340 |
| Val | 15m | 37,437 | −0.000002 | 0.8927 |

## 5. Interpretation

**A real, small development-block effect that fully fades in validation.** Development shows a significant bounce lean at 5m and 10m — small in magnitude (1.6–2.2 basis points) but statistically real on a large sample (n=37,041). Validation shows no significant cell anywhere, with the sign flipping toward break-through (though the point estimates are themselves essentially zero, not a confident break-through signal — closer to noise than a genuine reversal of the mechanism). This is the recurring "real dev effect, validation fades" shape extensively documented across this program.

**Classified MARGINAL** — consistent with the staleness gate's own expectation for one of the most widely-known discretionary technical tools. Not escalated further.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
