# MNQ — Intraday VWAP Deviation: Reversion or Continuation?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.24)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_vwap_deviation_evidence_gathering.py`

## 1. Motivation

After `MNQ_CAA1`'s own line of inquiry closed with five independent conditioning attempts and two independent level-generalization replications, all NULL, this program's own anti-fishing discipline (Part I §12) counsels against a sixth cut of the same candidate. This screen instead opens a genuinely fresh mechanism-inventory angle, distinct in kind from everything tested so far: every prior level-based screen in this program (prior-day high/low, overnight high/low, a fractal swing point, round numbers) used a **static** reference level, fixed for the duration of the window it applies to. This screen tests a **dynamic**, continuously-updating intraday reference instead — the session's own volume-weighted average price (VWAP).

## 2. Mechanism and named loser (Part II §II.6)

VWAP is not merely a technical indicator — it is a widely used **institutional execution benchmark**. A substantial share of algorithmic order flow (VWAP-slicing execution algorithms) is explicitly programmed to keep a parent order's own average fill close to the day's own VWAP, buying more aggressively below it and less aggressively above it (for a buy program) as the session progresses. This gives a concrete, falsifiable **reversion** account: a large extension away from VWAP plausibly reflects a transient order-flow imbalance that VWAP-benchmarked execution flow is structurally incentivized to lean against, providing liquidity for a reversion back toward the day's own average. The **continuation** account is equally plausible and tested with equal seriousness: a large VWAP deviation may instead reflect a genuine, still-unfolding directional imbalance that liquidity-following flow accentuates rather than fades. This screen does not assume which side wins — both outcomes are pre-registered as informative.

## 3. Construction

RTH-only, OHLC+volume (MNQ's own exchange-reported volume, used freely per Part I §3). VWAP computed causally within each trading day: typical price = (H+L+C)/3, cumulative volume-weighted from the session's own open through the current bar only (resets each day, no cross-day carryover, no lookahead). Bar-level deviation in points = close − VWAP. Normalized via a z-score against a trailing 20-**day** rolling average of the daily deviation standard deviation, itself shifted by one day so a given day's own still-forming distribution never normalizes its own bars. Extreme-decile deviation (top/bottom 10%) defines the event; forward 5/10/15-minute log-return signed onto the deviation's own direction (positive = trading above VWAP). Standard dev 2020-2022 / validation 2023-2025 split, applied from this first run.

## 4. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) |
|---|---|---|---|---|
| Dev | 58,116 | −0.000019 (0.2613) | −0.000024 (0.4420) | −0.000017 (0.7053) |
| Val | 59,409–59,424 | +0.000012 (0.4160) | +0.000025 (0.3547) | +0.000032 (0.4047) |

No cell significant at any horizon in either block. Development leans (not significantly) toward reversion at all three horizons; validation leans (not significantly) toward continuation at all three horizons — a full sign flip between blocks, not a fade of a real effect.

## 5. Interpretation

**A clean, decisive null, well-powered rather than underpowered.** With n≈58,000–59,000 events per block — among the largest samples this program has produced for any single screen — the complete absence of significance combined with a full cross-block sign flip is a materially more decisive negative result than a marginal same-signed near-miss would have been. There is no meaningful unconditional directional tendency, in either direction, following an extreme intraday deviation from VWAP.

This does not contradict the VWAP-execution mechanism story outright — it is possible any such effect is conditional (specific to particular volume regimes, times of day, or deviation magnitudes beyond what a simple decile split captures) rather than present unconditionally. Per this program's own established discipline (Part I §12), that is not pursued as an immediate follow-up cut of this same construction; it is recorded as an open, undeveloped possibility rather than chased post-hoc.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
