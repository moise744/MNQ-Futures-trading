# MNQ Phase 5 — Hypothesis RRR Results: NOT SUPPORTED — Composite Diluted Rather Than Concentrated the Signal (Final Trial, MNQ Budget Now Exhausted)

**Result: NOT SUPPORTED — a clean, near-zero correlation, not a near-miss.** The continuous z-scored composite
of FFF's breakeven signal and GGG's real-yield signal shows essentially no dose-response relationship within
its own extreme subset — weaker than either individual component's own dev-block correlation. Executed exactly
as pre-registered in `reports/PHASE5_HYPOTHESIS_RRR_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_rrr_rates_composite.py`. **This was the MNQ track's last remaining variant-budget
trial — the declared 95-trial budget is now fully exhausted (95/95).**

## 1. Result

Dev block (2020-2023), frozen z-score parameters and top-quartile composite threshold (≥0.7888):

| Metric | Value |
|---|---|
| Qualifying days (of full dev-block series) | 250 |
| Gate 1 correlation (composite vs. mnq_return, predicted POSITIVE) | r=−0.0044, p=0.9920 |
| Sequential (non-overlapping) trades | 188 |
| Gate 2 (sequential) mean edge | +11.2048 pts, p=0.4500, clears the 2.0pt floor |

**Gate 1 (dev correlation, predicted POSITIVE): FAIL — essentially zero, not merely underpowered.** This is a
materially weaker Gate 1 result than either component signal achieved individually on its own dev block (FFF:
r=+0.2007, p=0.0000; GGG: r=−0.1679, p=0.0000) — combining them via a continuous z-scored average did not
concentrate their individual predictive content, it diluted it to noise. Gate 2's mean is positive and clears
the materiality floor, but at p=0.450 is fully consistent with chance. Per the pre-registration, the validation
block was correctly not touched.

## 2. Interpretation

This composite construction was specifically designed to solve HHH's diagnosed power problem (a binary
agreement filter starved the validation sample to n=14) by using a continuous average instead — and it
succeeded at preserving sample size (n=250 qualifying dev-block days, versus HHH's much smaller filtered
subsets), but the resulting signal itself turned out to have no residual predictive content. A plausible
explanation: FFF's and GGG's own individual dev-block correlations were each computed on **their own
magnitude-thresholded extreme subsets** (each series' own top-quartile-or-similar move days), not on the full
daily series — RRR's composite, by contrast, is extreme in the *combined z-score sense*, which is a genuinely
different selection criterion and does not guarantee inclusion of either component's own individually most
informative days. The two signals' own individual "edges" may be concentrated in different, only partially
overlapping subsets of days, such that averaging washes out exactly the discriminating information that made
each one work alone. This is a genuine, informative negative result about *how* to combine these signals, not
evidence the underlying discount-rate mechanism itself is fake — FFF and GGG's own individual, correctly-signed
dev-block results are unaffected by this finding.

## 3. Disposition

Closed, NOT SUPPORTED per its own frozen rule. Not chased with a different combination weighting or threshold
— per RESEARCH_RULES.md 0.7, and because this was the track's last available trial regardless. This closes the
"rates/discount-rate channel" family investigation for this cycle at six members (FFF, GGG, HHH, OOO, PPP,
RRR) — five individually correctly-signed-or-plausible, one (RRR, the composite) a clean null, none
independently validated. A coherent, fully-disclosed family of results, not scattered unrelated failures.

## 4. Variant budget — MNQ track fully exhausted

MNQ trial, spending the last 1 of 1 remaining. **MNQ track: 95 of 95 used, 0 remaining.** Per RESEARCH_RULES.md's own
standing discipline (already exercised four times this cycle: v17.3, v17.4, v17.6, v17.7), any further new MNQ
Phase 5 hypothesis now requires the owner's own explicit decision to raise the declared budget ceiling again —
not a default, not assumed, and not something this document itself authorizes.
