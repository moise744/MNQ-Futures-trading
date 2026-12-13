# Phase 5 — Hypothesis SSSSS Results: Opening 30-Minute Range Predicts Rest-of-Day Range on MNQ

**Result: ★ SUPPORTED ★ — both gates pass, including the genuinely blind validation-block gate. The sixth
SUPPORTED hypothesis of this MNQ Scalping Edge Discovery sub-direction, and the first genuinely new signal
(not VIX itself) to independently clear both gates.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_SSSSS_PREREGISTRATION.md`; the dev-block gate was examined during Discovery-phase
evidence-gathering (disclosed explicitly, per RESEARCH_RULES.md 0.20's own allowance), and the validation-block gate
was run genuinely blind, with no adjustment to the construction after seeing the dev result. Full script:
`scripts/phase5_hypothesis_sssss_opening_range_persistence.py`.

## 1. What was tested

Whether MNQ's own opening 30-minute realized range (09:30–10:00 ET) predicts the realized range of the
remainder of that same trading day (10:00–16:00 ET) — a within-day, intraday volatility-persistence signal,
already shown during Discovery to be genuinely incremental over Hypothesis XXXX's own VIX-based forecast
(joint regression: opening_range remains significant net of VIX's own prediction, p=3.24e-64, and vice versa).

## 2. Result

| Gate | n | r | p (one-tailed, positive) | R² |
|---|---|---|---|---|
| **Gate 1 (dev 2020-2023)** | 1030 | **+0.5869** | **<0.000001** | **0.3444** |
| **Gate 2 (validation 2024, genuinely blind)** | 259 | **+0.3358** | **<0.000001** | **0.1128** |

**Both gates pass decisively.** The relationship is real, highly significant in both blocks (n=1030 and
n=259 respectively, both effectively p≈0 at machine precision), and correctly signed throughout.

## 3. Honest disclosure — a real, material attenuation from dev to validation, and a genuinely useful
cross-comparison with VIX

**The relationship's own strength drops substantially from dev to validation** (R² 0.3444 → 0.1128, roughly a
two-thirds reduction) — a materially larger attenuation than Hypothesis XXXX's own VIX-level relationship
showed on the identical validation block (R² 0.1710 → 0.1760, essentially stable). **A directly informative
comparison, disclosed rather than glossed over**: on the validation block specifically, VIX's own R² (0.1760)
is actually *higher* than SSSSS's own R² (0.1128) — the reverse of the dev-block picture, where SSSSS's own
R² (0.3444) comfortably exceeded VIX's (0.1710). **The honest reading**: SSSSS's own dev-block strength was
partly a dev-block-specific phenomenon (plausibly connected to 2020's own well-documented volatility extremes
inflating both the opening-range and rest-of-day-range measures together, a pattern this project has
repeatedly found elsewhere), while VIX's own relationship is the more temporally stable of the two predictors
across the full 2020-2024 history. **This does not reverse SSSSS's own SUPPORTED disposition** — the
validation-block relationship is still genuinely real, correctly signed, and decisively significant, just
weaker and less stable than VIX's own — an honest, disclosed nuance rather than an unqualified "this signal
is stronger than VIX" claim.

## 4. Interpretation

**A genuine, validated, VIX-incremental intraday signal, but one that should be understood as complementary
to VIX rather than a replacement for it.** The Discovery-phase joint-regression finding (both predictors
significant net of each other, dev-block joint R²=0.3759, exceeding either alone) suggests the two together
may offer more complete information than either alone — a natural next Stage 2 step, not performed in this
trial (RESEARCH_RULES.md 0.7/0.20's Discovery/Validation separation): fitting and validating a JOINT model
(opening_range + VIX) on the validation block, to see whether the combination's own out-of-sample R²
approaches or exceeds VIX's own already-strong 0.1760.

## 5. Disposition and next steps

**H_SSSSS is SUPPORTED as a raw EDGE-layer finding (RESEARCH_RULES.md 0.2) — not yet a trading signal.** It licenses,
but does not itself constitute, further signal/entry and execution-layer research (e.g., using the opening-
range reading, once known at 10:00 AM, to condition intraday position sizing, stop width, or a directional
signal's own entry threshold for the remainder of the session). Natural, budget-free Stage 2 follow-ups named
but not pursued in this same trial: (a) a joint opening_range + VIX validation-block model; (b) converting
this into an actionable execution overlay on an already-validated intraday construction, mirroring the VIX
engineering work already done this session.

## 6. Variant budget

1 trial logged (`H_SSSSS_opening_range_intraday_persistence_mnq`, phase 5,
`dev_2020_2023_then_validation_2024`). **Cumulative count: 148/155.**
