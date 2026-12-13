# MNQ BVC-Imbalance-Bar Extreme-Move Reversal — Alternative-Sampling Directional Discovery Track

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.311+)
**Status:** Alternative-sampling directional discovery track for MNQ (owner-directed, 2026-09-10). Screen #6 — completes the 3-way bar-type comparison. Budget-free Discovery-phase screen, no variant budget consumed. **MARGINAL.**

## 1. Motivation

The BVC-imbalance-bar analogue of the flagship extreme-move-reversal base candidate, completing the 3-way comparison across every genuinely-constructible bar type (volume v22.308, dollar v22.311, BVC-imbalance here). Imbalance bars sample specifically on ONE-SIDED pressure (net signed volume), not merely total activity — a bar closes faster when order flow is lopsided, regardless of overall volume, a qualitatively different sampling logic than volume/dollar bars, and arguably the theoretically closest representation yet to the "aggressive order flow" mechanism this candidate has always been named for.

**Mechanism, both tested equally**: identical account to v22.308/v22.311 (REVERSAL vs. CONTINUATION).

## 2. Construction

`scripts/mnq_bvc_imbalance_bar_extreme_move_reversal_evidence_gathering.py`. Reuses `build_bvc_imbalance_bars()` (79,138 bars — the disclosed BVC-based signed-volume proxy, module docstring). Same z-score/decile/forward-return framework as v22.308/v22.311.

## 3. Result

| Block | Horizon | n | r | p |
|---|---|---|---|---|
| Development | 1 imb-bar | 7,840 | −0.0429 | **0.0020 (SIGNIFICANT, reversal)** |
| Development | 3 imb-bar | 7,840 | −0.0417 | **0.0073 (SIGNIFICANT, reversal)** |
| Development | 5 imb-bar | 7,840 | −0.0186 | 0.1893 (ns, reversal) |
| Validation | 1 imb-bar | 7,909 | −0.0067 | 0.7420 (ns, reversal) |
| Validation | 3 imb-bar | 7,909 | −0.0018 | 0.9153 (ns, reversal) |
| Validation | 5 imb-bar | 7,909 | −0.0083 | 0.6233 (ns, reversal) |

Development leans reversal at all 3 horizons, significant at BOTH 1-bar and 3-bar — the strongest development-block showing of any bar type tested so far for this base candidate (time bars: 0 significant cells at p<0.05 in the original v19.1; volume bars: 1; dollar bars: 1; imbalance bars: 2). Validation stays correctly (reversal) signed at every horizon — no sign flip — but fades to non-significance everywhere.

## 4. Classification

**MARGINAL** — the cleanest development-block signature found across all three bar types for this base candidate, but the same validation-stage fade that has characterized every representation tried (time, volume, dollar, imbalance) persists here too.

## 5. Three-way bar-type comparison summary (flagship extreme-move-reversal candidate)

| Representation | Dev significant cells | Validation | Sign consistency |
|---|---|---|---|
| Time bars (v19.1, original) | 0/3 (all p>0.48 pooled block) | fades, correctly signed | consistent |
| Volume bars (v22.308) | 1/3 (3-bar, p=0.0053) | **flips sign** at all 3 horizons | inconsistent |
| Dollar bars (v22.311) | 1/3 (3-bar, p=0.0440) | fades, correctly signed | consistent |
| BVC-imbalance bars (this screen) | 2/3 (1-bar, 3-bar) | fades, correctly signed | consistent |

Activity-based sampling did surface a somewhat stronger development-block signal for this specific base candidate as the sampling metric became more directly tied to one-sided order-flow pressure (volume → dollar → imbalance) — but none of the four representations cleared the two-gate standard, and the underlying validation-stage instability that has characterized this program's directional constructions at every sampling scale (time-bar and now activity-bar) was not resolved by any of them.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
