# MNQ — ADR Consumption Exhaustion (Morning Move vs. Typical Daily Range)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.92)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_adr_consumption_exhaustion_evidence_gathering.py`

## 1. Motivation

A genuinely fresh intraday exhaustion/continuation construction: does the morning session's own price move, once it has already consumed a large fraction of the day's own typical range (a trailing 20-day Average Daily Range), predict afternoon reversal (exhaustion) or continuation (a genuine "trend day")? Distinct from every prior compression/extreme-move screen — uses a different reference frame (% of the day's own typical range already consumed by a fixed clock time) rather than a rolling z-score, swing-point level, or fixed-lookback percentile.

## 2. Mechanism (named loser, Part II §II.6)

**Reversal/exhaustion account**: once a day's own move already exceeds its typical full-day range by late morning, the move has plausibly exhausted near-term liquidity/participation, favoring afternoon mean-reversion. **Continuation/"trend day" account** (classical Market Profile terminology): an unusually large morning move reflects a genuine, still-unfolding shift that continues through the afternoon. Both tested with equal seriousness.

## 3. Construction

RTH-only, pure OHLC. ADR = trailing 20-day average daily RTH range (causal). At 11:00 ET, consumption = (cumulative range from RTH open through 11:00) / ADR. Top-decile-consumption days (per block) are eligible; forward return from 11:00 to RTH close, signed onto the morning's own net direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n eligible days | mean | p |
|---|---|---|---|
| Dev | 76 | −0.002021 | 0.1107 (reversal-leaning) |
| Val | 78 | +0.001020 | 0.2587 (continuation-leaning) |

## 5. Interpretation

**A clean null.** Neither block is significant, and the sign flips between blocks — development leans exhaustion/reversal, validation leans trend-day/continuation. A genuine event-rarity power limitation applies (only ~76-78 events per block, the top decile of an already daily-frequency sample), but the sign instability itself, not merely low power, argues against a real underlying effect at this specific reference-frame construction.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
