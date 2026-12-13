# Phase 5 — Hypothesis II Results: Correlation Regime Momentum, Extended — FALSIFIED, WEAKENS DD

**Result: NOT SUPPORTED — the extension weakens DD's own result, though less dramatically than GG's own
extension (Hypothesis HH) collapsed.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_II_PREREGISTRATION.md` — the 5-asset basket (SMH, N225, GDAXI, SPY, QQQE) was frozen
before this script was run. Full console output and script:
`scripts/phase5_hypothesis_ii_correlation_regime_extended.py`.

## 1. Result — direct comparison to DD

| | n | high-regime mean | high-regime p | low-regime mean | low-regime p |
|---|---|---|---|---|---|
| **DD (SMH/N225/GDAXI)** | 73 | +77.14 | 0.2024 | −42.28 | 0.4424 |
| **II (+SPY/QQQE)** | 73 | **+43.41** | **0.4972** | **−8.55** | 0.8800 |

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.4972 ≥ 0.05).

## 2. Interpretation

**Established fact**: adding two more already-owned, obviously-relevant broad-market proxies (SPY, QQQE) to
the correlation basket **weakens both halves of DD's own clean sign-split** — the high-regime mean roughly
halves (+77.14 → +43.41) and the low-regime mean shrinks toward zero (−42.28 → −8.55), moving further from
significance on both sides, not just one. This is the same *direction* of evidence GG→HH produced (a
near-miss weakening under a natural, pre-registered extension using already-owned data), though **less
extreme** — DD/II's point estimate stays positive and doesn't flip sign the way GG/HH's did, so this is
better characterized as "the near-miss fading under scrutiny" rather than "dissolving entirely."

**What this does and does not mean**: it does not prove the mechanism is false — a genuinely real but modest
effect could plausibly weaken somewhat when more (partially redundant — SPY and QQQE are both highly correlated
with SMH/N225/GDAXI already) assets are averaged into the same basket, diluting a real signal along with
adding noise. But combined with GG→HH's much sharper collapse, this reinforces a pattern-level observation
about this continuation's own near-misses: **none has yet strengthened or even held steady under a natural,
pre-registered robustness extension — both tested so far have weakened**, one dramatically, one moderately.

## 3. Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** `PHASE5_HYPOTHESIS_DD_RESULTS.md` is updated with a
pointer to this weakening (not a full retraction banner like GG's, since II didn't reverse DD's own sign —
appropriately calibrated to how much each extension actually changed the picture, not treated identically).

## 4. Variant budget

Trial logged: `hypothesis_id="H_II_correlation_regime_momentum_extended"`, trial_id 63, phase 5. Genuine MNQ
trial count now **60 of 75, 15 remaining.**
