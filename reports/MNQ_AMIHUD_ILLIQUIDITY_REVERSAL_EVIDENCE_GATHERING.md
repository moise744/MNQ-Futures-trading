# MNQ Amihud Illiquidity Ratio Reversal — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.161)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

Continuing the fourth-independent-edge search with strong economic motivation: the Amihud (2002) illiquidity ratio (`|return|/dollar volume`), one of the most widely-cited liquidity measures in empirical asset pricing, never tested in this program. Methodologically distinct from every prior "extreme move" screen (all of which measure magnitude relative to trailing volatility) — Amihud instead measures a price move relative to the volume/participation that produced it.

**Mechanism, named loser:** a large price move on thin volume (high Amihud ratio) reflects temporary price pressure from a small number of aggressive trades rather than broad participation, favoring REVERSAL once normal liquidity reasserts; a CONTINUATION account (thin-volume moves reflect a genuine informational surprise not yet traded against) tested with equal seriousness.

## 2. Construction

`scripts/mnq_amihud_illiquidity_reversal_evidence_gathering.py`. RTH-only, OHLC+volume, 5-minute bars. ILLIQ = `|log return| / dollar volume`, causally z-scored against a trailing 20-day rolling distribution; top-decile defines an event; direction = sign of that bar's own return; forward 5/10/15-minute return signed onto direction.

## 3. Result — a clean, decisive null

| Block | Horizon | n | mean | p | Lean |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 5,868 | +0.000020 | 0.5513 | continuation (ns) |
| Dev | 10m | 5,868 | −0.000003 | 0.8960 | reversal (ns) |
| Dev | 15m | 5,868 | +0.000006 | 0.8753 | continuation (ns) |
| Validation (2023-2025) | 5m | 5,994 | −0.000004 | 0.7873 | reversal (ns) |
| Validation | 10m | 5,994 | −0.000023 | 0.4093 | reversal (ns) |
| Validation | 15m | 5,994 | −0.000032 | 0.3493 | reversal (ns) |

No cell approaches significance at any horizon in either block, and the sign is inconsistent even within the development block across horizons — no real development-block effect to be skeptical about in the first place.

## 4. Classification

**NULL.** Decoupling price-move magnitude from the volume behind it (the Amihud construction's own distinguishing feature relative to every prior magnitude-only-by-volatility screen) does not surface a detectable directional tendency on MNQ.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
