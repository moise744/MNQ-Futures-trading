# Phase 5 — Hypothesis X Results: Thin-Volume Large-Move Reversion on MNQ — FALSIFIED (underpowered)

**Result: FALSIFIED, genuinely underpowered — even more so than the XAU/USD version.** Executed exactly as
pre-registered in `reports/PHASE5_HYPOTHESIS_X_PREREGISTRATION.md` — no definition, threshold, or decision
rule was changed after seeing output. Full console output and script:
`scripts/phase5_hypothesis_x_thin_volume_reversion.py`.

## 1. What was tested

1,243 daily bars (2020–2023 development block). Group A (thin-volume large move: top-quartile absolute daily
return AND bottom-quartile trailing-252-day volume, both causal percentile ranks): **only 14 events**. Group B
(heavy-volume large move, descriptive comparison): 121 events.

## 2. Result

**Gate 1: not significant, and nominally wrong-signed.** Mean `signed_edge_return` for Group A: **−8.1964**,
95% CI **[−65.9652, +58.7143]**, **p = 0.8360**, n = 14. The confidence interval is extremely wide, consistent
with a very small sample rather than a confidently-flat null.

**Decision, applied exactly per the frozen rule: FALSIFIED** (p=0.8360 ≥ 0.05).

**Descriptive-only Group B (heavy-volume large moves)**: mean = +22.02, p = 0.202, n = 121 — nominally
positive (mild continuation-direction point estimate), not significant.

## 3. Interpretation — the data-quality premise didn't matter, because sample size was the binding constraint

The pre-registration's own stated motivation was that MNQ's volume data is genuinely consolidated exchange
volume, unlike XAU/USD's feed-specific Dukascopy figure — a real, disclosed quality advantage. **In practice,
this did not translate into a more decisive test**: MNQ's development block is only 4 years (2020–2023, 1,243
daily bars) vs. XAU/USD's 11 years (2008–2018, 3,444 daily bars) — roughly a third the length. The same
double-percentile joint condition (top-quartile move AND bottom-quartile volume) that produced XAU/USD's own
underpowered n=51 produced an even more severely underpowered **n=14** on MNQ, simply because there are fewer
years of data to draw rare joint events from. This is an honest, useful finding in its own right: a real data-
quality advantage does not help if the corpus itself is too short for a rare-joint-event construction to reach
a meaningful sample size — the binding constraint here is corpus length, not signal quality, and this project's
own MNQ development block (4 years) is simply too short for this specific double-conditioned construction to
be decisively testable, on either the null or the supported side.

## 4. Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A) — genuinely underpowered, not a confident null.** A looser
joint-threshold (e.g. tercile instead of quartile) to recover more Group A events would be a new,
separately-logged variant (0.19), and per this result's own diagnosis (corpus length, not threshold choice, is
the binding constraint) is unlikely to meaningfully help without also lengthening the usable sample — not
pursued here without a fresh, independent justification. Consistent with the parallel XAU/USD H29 finding: this
specific double-conditioned construction appears to require a longer corpus than either track's 4–11-year
development block comfortably supports at these percentile thresholds.

## 5. Variant budget

Trial logged: `hypothesis_id="H_X_thin_volume_reversion"`, raw trial_id 51, phase 5. Genuine MNQ trial count now
**48 of the raised 55-trial budget — 7 remaining.**
