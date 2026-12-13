# MNQ — Phase 5 — Hypothesis RRRR Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED, but a genuine near-miss with a meaningful, disclosed group contrast.

---

## 1. Construction (unchanged from pre-registration)

Multi-timeframe trend-context reversion: does a 1-minute bar's own directional move, when counter to the
prevailing 60-minute trend (a 10-minute-lagged SMA-slope reading), predict reversion (a negative correlation
with the forward 10-minute return) more strongly than a trend-aligned move? A standalone raw-edge test, not a
wrapper on the now-closed Bollinger-touch or efficiency-ratio signals. Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_RRRR_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

**Primary claim — counter-trend group**: n=15,461, r = **−0.0252**, CI = [−0.0542, +0.0037], **p = 0.0896** —
correctly signed (negative, reversion) and a genuine near-miss, not a clean null.

**Context-only comparison — trend-aligned group** (not a gate, reported for comparison as pre-registered):
n=15,902, r = **+0.0149**, CI = [−0.0125, +0.0423], p = 0.2812 — the opposite sign (a weak, non-significant
lean toward continuation, not reversion) and weaker in magnitude.

**Gate 1**: FAIL (p=0.0896 ≥ 0.05). **Gate 2 (validation)**: not reached, per the frozen pre-registration.

## 3. Decision and interpretation

**NOT SUPPORTED**, per the frozen decision rule, stated plainly — 0.0896 does not clear the pre-registered
α=0.05 bar, and this trial's own decision rule is applied exactly as specified, without softening.

**Disclosed as a genuinely informative near-miss, not a clean null**: the two groups' own results point in
opposite directions from each other, exactly as the underlying mechanism predicted — counter-trend bars lean
toward reversion (negative correlation), trend-aligned bars lean weakly toward continuation (positive
correlation). Neither individually clears significance, but the *contrast between the two groups* is
consistent with the hypothesis's own stated mechanism (higher-timeframe trend context conditions how a
1-minute move should be read) rather than looking like two independent draws of noise around the same zero
point. This is a materially different, more encouraging shape than QQQQ's own essentially-exact-zero result
(r=+0.0037) from earlier this same session.

**Not chased further this round (RESEARCH_RULES.md 0.7)**: a genuinely fresh, independently pre-registered follow-up
with a materially larger sample (e.g., a shorter forward horizon to increase the number of non-overlapping
observations, or a longer development window) is a legitimate, well-motivated future candidate — this near-
miss's own most likely explanation is a real but underpowered effect, not a decisively falsified one, but no
threshold, window, or horizon adjustment is made in this same trial to chase significance.

**MNQ variant budget: 121 of 135 used, 14 remaining.**
