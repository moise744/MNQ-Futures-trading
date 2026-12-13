# MNQ: Does the Activity-Clustering Regime Explain the Lag-1 Autocorrelation's Own Sign Instability?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.119)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

The sign-only lag-1 return autocorrelation (v19.20) showed a decisive CONTINUATION signal in development (p=0.0000, huge sample) that fully REVERSED to significant REVERSAL in validation — a genuine, well-powered sign flip. This screen tests whether the already-validated activity-clustering-ratio classifier (v22.1) explains that instability — motivated by the current search for a genuinely high-frequency, regime-stable, small-edge mechanism that could produce a smoother monthly P&L profile than the project's own existing lower-frequency candidates (per the owner's own new monthly-consistency deployment bar). `scripts/mnq_lag1_autocorr_clustering_regime_evidence_gathering.py`.

**Pre-registered prediction, per the book's own theoretical account** (Bouchaud et al., synthesized v22.0): "tit-for-tat" resilient liquidity is the market's own default (favoring reversal), while a bursty/near-critical regime (elevated clustering ratio) favors self-reinforcing continuation instead — predicting LOW-clustering bars lean reversal, HIGH-clustering bars lean continuation.

## 2. Result

| Tercile | Dev | Validation |
|---|---|---|
| LOW clustering (calm) | +0.0000117, p=0.0000, **continuation** | −0.0000031, p=0.0070, **reversal** |
| MID clustering | +0.0000065, p=0.0010, continuation | −0.0000028, p=0.114, reversal (n.s.) |
| HIGH clustering (bursty) | +0.0000131, p=0.0000, **continuation** | −0.0000003, p=0.946, reversal (n.s., ≈0) |

**The prediction is NOT supported, and if anything the ordering is the opposite of predicted**: development leans continuation uniformly across ALL THREE terciles (not concentrated in HIGH as predicted); validation leans reversal uniformly across all three, with the reversal effect actually STRONGEST in LOW clustering (the tercile predicted to favor reversal least strongly is where it's clearest) and weakest/vanishing in HIGH clustering (predicted to favor continuation, showing neither sign clearly, p=0.946).

## 3. Interpretation and classification

**NULL for the discrimination hypothesis.** The sign flip documented in v19.20 persists essentially UNIFORMLY across every clustering-ratio tercile — the activity-clustering regime does not explain the instability at all; whatever drove development toward continuation and validation toward reversal is a period/block-level effect uncorrelated with this particular regime variable. Does not alter v19.20's own NULL classification for the underlying lag-1 candidate, which stands unchanged.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
