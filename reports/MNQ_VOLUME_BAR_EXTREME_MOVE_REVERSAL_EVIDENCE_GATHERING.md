# MNQ Volume-Bar Extreme-Move Reversal — Alternative-Sampling Directional Discovery Track

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.307+)
**Status:** Alternative-sampling directional discovery track for MNQ (owner-directed, 2026-09-10). Screen #2. Budget-free Discovery-phase screen, no variant budget consumed. **MARGINAL.**

## 1. Motivation

The volume-bar analogue of this program's own single most-tested base candidate (v19.1, extreme 5-minute-return-z-score reversal, MARGINAL) — does an unusually large per-volume-bar return, sampled in activity time rather than clock time, show a cleaner reversal/continuation signature than the original time-bar version?

**Mechanism, both tested equally**: REVERSAL (late entrants chasing an aggressive, activity-dense move are the structurally slow counterparty) vs. CONTINUATION (genuine information-driven move, under-reaction).

## 2. Construction

`scripts/mnq_volume_bar_extreme_move_reversal_evidence_gathering.py`. Reuses `build_volume_bars()` from v22.307 verbatim (83,108 total bars). Per-bar log return, causally z-scored against a trailing 1,100-volume-bar window (≈20 trading days at ~55 bars/day). Top/bottom decile (computed per-block) = extreme-move bar. Forward return measured in volume-bar units (1/3/5 bars forward). Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | r | p |
|---|---|---|---|---|
| Development | 1 vol-bar | 8,224 | −0.0193 | 0.1313 (ns, reversal) |
| Development | 3 vol-bar | 8,224 | −0.0353 | **0.0053 (SIGNIFICANT, reversal)** |
| Development | 5 vol-bar | 8,224 | −0.0215 | 0.0613 (ns, reversal, near-miss) |
| Validation | 1 vol-bar | 8,322 | +0.0063 | 0.6300 (ns, continuation) |
| Validation | 3 vol-bar | 8,322 | +0.0020 | 0.9140 (ns, continuation) |
| Validation | 5 vol-bar | 8,322 | +0.0038 | 0.7260 (ns, continuation) |

Development leans reversal at all 3 horizons, significant at 3-bar and a near-miss at 5-bar. Validation fully sign-flips to continuation at every horizon, none significant.

## 4. Classification

**MARGINAL** — a real, statistically significant development-block reversal effect that does not survive validation (a full sign flip, not merely a fade) — the same recurring shape already extensively documented for the underlying time-bar base candidate (v19.1). Volume-bar sampling produced a real, individually-significant development-block cell that the original 1-minute-bar version did not clear at any horizon in development at the same significance level — a modestly more encouraging development-block shape — but does not resolve the validation-stage instability that has characterized this base mechanism across every representation tried so far (time bars, and now volume bars).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
