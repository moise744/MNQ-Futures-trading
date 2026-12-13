# XAU/USD Phase 5 — Hypothesis H27 Results: LBMA PM Gold Fix Pre-Fix Drift — CATEGORY B (DSR-failed)

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H27_PREREGISTRATION.md`,
frozen before this test ran — first hypothesis in this track testing a benchmark/fixing-mechanism price-impact
effect, and the first to explicitly restrict its sample to a pre-defined structural-reform window (2004–2015,
pre the March 2015 LBMA Gold Price auction reform).

## Result

**Gate 1: decisively passes, correctly signed.** Mean `signed_edge_return` (the return of a short position
opened at 14:30 London and covered at the 15:00 London PM fix) = **+0.1866**, 95% CI **[+0.0916, +0.2816]**,
**p = 0.0000** (n = 3,511 London trading days, 2004-01-01 → 2015-03-19). This is one of the most decisively
significant Gate 1 results in the track — and, unlike H19's contemporaneous-construction trap, this one
requires no lagged-confirmation check: both the 14:30 entry and 15:00 exit are fixed clock times known fully in
advance, so there is no lookahead ambiguity to disentangle (this is a directly implementable clock-scheduled
rule, not a same-bar correlation).

**Gate 2: fails.** Mean worst-case round-trip spread cost over the same days = **1.8689** points — roughly
**10× larger** than the 0.1866-point mean edge. **Decision: CATEGORY B** (statistically real, not cost-net
tradable at minimum size).

**Descriptive-only post-fix window (15:00 → 15:30 London, not a gated test, per the frozen pre-registration)**:
mean = +0.0583, p = 0.239 — not significant. No clean same-day reversal of the pre-fix drift was detected in
this specific 30-minute follow-on window; the pre-fix drift does not appear to fully or even partially unwind
within the next half hour, on this evidence.

## DSR check

H27 Sharpe = +0.0644. Naive PSR (vs. SR=0) ≈ 0.0000. Expected max Sharpe achievable by chance across the
27-trial population (N=27) = +0.6023. **DSR ≈ 0.0000** — fails decisively, consistent with every other
Category B finding in this track to date (H2, H20, H22, H23).

## Interpretation

This is a genuine, clean replication — on an entirely independent data source (Dukascopy's OTC minute feed)
never used by the original academic/regulatory studies (which examined the official LBMA fix print itself) —
of a well-documented, historically real market-structure phenomenon: a systematic downward price drift into the
old PM Gold Fix's announced clock time, concentrated in exactly the pre-reform window the literature identifies.
Unlike H24, H25, and H26 (three consecutive external-literature-motivated hypotheses that failed to replicate
at all), **this one replicates cleanly and about as decisively as this track has ever recorded a Gate 1 result.**
That is itself informative: it is a concrete demonstration that this project's methodology has enough
statistical power and construct validity to detect a real, independently-documented historical anomaly when one
is actually present in the data — a genuine positive control, not just another null, strengthening confidence
in the track's overall methodology rather than its edge count.

It does not, however, clear either of the two remaining bars this track requires: it is roughly an order of
magnitude short of surviving realistic transaction costs at minimum size, and it fails the multiple-testing
correction decisively once weighed against the full 27-trial research history. Both are exactly the outcomes
RESEARCH_RULES.md 0.17/0.5 are designed to catch — a real, replicated historical fact that is nonetheless not a tradable
edge for this project, by this project's own standards.

**A further honest note on why this doesn't reopen a "manipulation" framing.** The literature itself (and this
project, per RESEARCH_RULES.md 0.6/0.7) treats "detecting an anomalous pattern" and "proving manipulation" as different
claims — this result says nothing about intent or cause, only that the historical pre-reform PM-fix window shows
a statistically real downward drift on this project's own data, exactly matching the historical record's own
description of what the 2015 reform was designed to address.

## Disposition

**Closed as Category B (DSR-failed) — RESEARCH_RULES.md 0.17 Category B, not eligible for deployment.** A different
window length, the AM fix, or extending past the March 2015 reform date would each be a new, separately-logged
variant (0.19) — not pursued here without a fresh, independent justification. Per the pre-registration's own
stated scope, the reform-date restriction is a structural boundary of the mechanism itself, not a candidate for
loosening.

## Variant budget

Trial logged: `hypothesis_id="XAU_H27_pm_fix_predrift"`, trial_id 27, phase 5. **Cumulative XAU/USD trial count:
27 of 50 declared.**

## Track status

Twenty-seven hypotheses tested. Five Category B findings (H2, H20, H22, H23, H27 — none surviving DSR). One
supported-descriptive-only (H12). One confirmatory-but-untradable regime study (H14). One corrected near-miss
(H19). Twenty clean falsifications.
