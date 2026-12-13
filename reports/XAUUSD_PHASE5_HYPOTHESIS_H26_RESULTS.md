# XAU/USD Phase 5 — Hypothesis H26 Results: Extreme Managed-Money Positioning Reversal — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H26_PREREGISTRATION.md`, frozen before this test ran — the first hypothesis in this track using genuinely new acquired data (CFTC COT) and a genuinely new mechanism family (positioning/sentiment).

## Data acquisition note

Built `data/cot_gold/gold_cot_2010_2018.csv` (470 weekly observations) from CFTC's public Disaggregated COT historical archive, reusing the MNQ track's own proven acquisition method for a new instrument. Two real formatting inconsistencies in CFTC's own archive were caught and fixed **before** producing a result, not discovered afterward: the market-name field carries trailing whitespace through 2014 but not from 2015 onward (caught via zero rows for 2015–2018 on the first attempt), and the date column's own name changes partway through the archive (caught via a `KeyError`, resolved by using the one consistently-named field instead). Confirmed genuine data-availability constraint: the Disaggregated report format does not exist before 2010 (2008/2009 both 404 from CFTC's own server) — this hypothesis's sample is **2010–2018**, not this track's usual 2008 start, disclosed rather than silently forced to match.

## Result

**FALSIFIED, decisively.** Mean signed reversal return following extreme (≥80th/≤20th percentile, trailing 104-week) Managed Money net positioning weeks: **−0.1002**, 95% CI **[−4.4031, +4.1029]**, **p = 0.996** — a mean essentially indistinguishable from the null and a p-value about as far from significant as this track has recorded. n=194 extreme-regime events (55 extreme-long weeks, 139 extreme-short weeks).

## DSR check

Naive PSR ≈ 0.0000, DSR ≈ 0.0000 against the 26-trial population — consistent with the decisive null.

## A descriptive note worth recording

Extreme-**short**-percentile weeks (139) outnumbered extreme-**long**-percentile weeks (55) by roughly 2.5:1 over this sample, even though Managed Money's *absolute* net positioning was net long on average throughout (mean net position +105,300 contracts, per the underlying data). This is not a contradiction: percentile rank is measured relative to each week's own trailing 2-year history, so a sustained multi-year decline in positioning (e.g., through gold's 2013 crash and subsequent 2013–2015 bear market) produces many "extreme low relative to recent history" readings even while the absolute level stays net long — a reminder that relative/percentile-based positioning measures and absolute positioning levels answer different questions, worth remembering for any future positioning-based hypothesis.

## Interpretation

A well-documented, specifically-cited practitioner mechanism (extreme speculative positioning as a reversal signal) — genuinely new to this track, requiring real new data acquisition — does not replicate on XAU/USD's own data at this construction. This joins H13 (seasonal demand) and H24/H25 (oil-gold) as another case where a claim with real external evidentiary backing failed to show up when tested directly and rigorously on this project's own corpus — exactly the discipline RESEARCH_RULES.md 0.7's staleness gate and rank-hierarchy (0.12) exist to enforce: external evidence, however well-cited, is never a substitute for this project's own test.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A different percentile threshold, lookback window, or the Swap Dealer category (the literature's own alternative framing) would each be a new, separately-logged variant (0.19) — not pursued here without a fresh, independent justification.

## Variant budget

Trial logged: `hypothesis_id="XAU_H26_extreme_managed_money_reversal"`, trial_id 26, phase 5. **Cumulative XAU/USD trial count: 26 of 50 declared.**

## Track status

Twenty-six hypotheses tested. Four Category B findings (H2, H20, H22, H23 — none surviving DSR). One supported-descriptive-only (H12). One confirmatory-but-untradable regime study (H14). One corrected near-miss (H19). Twenty clean falsifications.
