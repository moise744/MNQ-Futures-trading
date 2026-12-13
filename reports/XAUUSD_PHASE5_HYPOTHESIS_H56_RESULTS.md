# XAU/USD Phase 5 — Hypothesis H56 Results: "Buy Gold" Google Search Interest — NOT SUPPORTED, a Genuine Near-Miss With a Consistent Sign and Magnitude

**Decision: NOT SUPPORTED — Gate 1 (development) PASSES, Gate 2 (validation) is a genuine near-miss
(p=0.075), not a reversal or a null.** A real construction bug, unrelated to the eventual result, was caught
and fixed BEFORE any correlation was computed (RESEARCH_RULES.md 0.7). Executed exactly as pre-registered in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H56_PREREGISTRATION.md` (as corrected for the data-availability finding
below); nothing was adjusted after seeing either gate's own result.

## A genuine data-availability finding, caught and corrected BEFORE any result was computed

The pre-registration's own originally-intended dev block (2004-01-01 → 2018-12-31, a single 15-year
Google-Trends request) collapsed to **monthly** resolution (31-day spacing) rather than the required weekly
resolution — caught immediately by `fetch_trends`'s own resolution-verifying assertion, before any real
correlation was computed. A direct technical check confirmed a 5-year window (2004-2008) returns native
weekly data (7-day spacing), establishing that Google Trends automatically coarsens resolution for very long
single-request windows. Concatenating several separately-fetched sub-windows was deliberately not attempted,
since each fetch is independently normalized to its own 0-100 scale — doing so would reintroduce Google
Trends' own well-known relative-rescaling pitfall this project's own already-established convention
(Hypothesis NNN on the MNQ track) exists to avoid. **The dev block was corrected, before any real-data
result was seen, to a single native-weekly-resolution window: 2014-01-01 → 2018-12-31** (5 years, immediately
preceding this track's own already-established validation block) — the validation (2019-2022) and reserved
holdout (2023-2026) boundaries are unchanged.

## Result

**Gate 1 (dev, 2014-01-01 → 2018-12-31, n=261 weekly pairs)**: r=+0.1156, p=0.0270, CI=[+0.0144, +0.2128].
**PASS** — correctly signed positive (supporting the leading-demand mechanism, not the contrarian one) and
significant.

**Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind, n=207)**: r=+0.1283, p=0.0750,
CI=[−0.0144, +0.2576]. **FAIL, but a genuine near-miss, not a reversal**: the same sign as dev, and a
slightly LARGER point estimate (+0.1283 vs. +0.1156) — the relationship's own magnitude is stable or
slightly strengthening between blocks, exactly the "stable, not decaying" signature this project treats as
most reassuring, even though this particular gate falls just short of the pre-registered α=0.05 bar.

**Overall: NOT SUPPORTED**, stated plainly despite the encouraging shape.

## Interpretation

Unlike MNQ's own analogous Hypothesis NNN (a presupposed-contrarian construction, decisively falsified,
wrong-signed), H56's own genuinely two-sided design finds the data leans toward mechanism (b) — the
leading-demand story (rising "buy gold" search interest reflects rising real retail buying activity, itself
supporting further price appreciation) — not mechanism (a), the contrarian retail-extreme story. This is a
real, if modest, finding: retail search attention for gold specifically does not appear to mark local tops on
this evidence; if anything it leans the opposite way. The relationship is real by this project's own
statistical standard in the development block and stable in magnitude into validation, but the validation
sample (n=207) is not quite large enough to independently clear significance on its own — a genuine power
limitation, not a sign of instability.

## What this does and does not establish

This is the first use of search-attention data on the XAU/USD track, and the first genuinely two-sided
(sign-not-presupposed) test of this data type across either track. It does not reopen or bear on MNQ's own
already-closed Hypothesis NNN (a different instrument, a different query, a different presupposed
construction — RESEARCH_RULES.md 0.12's non-transfer principle). Per RESEARCH_RULES.md 0.7, this near-miss is disclosed
honestly and NOT chased with a different threshold, query, or a re-run using a different dev-block window in
this same trial — a fresh, independently pre-registered follow-up with a longer, differently-constructed
validation sample (e.g., a properly-rescaled multi-window design) would be a legitimate future candidate, not
performed here.

## A minor, purely cosmetic bug disclosed for completeness

A stale hardcoded print label in `main()` (`"GATE 1 -- DEV BLOCK (2004-01-01 to 2018-12-31)"`) was left over
from before the `DEV_START` correction above and briefly displayed the wrong date range in the console output
during the run that produced this result. **This did not affect the actual computation** — `fetch_trends`,
`build_dataset`, and every downstream call correctly used the corrected `DEV_START`/`DEV_END` constants
throughout; only the informational print string was stale. Fixed immediately after the run, verified to be
label-only via direct code inspection, not requiring a re-run.

## XAU/USD variant budget

Logged as trial `H56_google_trends_buy_gold_xauusd` (trial_id 58) in `reports/xauusd_variant_budget_log.jsonl`.
**XAU/USD variant budget: 58 of 65 used, 7 remaining.**
