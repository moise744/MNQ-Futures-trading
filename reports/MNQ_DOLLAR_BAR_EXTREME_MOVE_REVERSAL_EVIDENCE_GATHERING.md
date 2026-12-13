# MNQ Dollar-Bar Extreme-Move Reversal — Alternative-Sampling Directional Discovery Track

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.310+)
**Status:** Alternative-sampling directional discovery track for MNQ (owner-directed, 2026-09-10). Screen #5. Budget-free Discovery-phase screen, no variant budget consumed. **MARGINAL.**

## 1. Motivation

The DOLLAR-bar analogue of the flagship extreme-move-reversal base candidate (v19.1 time-bar, v22.308 volume-bar, both MARGINAL) — testing a genuinely different accumulation metric (price × volume, not raw contract volume). Dollar bars are theoretically preferred in the literature specifically because they are more robust to a price level that has itself changed materially over the sample (MNQ moved roughly 11,800 → 20,000+ index points across 2020-2025) — a fixed contract-volume threshold implicitly represents a smaller real economic stake per bar as price rises, while a dollar threshold does not.

**Mechanism, both tested equally**: identical account to v22.308 (REVERSAL vs. CONTINUATION).

## 2. Construction

`scripts/mnq_dollar_bar_extreme_move_reversal_evidence_gathering.py`. Reuses `build_dollar_bars()` (83,414 bars). Per-bar log return, causally z-scored against a trailing 1,100-bar window (matching v22.308's own convention for direct comparability). Top/bottom decile (per-block) = extreme-move bar. Forward return in dollar-bar units (1/3/5 bars forward).

## 3. Result

| Block | Horizon | n | r | p |
|---|---|---|---|---|
| Development | 1 dollar-bar | 8,230 | −0.0078 | 0.5247 (ns, reversal) |
| Development | 3 dollar-bar | 8,230 | −0.0220 | **0.0440 (SIGNIFICANT, reversal)** |
| Development | 5 dollar-bar | 8,230 | −0.0167 | 0.1467 (ns, reversal) |
| Validation | 1 dollar-bar | 8,376 | −0.0028 | 0.8440 (ns, reversal) |
| Validation | 3 dollar-bar | 8,376 | −0.0023 | 0.8847 (ns, reversal) |
| Validation | 5 dollar-bar | 8,376 | −0.0051 | 0.6913 (ns, reversal) |

Development leans reversal at all 3 horizons, significant at 3-bar. Validation stays correctly (reversal) signed at every horizon — no sign flip, unlike the volume-bar version (v22.308) — but never approaches significance.

## 4. Classification

**MARGINAL** — a real, significant development-block reversal effect that fades (not flips) in validation. Sign-consistent across both blocks at every horizon, a modestly cleaner shape than the volume-bar version's own full sign-flip (v22.308), but still does not clear the two-gate standard. Dollar-denominated accumulation does not qualitatively change the underlying result.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
