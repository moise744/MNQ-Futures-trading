# MNQ — Prior-Day Point of Control (POC) Crossing: Magnet or Continuation?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.46)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_poc_crossing_evidence_gathering.py`

## 1. Motivation

A genuinely different construction from every prior level-based screen in this program: the prior RTH day's own Point of Control (POC) — a core Market Profile / Auction Market Theory concept, the price level with the most volume traded. Every prior level test (prior-day high/low, overnight high/low, swing points, round numbers) used a pure price extreme or a fixed grid; POC is a volume-weighted "consensus fair value" level that can sit anywhere within the prior day's own range, not necessarily near either extreme.

## 2. Mechanism and named loser (Part II §II.6)

**Magnet/reversion account**: POC represents the price at which the broadest participant consensus occurred — a genuine fair-value anchor that price is drawn back toward when it drifts away, with participants who chased price away from consensus value the structurally over-extended, losing side. **Continuation account**: a genuine break away from yesterday's own consensus value reflects a real shift in the market's collective view of fair value, which should continue as new information gets fully priced in. Both tested with equal seriousness.

## 3. Construction

Each RTH day's own volume profile approximated by binning 1-minute typical price ((H+L+C)/3) into 5-point buckets weighted by that bar's own volume — a coarse but standard approximation given only OHLCV bars, no true tick-by-tick volume-at-price. The bucket with the most cumulative volume is that day's own POC. The first bar on the following day whose range crosses the prior day's own POC (relative to the day's own opening side of it) defines a crossing event, mirroring this program's own established prior-day-level breakout convention (Phase A screen 5, v19.5). Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) |
|---|---|---|---|---|
| Dev | 422 | −0.000118 (0.2467) | −0.000115 (0.3200) | −0.000138 (0.2573) |
| Val | 422 | +0.000021 (0.6067) | −0.000047 (0.4887) | +0.000057 (0.6207) |

## 5. Interpretation

**A clean null.** Development leans weakly toward the magnet/reversion account at all three horizons, but never approaches significance (closest, 15m, p=0.257) — a real but far weaker lean than most of this program's other "real dev effect" screens. Validation is essentially flat and inconsistently signed (flipping to continuation at 5m and 15m, reversion at 10m). Neither the magnet nor the continuation account is supported.

**Classified NULL.** A well-motivated, structurally novel construction (the first volume-weighted, non-price-extreme reference level tested in this program) that nonetheless shows no detectable directional relationship — a genuinely informative negative result about the scope of level-based constructions generally, not merely another failed variant of an already-exhausted idea.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
