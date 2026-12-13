# MNQ — Phase 5 — Hypothesis SSSS Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED. The near-miss weakened, not strengthened, at higher statistical power —
informative evidence RRRR's own near-miss was likely a fluctuation, not a robust effect.

---

## 1. Construction (unchanged from pre-registration)

RRRR's own frozen multi-timeframe trend-context construction (60-minute trend, counter-trend/trend-aligned
split), with a 5-minute forward horizon replacing RRRR's own 10-minute horizon — a genuine statistical-power
increase (roughly doubling non-overlapping observations per day), disclosed in advance as the sole reason for
this parameter choice. Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_SSSS_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

**Primary claim — counter-trend group**: n=31,592 (roughly double RRRR's own 15,461, exactly as the power-
increase design predicted), r = **−0.0050**, CI = [−0.0255, +0.0151], **p = 0.6480** — correctly signed but
far weaker than RRRR's own result, not remotely close to significance.

**Context-only comparison — trend-aligned group**: n=32,112, r = **+0.0083**, p = 0.4024 — still the opposite
sign from the counter-trend group, but both groups are now much closer to zero than they were at the 10-minute
horizon.

**Direct comparison to RRRR, the only variable changed:**

| Trial | Horizon | n (counter-trend) | r | p |
|---|---|---|---|---|
| RRRR | 10-minute | 15,461 | −0.0252 | 0.0896 |
| **SSSS** | **5-minute** | **31,592** | **−0.0050** | **0.6480** |

## 3. Decision and interpretation

**NOT SUPPORTED.** More importantly, this is a genuinely informative result about RRRR's own near-miss, not
merely a second null. If RRRR's own near-miss reflected a real, robust reversion effect, doubling the sample
size while testing the *identical* underlying claim (the same counter-trend classification, the same 60-minute
trend definition) should have moved the result toward, not away from, significance — the standard signature of
a real-but-underpowered effect is a stable or improving p-value as power increases (this project's own
established examples include the FX & XAU/USD track's pooled meta-analyses and this same MNQ family's own
Hypothesis I OCO-straddle sample extension). **Instead, the point estimate itself moved sharply toward zero
(−0.0252 → −0.0050) as the sample essentially doubled** — the signature of a near-miss that was substantially
noise at the 10-minute horizon specifically, not a genuine, horizon-general reversion effect.

**This closes the multi-timeframe trend-context family (RRRR, SSSS) as a disclosed, honest near-miss that did
not replicate under a legitimate power-increasing follow-up.** Not chased further with additional horizon
variants (RESEARCH_RULES.md 0.7/0.21) — trying a third horizon now, having seen both of these results, would risk
exactly the kind of threshold search this project's own discipline exists to prevent.

**MNQ variant budget: 122 of 135 used, 13 remaining.**
