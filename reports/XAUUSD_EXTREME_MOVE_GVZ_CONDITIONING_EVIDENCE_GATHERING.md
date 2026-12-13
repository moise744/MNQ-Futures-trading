# XAU/USD Extreme-Move Reversal — GVZ Regime Conditioning — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.250)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL for the discrimination hypothesis.**

## 1. Motivation

A fresh conditioning of the XAU/USD track's own very first Discovery-phase screen (extreme-move reversal, v20.8, MARGINAL) using the just-validated GVZ magnitude classifier (v22.249, PROMISING/EXPLORATORY) — a genuinely new regime variable never used as a conditioning dimension on this base candidate before (distinct from the already-tested session-comparison conditioning, v20.16, also MARGINAL). Not a rescue of the closed MARGINAL result — an independently-motivated new question about which regime the effect concentrates in, both regimes reported regardless of outcome.

**Mechanism, named loser, both tested equally**: HIGH-GVZ (elevated gold-options fear/hedging demand) plausibly reflects a more fragile, exhaustion-prone state where an extreme move is more likely a blow-off that reverses; LOW-GVZ (calm, complacent conditions) plausibly reflects a state where an extreme move is more likely to reflect genuine, still-unfolding information that continues.

## 2. Construction

`scripts/xauusd_extreme_move_gvz_conditioning_evidence_gathering.py`. Reuses the identical frozen construction from the parent screen (v20.8) verbatim; GVZCLS's own level, 1-business-day-lagged, terciled within each block (only HIGH and LOW terciles compared, MID excluded, matching this program's own established convention).

## 3. Result — no discrimination; both regimes track the base candidate's own already-known shape

| Block | Regime | Horizon | n | r | p |
|---|---|---|---|---|---|
| Development | LOW-GVZ | 5m/10m/15m | 6,824 | −0.046/−0.028/−0.023 | 0.0000/0.0153/0.0433 (all SIG, reversal) |
| Development | HIGH-GVZ | 5m/10m/15m | 6,801 | −0.051/−0.045/−0.038 | 0.0000/0.0000/0.0000 (all SIG, reversal) |
| Validation | LOW-GVZ | 5m/10m/15m | 6,773 | +0.009/+0.014/+0.015 | 0.514/0.286/0.266 (ns) |
| Validation | HIGH-GVZ | 5m/10m/15m | 6,779 | +0.002/+0.006/−0.001 | 0.796/0.568/0.979 (ns) |

**Development**: both regimes significant reversal-leaning at every horizon — HIGH-GVZ shows a modestly larger effect size, but LOW-GVZ is also decisively significant, so GVZ does not isolate a "works" vs. "doesn't work" regime in development. **Validation**: neither regime is significant anywhere — the effect fades identically regardless of GVZ regime, exactly mirroring the base, unconditioned candidate's own already-known MARGINAL shape (v20.8: development decisive, validation fades to zero).

## 4. Classification

**NULL for the discrimination hypothesis.** GVZ does not identify a meaningfully different reversal tendency than pooling all extreme moves together — joins clustering-ratio (v22.2, v22.5) and volatility-level/skewness (v19.14, v22.23) as regime variables that fail to discriminate this same base candidate. Does not alter v20.8's own pooled MARGINAL classification, which stands unchanged.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
