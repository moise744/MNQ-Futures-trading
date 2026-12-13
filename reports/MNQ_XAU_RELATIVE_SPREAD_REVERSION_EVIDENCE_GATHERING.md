# MNQ/XAU-USD Relative-Performance Spread Reversion — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.220)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. No variant budget consumed.

## 1. Motivation

A fresh cross-instrument pairs/spread-reversion test between MNQ and XAU/USD, genuinely distinct from the already-tested "risk-off contagion" screen (v22.140, NULL, which tested whether an extreme move in ONE instrument predicts the OTHER's own forward return). This screen instead asks whether an extreme divergence between the two instruments' own same-day returns (a relative-performance "spread") tends to re-narrow over the following day — a classical pairs-trading/relative-value mean-reversion question, never asked on this pairing before.

**Mechanism, named loser, both tested equally**: REVERSION account (a same-day divergence extreme relative to the pair's own recent joint history reflects a temporary, idiosyncratic imbalance that relative-value/basket flows correct) vs. CONTINUATION account (an extreme divergence reflects a genuine regime shift — e.g. a real growth-vs-safe-haven rotation — that persists).

**Cross-asset independence disclosure (Part I Sec 22)**: this treats the PAIR itself as the object of study, not pooling either instrument's own return series to inflate either one's own sample size; a positive result here would require its own dedicated future work before being converted into a strategy on either instrument alone.

## 2. Construction

`scripts/mnq_xau_relative_spread_reversion_evidence_gathering.py`. Daily. MNQ full-RTH-session return and XAU/USD full-NY-session return, aligned on the same UTC calendar date. spread = MNQ_ret − XAU_ret, causally z-scored against a trailing 60-day rolling distribution. Extreme-decile spread day defines the event; forward target = the raw level of the following day's own spread, signed onto the negative of today's own spread sign.

## 3. A significant methodological catch, disclosed before trusting any result

**An earlier draft of this screen used `next_spread − spread` (the CHANGE in the spread) as the forward target — and it produced a strikingly decisive, but entirely spurious, two-gate pass**: development mean=+0.019347, p=0.0000; validation mean=+0.021514, p=0.0000. Both blocks appeared to confirm reversion decisively.

**This was a textbook regression-to-the-mean artifact, not a genuine finding.** Conditioning `next_spread − spread` on an already-selected EXTREME value of `spread` mechanically manufactures an apparent "reversion" signal: if `next_spread` is close to independent of today's own already-extreme value c, then `E[next_spread − spread | spread=c] ≈ E[next_spread] − c ≈ −c` — a large, statistically "significant" effect purely from subtracting an extreme baseline off an unrelated next value, regardless of whether `next_spread` itself carries any real predictive information at all.

**Fixed by testing the raw level of `next_spread` directly** — the same construction convention used by every other "extreme X predicts forward Y" screen in this program (never a "extreme X predicts the CHANGE from X to Y" construction, which this catch shows is a live trap). Both the flawed and corrected versions are shown side by side below for full transparency.

| Block | n | Flawed (`spread_change`) mean, p | Corrected (`next_spread` level) mean, p |
|---|---|---|---|
| Development | 144 | +0.019347, p=0.0000 (SIG) | −0.000380, p=0.6613 (ns) |
| Validation | 156 | +0.021514, p=0.0000 (SIG) | +0.002156, p=0.0760 (ns) |

## 4. Result (corrected construction)

| Block | n | mean | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 144 | −0.000380 | 0.6613 | Continuation (ns) |
| Validation (2023-2025) | 156 | +0.002156 | 0.0760 | Reversion (ns, near-miss) |

The sign flips between blocks; neither approaches significance (validation is a near-miss but does not clear it).

## 5. Classification

**NULL.** Once correctly constructed, no genuine relative-spread reversion (or continuation) effect is detectable in either block. Does not clear this program's own bar for MARGINAL.

**A generalizable caution for all future screens, worth carrying forward explicitly**: any construction predicting a CHANGE from an already-selected extreme baseline (rather than the raw forward level) must be checked for this exact regression-to-the-mean artifact before any result is trusted — this is a distinct, previously undocumented failure mode from every other construction bug already caught in this program (lookahead, stale/zero-volume bars, timezone mismatches, degenerate thresholds).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
