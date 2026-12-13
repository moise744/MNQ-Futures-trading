# MNQ Volume-Bar Acceptance vs. Rejection — Alternative-Sampling Directional Discovery Track

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.314+)
**Status:** Alternative-sampling directional discovery track for MNQ (owner-directed, 2026-09-10). Screen #8. Budget-free Discovery-phase screen, no variant budget consumed. **MARGINAL for the underlying reversal tendency; NULL for the acceptance/rejection discrimination hypothesis.**

## 1. Motivation

An "acceptance vs. rejection" mechanism (per the owner's own explicitly requested category): a bar that sets a fresh N-volume-bar extreme, classified by where its own close lands within its own range. A strong, directional close near the new extreme ("acceptance") vs. a weak close back toward the middle/opposite side ("rejection" — a softer signal than the already-tested outright failed breakout, v22.310, where the close falls back inside the prior channel entirely).

**Mechanism, both tested equally for both close-quality regimes**: CONTINUATION vs. REVERSAL.

## 2. Construction

`scripts/mnq_volume_bar_acceptance_rejection_evidence_gathering.py`. Reuses `build_volume_bars()` verbatim. Rolling 20-volume-bar channel, shifted 1 bar. A fresh-extreme bar = closes beyond the channel (a genuine held break). Close-location-value (CLV) relative to the new extreme; STRONG-close (top tercile, per-block) = acceptance; WEAK-close (bottom tercile) = rejection. Forward return in volume-bar units, signed onto the break's own direction.

## 3. Result

**STRONG-close (acceptance) subset**:

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Development | 1 vol-bar | 2,247 | −0.000001 | 0.9367 (ns) |
| Development | 3 vol-bar | 2,247 | −0.000206 | **0.0060 (SIGNIFICANT, reversal)** |
| Development | 5 vol-bar | 2,247 | −0.000211 | 0.0680 (ns, reversal near-miss) |
| Validation | 1 vol-bar | 2,175 | −0.000030 | 0.2940 (ns, reversal) |
| Validation | 3 vol-bar | 2,175 | +0.000008 | 0.7993 (ns, continuation) |
| Validation | 5 vol-bar | 2,175 | −0.000005 | 0.8980 (ns, reversal) |

**WEAK-close (rejection) subset**:

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Development | 1 vol-bar | 2,247 | −0.000086 | **0.0440 (SIGNIFICANT, reversal)** |
| Development | 3 vol-bar | 2,247 | −0.000141 | 0.0693 (ns, reversal near-miss) |
| Development | 5 vol-bar | 2,247 | −0.000058 | 0.4540 (ns, reversal) |
| Validation | 1 vol-bar | 2,176 | −0.000004 | 0.9993 (ns, reversal) |
| Validation | 3 vol-bar | 2,176 | −0.000012 | 0.8387 (ns, reversal) |
| Validation | 5 vol-bar | 2,176 | −0.000028 | 0.7220 (ns, reversal) |

Both subsets show a real, significant development-block reversal effect (STRONG at 3-bar, WEAK at 1-bar) — **no clean discrimination between the two close-quality regimes**. Both fade to non-significance in validation, with only one negligible sign flip (STRONG-close, 3-bar validation).

## 4. Classification

**MARGINAL for the underlying "fresh volume-bar extreme tends to mean-revert" tendency** — a real, replicated-in-shape (both subsets, both leaning the same direction in development) but validation-fading effect. **NULL for the acceptance-vs-rejection discrimination hypothesis specifically** — close-location quality at the breaking bar does not separate a stronger or weaker reaction, echoing the identical discrimination-fails texture already documented for the A/D-line-divergence (v22.29) and raw-volume-divergence (v22.173) screens on 1-minute time bars — a third, cross-representation confirmation that this program's own "any fresh extreme mean-reverts a little" finding is a general property largely independent of how the extreme was confirmed.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
