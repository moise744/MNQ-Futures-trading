# XAU/USD Phase 5 — Hypothesis H59 Results: Economic Policy Uncertainty (EPU) Index — NOT SUPPORTED, Wrong-Signed and Not Significant

**Decision: NOT SUPPORTED — Gate 1 (development) FAILS, wrong-signed and not significant.** Two
implementation bugs (a pandas-version compatibility issue and a missing date-parsing flag) were caught and
fixed BEFORE the real result was seen — both surfaced as immediate crashes on the first two attempts, not
silent miscalculations, and neither affected the eventual computation once fixed. Executed exactly as
pre-registered in `reports/XAUUSD_PHASE5_HYPOTHESIS_H59_PREREGISTRATION.md`; nothing was adjusted after
seeing the result.

## Two implementation bugs, both caught by outright crashes before any real result existed (RESEARCH_RULES.md 0.7)

1. `resample("ME")` — the newer pandas month-end alias — raised `ValueError: Invalid frequency: ME` on this
   environment's own pandas version, which only recognizes the older `"M"` alias. Fixed by using `"M"`.
2. `pd.read_csv(EPU_PATH)` without `parse_dates=["date"]` left the `date` column as strings, causing a
   `TypeError` the moment a date comparison was attempted. Fixed by adding `parse_dates=["date"]`.

Both were caught immediately as crashes (not silent wrong-answer bugs) on the very first two run attempts,
before either produced any correlation or p-value — fully consistent with RESEARCH_RULES.md 0.7's discipline that
fixing genuine implementation errors before a result is seen is legitimate and expected, not a violation of
"don't adjust after seeing a result."

## A genuine data-access finding, disclosed alongside this trial (RESEARCH_RULES.md 0.18)

The companion **Geopolitical Risk (GPR) Index** (Caldara & Iacoviello, matteoiacoviello.com) — a natural,
well-motivated companion candidate to EPU, specifically targeting geopolitical/war-risk uncertainty rather
than domestic policy uncertainty — was checked for free public access and found **BLOCKED**: the host failed
to connect (connection timeout) on two separate attempts with different timeout settings. This is disclosed
as a genuine, not-silently-abandoned blocker for a future session, matching the treatment already given to
this project's other disclosed blockers (VIX futures term structure, CBOE put/call ratio, NAAIM, GLD ETF
holdings).

## Result

**Gate 1 (dev, 2003-05-05 → 2018-12-31, n=186 monthly pairs)**: r=−0.0617, p=0.3930, CI=[−0.1947, +0.0825].
**FAIL** — wrong-signed (the predicted, literature-informed sign was positive) and far from significant. Per
the frozen pre-registration, Gate 1's failure means the validation block is correctly NOT touched — it
remains genuinely blind for any future use.

**Overall: NOT SUPPORTED.**

## Interpretation

The established EPU-gold literature's own predicted positive relationship (elevated newspaper-measured
policy uncertainty → stronger subsequent gold performance) does not replicate on this track's own data at
this specific one-month-forward-lag construction — a genuine, disclosed null, not a near-miss. The disclosed
sample-size limitation named in advance (n=186, monthly resolution, the smallest sample of any hypothesis
this track has tested) means this result should be read as informative but not maximally powered — a
materially longer sample (e.g., using EPU's own pre-2003 history, which extends back to 1900 per this
source's own convention) could be a legitimate distinct future candidate, not pursued here (RESEARCH_RULES.md 0.7).

## What does not change

No other hypothesis's own disposition is affected. The track's own reserved holdout (2023-01-01 →
2026-08-07) remains untouched.

## XAU/USD variant budget

Logged as trial `H59_epu_forward_return_xauusd` (trial_id 61) in `reports/xauusd_variant_budget_log.jsonl`.
**XAU/USD variant budget: 61 of 65 used, 4 remaining.**
