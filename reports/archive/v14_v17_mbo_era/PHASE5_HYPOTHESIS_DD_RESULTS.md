# Phase 5 — Hypothesis DD Results: Correlation Regime Conditions Momentum — FALSIFIED

## Update: extension weakens this result — see `PHASE5_HYPOTHESIS_II_RESULTS.md`

A 5-asset basket extension (adding SPY and QQQE, already-owned data, to the original SMH/N225/GDAXI basket)
weakens both halves of the sign-split reported below — high-regime mean +77.14pt/p=0.20 became +43.41pt/p=0.50;
low-regime mean −42.28pt/p=0.44 became −8.55pt/p=0.88. The point estimate stays directionally the same (not a
full reversal like Hypothesis GG's own extension produced), so this is a fading, not a collapse — but it is a
real weakening, disclosed here rather than left for a reader to discover independently.

**Result: NOT SUPPORTED.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_DD_PREREGISTRATION.md`
— no definition, threshold, or decision rule was changed after seeing output. Full console output and script:
`scripts/phase5_hypothesis_dd_correlation_regime_momentum.py`.

## 1. What was tested

754 daily rows (MNQ + SMH + N225 + GDAXI, inner-joined, 2020-2023), 146 non-overlapping 5-trading-day samples.
Primary test: within the subset where MNQ's 20-day rolling correlation with the SMH/N225/GDAXI basket exceeds
its own sample median (a systemic/macro-driven regime), is the direction-aligned 5-day-forward return
(momentum-sign × forward return) significantly positive?

## 2. Result

**Not significant, though directionally consistent with the predicted pattern.** Primary test (high-correlation
regime): n=73, mean **+77.14 pts**, p=**0.2024**, 95% CI **[−40.93, +193.84]**. Descriptive contrast
(low-correlation regime): n=73, mean **−42.28 pts**, p=0.4424.

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.2024 ≥ 0.05 on the primary test).

## 3. Interpretation

**Established fact**: the primary, pre-registered test does not clear significance. The full picture is more
nuanced than a clean miss, though, and worth stating precisely rather than flattened into "no effect": the
high-regime mean (+77.14) and low-regime mean (−42.28) are on opposite sides of zero, exactly the direction the
mechanism predicted (momentum works better when correlation is elevated, worse/reverses when it isn't) — but
neither individually reaches significance, and the CIs are wide enough (both comfortably spanning zero) that
this pattern cannot be distinguished from noise at n=73 per regime. This is a **directionally-suggestive,
statistically inconclusive** result, not a wrong-signed disconfirmation (contrast with, e.g., Hypothesis BB or
day-type momentum, which went the *opposite* direction from predicted).

**What would be needed to say more**: a materially larger sample (more history, or a shorter regime-signal
horizon to generate more non-overlapping windows) would be needed to distinguish this from noise. Per the
pre-registration's own §4, no threshold or construction is altered post-hoc to chase this suggestive pattern —
a genuinely larger sample or independently-motivated refinement would need its own separate pre-registration.

## 4. Disposition

**Closed as falsified under its own frozen rule (RESEARCH_RULES.md 0.17 Category A)**, with the caveat above stated
explicitly rather than omitted — this is a weaker, more ambiguous null than H_CC's (whose high/low-regime
directions were not similarly clean), and is flagged as a candidate RESEARCH_RULES.md 0.21 might reasonably revisit if
a larger corpus or a genuinely new angle becomes available, without that being read as license to reopen it
informally now.

## 5. Variant budget

Trial logged: `hypothesis_id="H_DD_correlation_regime_momentum"`, trial_id 57, phase 5. Genuine MNQ trial count
now **54 of 75, 21 remaining.**
