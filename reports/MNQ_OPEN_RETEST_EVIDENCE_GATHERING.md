# MNQ — Retest of the RTH Day's Own Opening Price

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.61)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_open_retest_evidence_gathering.py`

## 1. Motivation

A genuinely fresh candidate: the RTH day's own opening price as a level to be retested later in the session. The opening price is a widely-referenced intraday bias marker for discretionary traders, but had never been tested in this program as a discrete level revisited intraday — every prior level test used the prior day's high/low, the overnight high/low, a swing point, a round number, or a volume-weighted level (POC), never today's own open specifically.

## 2. Mechanism and named loser (Part II §II.6)

**Failed-retest-continues account**: if price moves away from the open, retests it, and is rejected, that confirms the day's own directional bias is intact — counter-trend participants who faded the original move are the losing side. **Retest-holds-reverses account**: the open is a psychologically salient level; a genuine break back through it could confirm the original move has exhausted, with trend-following participants now the losing side.

## 3. Construction

RTH-only, pure OHLC. For each day, track the first move away from the open (at least 0.1% of the open price, filtering immaterial noise). The first bar that returns to within 0.05% of the open defines the retest event. Forward return signed onto the *original* move's own direction (positive = failed retest/continuation, negative = retest holds/reversal). Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Dev | 625 (321 up/304 down) | −0.000060 (0.33) | −0.000020 (0.91) | −0.000156 (0.15) |
| Val | 632 (312 up/320 down) | +0.000046 (0.32) | +0.000026 (0.91) | +0.000105 (0.29) |

## 5. Interpretation

**A clean null.** No cell approaches significance at any horizon in either block. The sign flips entirely between blocks — development leans reversal (retest holds) at all three horizons, validation leans continuation (failed retest) at all three — a genuine inconsistency, not a fade of a real effect.

**Classified NULL.** The RTH day's own opening price does not show a detectable reaction when retested intraday, in either direction.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
