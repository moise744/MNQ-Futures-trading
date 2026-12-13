# XAU/USD Phase 5 — Hypothesis H28 Results: LBMA AM Gold Fix Pre-Fix Drift — CATEGORY B (DSR-failed)

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H28_PREREGISTRATION.md`,
frozen before this test ran — a declared variant of H27 (RESEARCH_RULES.md 0.19), testing the AM fix as a
literature-motivated robustness/asymmetry check on H27's PM-fix finding, not a new mechanism family.

## Result

**Gate 1: passes, correctly signed, but materially weaker than H27's PM result.** Mean `signed_edge_return`
(short at 10:00 London, cover at the 10:30 AM fix) = **+0.0814**, 95% CI **[+0.0323, +0.1283]**, **p = 0.0030**
(n = 3,511 London trading days, identical sample period and window length to H27). This is roughly **2.3×
smaller** than H27's PM-fix mean (+0.1866) on the exact same days and construction.

**Gate 2: fails.** Mean worst-case round-trip spread cost = **1.7743** points — the +0.0814-point edge is
roughly **22× short of cost**, a larger cost-coverage gap than H27's ~10×. **Decision: CATEGORY B.**

**Descriptive-only post-fix window (10:30 → 11:00 London)**: mean = −0.0455, p = 0.068 — not significant at the
5% level, though nominally negative (a mild directional hint of partial reversal, unlike H27's PM-fix post-window
which was flat-to-slightly-positive and also not significant). Not treated as a finding either way.

## DSR check

H28 Sharpe = +0.0532. Naive PSR ≈ 0.0000. Expected max Sharpe under null (N=28) = +0.5956. **DSR ≈ 0.0000** —
fails, consistent with every Category B finding in this track (H2, H20, H22, H23, H27).

## Interpretation

**This corroborates, rather than falsifies, H27's PM-fix finding, and sharpens the mechanistic story exactly
as the pre-registration anticipated.** The AM fix shows the *same-signed*, still-statistically-significant
downward pre-fix drift, but at roughly 44% of the PM fix's magnitude — matching the literature's own stated
asymmetry claim (the anomaly is "more prevalent in the afternoon fixing") without the AM fix being a clean
null. Two readings are both consistent with the evidence and worth stating honestly rather than picking one:

1. **A genuine, general fixed-clock-time price-impact phenomenon** exists across both twice-daily gold
   fixings, amplified at the PM fix by its unique London/New York session overlap (higher concentrated
   liquidity and participation) — the specific structural explanation the original literature offers.
2. Both fixes' drift could instead reflect a **broader mid/late-London-morning-through-afternoon directional
   tendency** in this specific 2004–2015 sample that happens to pass through both clock windows, rather than
   something mechanistically specific to the fix process itself. This project's own H2 (Asian→London session
   reversion) and H21 (weekend-gap) results do not directly speak to this alternative, and this hypothesis's
   own construction cannot distinguish between the two readings — a genuine limitation, disclosed rather than
   resolved in favor of the more interesting-sounding explanation.

Neither reading changes the practical conclusion: like H27, this is a real, replicated statistical pattern that
is not close to cost-net tradable and does not survive multiple-testing correction.

## Disposition

**Closed as Category B (DSR-failed) — RESEARCH_RULES.md 0.17 Category B, not eligible for deployment.** Distinguishing
reading (1) from reading (2) above — e.g., by testing a battery of arbitrary clock times across the London
session to see whether the drift is fix-specific or a general time-of-day artifact — would be a new,
separately-justified hypothesis (0.19), not pursued here without a fresh reason: RESEARCH_RULES.md 0.7's staleness/
threshold-artifact discipline applies with extra force to "test many arbitrary clock windows" designs, which is
exactly the kind of undirected search this project's standing instructions warn against unless a specific
window has its own defensible reason to be tested.

## Variant budget

Trial logged: `hypothesis_id="XAU_H28_am_fix_predrift"`, trial_id 28, phase 5. **Cumulative XAU/USD trial count:
28 of 50 declared.**

## Track status

Twenty-eight hypotheses tested. Six Category B findings (H2, H20, H22, H23, H27, H28 — none surviving DSR). One
supported-descriptive-only (H12). One confirmatory-but-untradable regime study (H14). One corrected near-miss
(H19). Twenty clean falsifications.
