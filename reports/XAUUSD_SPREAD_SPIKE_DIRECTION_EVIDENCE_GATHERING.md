# XAU/USD Spread-Spike Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.156)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used).

## 1. Motivation

Continuing the fourth-independent-edge search with a genuinely fresh DATA CHANNEL, not merely a fresh price/volume construction: the corpus's own real bid/ask spread (`ask_close − bid_close`), used throughout this program for cost modeling, used here for the first time as a PREDICTIVE, quote-level microstructure feature in its own right.

**Mechanism, named loser (Part II §II.6):** an abnormal spike in the quoted spread reflects a liquidity provider widening quotes — either ahead of informed flow (favoring CONTINUATION of the spike bar's own direction) or as a symptom of transient illiquidity that lets price overshoot before correcting (favoring REVERSION). Both tested with equal seriousness.

## 2. Construction

`scripts/xauusd_spread_spike_direction_evidence_gathering.py`. Full corpus, 1-minute bars. Causal spread z-score against a trailing 500-bar rolling distribution (shifted, no lookahead); top-decile z-score defines a spread-spike event; direction = sign of that bar's own (close − open); forward 5/10/15-minute return signed onto that direction.

## 3. Gross result — a genuine, decisive two-gate pass

| Block | Horizon | n | mean (log-ret) | p | Lean |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 54,482 | −0.000017 | 0.0000 | REVERSION |
| Dev | 10m | 54,482 | −0.000023 | 0.0000 | REVERSION |
| Dev | 15m | 54,482 | −0.000021 | 0.0000 | REVERSION |
| Validation (2023-2025) | 5m | 55,881 | −0.000018 | 0.0000 | REVERSION |
| Validation | 10m | 55,881 | −0.000021 | 0.0000 | REVERSION |
| Validation | 15m | 55,881 | −0.000021 | 0.0000 | REVERSION |

Both blocks decisively significant, same sign, consistent magnitude across all three horizons, on very large samples (~55,000 events/block). This is a genuine, real magnitude finding — a spread spike does predict short-lived price reversion.

## 4. Realistic-cost check — a decisive, mechanistically-explained REJECTION

`scripts/xauusd_spread_spike_direction_cost_check.py`. Fading the spike bar's own direction (betting on the reversion), net of the corpus's own real spread at entry:

| Block | n | gross-only mean | mean real spread at entry | net mean | p | win rate |
|---|---|---|---|---|---|---|
| Dev | 54,482 | +0.031 | 0.601 | **−0.570** | 0.0000 | 22.9% |
| Validation | 55,881 | +0.054 | 0.592 | **−0.538** | 0.0000 | 28.3% |

**The gross edge (+0.03 to +0.05 price units) is real and matches the tiny log-return effect** — but the mean real spread at exactly these events (~0.60) is roughly 10-20× larger than the gross edge, because **the spread-spike EVENT is defined by an abnormally wide spread in the first place** — the trader is structurally forced to cross exactly the widened quote that defines the opportunity. Net of that unavoidable cost, both blocks are decisively, significantly negative, with a win rate well below 50%.

## 5. Classification

**Statistical existence (Question A/B): a genuine, real, well-replicated gross reversion effect exists.** **Tradability (Question C): REJECTED, decisively** — this is a structurally different kind of cost-rejection than this program's prior instances (e.g. the hourly-mark reversal, Three Soldiers/Crows): there, an exogenous, disclosed cost happened to exceed a small gross edge; here, the cost is endogenously, mechanically inflated by the very condition that defines the trading opportunity, making it essentially impossible for any execution improvement (tighter fills, faster entries) to close the gap — the cost and the signal are two views of the same underlying fact (quote-widening).

A genuinely informative negative result: quote-level microstructure information (not merely price/volume) does carry real predictive content on XAU/USD, but this particular operationalization is a textbook case of a signal whose own detection cost is structurally tied to its own existence.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
