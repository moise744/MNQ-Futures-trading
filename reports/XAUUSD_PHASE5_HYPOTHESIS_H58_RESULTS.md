# XAU/USD Phase 5 — Hypothesis H58 Results: Bitcoin's Own Return vs. Gold's Own Forward Return — NOT SUPPORTED, a Clean, Decisive Null

**Decision: NOT SUPPORTED — Gate 1 (development) FAILS decisively, essentially exact zero, not a near-miss,
on a large, well-powered sample.** Self-test passed cleanly on the first run. Executed exactly as
pre-registered in `reports/XAUUSD_PHASE5_HYPOTHESIS_H58_PREREGISTRATION.md`, reusing the same public,
no-auth Yahoo Finance download method already established and boundary-verified elsewhere in this project's
own history (`scripts/build_dxy_dataset_full_history.py`); nothing was adjusted after seeing the result.

## Result

**Gate 1 (dev, 2014-09-17 → 2018-12-31, n=1,565 daily pairs)**: r=+0.0068, p=0.8160, CI=[−0.0438, +0.0550].
**FAIL** — essentially exactly zero, decisively null on a large, well-powered sample (over 1,500
observations, more than 5× larger than either of H56's/H57's own weekly-resolution samples). Per the frozen
pre-registration, Gate 1's failure means the validation block is correctly NOT touched — it remains
genuinely blind for any future use.

**Overall: NOT SUPPORTED.**

## Interpretation

**Neither of the two competing mechanisms named in advance is supported.** The "digital gold" substitution
narrative (Bitcoin returns predicting weaker forward gold returns) finds no support — but neither does the
complementary macro-co-movement narrative (Bitcoin returns predicting stronger forward gold returns). The
data does not merely fail to distinguish between the two mechanisms; it shows no detectable forward linear
relationship between the two assets at all, at this one-day-lagged, daily-return construction. This is a
clean, informative null on a well-motivated, genuinely two-sided question — the kind of result RESEARCH_RULES.md 0.6
values as much as a positive finding: gold and Bitcoin's own price behavior, at least in this specific
lagged-daily-return form, appear to be independent, not competing or complementary in a way that shows up as
a simple forward correlation.

## What this does and does not establish

This is the first use of cryptocurrency-market data on either track. A genuinely different construction
(e.g., a longer holding-period/weekly-resolution version, a conditioning on extreme-move subsets rather than
the full linear relationship, or a contemporaneous rather than lagged test — the latter explicitly
disfavored here per this project's own H19 lesson) would be a distinct, separately-motivated future
candidate, not pursued in this same trial (RESEARCH_RULES.md 0.7). Does not affect any other hypothesis's own
disposition. The track's own reserved holdout (2023-01-01 → 2026-08-07) remains untouched.

## XAU/USD variant budget

Logged as trial `H58_bitcoin_forward_return_xauusd` (trial_id 60) in `reports/xauusd_variant_budget_log.jsonl`.
**XAU/USD variant budget: 60 of 65 used, 5 remaining.**
