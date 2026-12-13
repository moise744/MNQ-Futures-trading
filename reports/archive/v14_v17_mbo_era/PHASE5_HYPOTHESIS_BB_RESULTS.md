# Phase 5 — Hypothesis BB Results: Secular Growth in MNQ's Closing-Volatility Premium — FALSIFIED (wrong-signed, significant)

**Result: FALSIFIED, decisively wrong-signed.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_BB_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_bb_closing_vol_premium.py`.
Genuinely MNQ-native, sourced from cited academic literature on 0DTE index-options gamma hedging, not ported
from the XAU/USD track.

## 1. What was tested

The closing-volatility premium (`std(15:30-16:00 ET 1-min log returns) / std(12:00-13:00 ET 1-min log
returns)`), compared between the 2020 and 2023 calendar years — the two endpoints of MNQ's development block,
chosen because the cited literature's own documented 0DTE options volume growth is starkest across exactly
this window (negligible in 2020, dominant by 2023). Predicted the 2023 ratio would be *greater* than 2020's
(more closing-period volatility concentration as 0DTE gamma-hedging flow grew).

## 2. Result

**Significant, but the opposite direction from predicted.** Mean closing-premium ratio: **2020 = 1.5664**,
**2023 = 1.1944** — a decisive, significant **decrease** (diff = −0.3720, 95% CI [−0.4850, −0.2618],
p = 0.0000), not the predicted increase.

**Decision, applied exactly per the frozen rule: FALSIFIED (wrong-signed)** (p=0.0000 < 0.05 but the
difference is negative, not positive).

## 3. Interpretation — the disclosed confound almost certainly explains this, stated honestly rather than reframed

This hypothesis's own pre-registration (§0) explicitly disclosed, in advance, that a simple 2020-vs-2023
comparison is correlational, not causal, and could be confounded by anything else that changed over this
specific window — **this appears to be exactly what happened**. 2020 was the COVID-crash year: extreme,
broad-based volatility across essentially the entire trading day, plausibly including the closing window, for
reasons that have nothing to do with 0DTE options growth (which was negligible in 2020 in the first place, the
predicted low-end of this test's own comparison). A closing-premium ratio of 1.57 in 2020 most plausibly
reflects the exceptional, uniform volatility of a crisis year rather than any structural closing-period
pattern, while 2023's lower, calmer ratio (1.19) reflects a comparatively ordinary year. **This test cannot
distinguish "0DTE growth had no closing-concentration effect" from "2020's COVID-crash volatility swamped
whatever smaller, structural 0DTE-driven signal might exist"** — exactly the causal-attribution weakness
flagged in advance, now concretely realized rather than hypothetical.

## 4. Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A) — genuinely confounded, not a clean test of the underlying
mechanism.** A cleaner version of this same idea — e.g., comparing 2021-2022 vs. 2023 instead of using 2020 as
an endpoint, explicitly avoiding the COVID-crash year, or directly acquiring actual 0DTE volume data to test
the mechanism without relying on a time-trend proxy at all — would be a legitimate, separately-justified
variant (0.19). **Not pursued here**, given the now critically scarce remaining MNQ budget (3 trials after
this one) — this specific construction's own confound is well understood, and a fix is available in principle,
but is flagged as a future candidate rather than immediately re-attempted.

## 5. Variant budget

Trial logged: `hypothesis_id="H_BB_closing_vol_premium_0dte_growth"`, raw trial_id 55, phase 5. Genuine MNQ
trial count now **52 of the raised 55-trial budget — 3 remaining.**
