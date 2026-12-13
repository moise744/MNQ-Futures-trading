# XAU/USD Phase 5 — Hypothesis H9 Results: Turn-of-Month Return Effect — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H9_PREREGISTRATION.md`, frozen before this test ran.

## Result

**FALSIFIED.** Mean daily return on turn-of-month days (527 days: last trading day of month + first 3 of the next) vs. non-TOM days (2,916 days), 2008–2018: **difference = +0.192 points** (TOM mean +0.293 vs. non-TOM mean +0.101), 95% CI **[−1.1005, +1.3224]**, **p = 0.824** — not remotely significant. The wide CI relative to the point estimate reflects daily gold returns' own volatility swamping a small, non-significant mean difference.

## Interpretation

Consistent with the pre-registration's own honest framing: the well-documented equity-market turn-of-month effect does not transfer to gold in this test. This is not surprising given the mechanism's own literature is specifically tied to payroll-cycle-linked equity flows (401(k)-style contributions), which have no direct gold analogue — the pre-registration flagged this transfer risk explicitly in advance (Section 2) rather than assuming the equity finding would carry over, and the result is consistent with that caution.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A different TOM window definition or a quarter-end-only subset would each be a new, separately-logged variant (0.19) — not pursued here.

## Variant budget

Trial logged: `hypothesis_id="XAU_H9_turn_of_month"`, trial_id 9, phase 5. **Cumulative XAU/USD trial count: 9 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #10 — **day-of-week effects** — is next; data-ready, but flagged for full staleness-gate caution and the standing instruction to actively check for an OpEx-style confound (per the MNQ track's own precedent) before trusting any positive result.
