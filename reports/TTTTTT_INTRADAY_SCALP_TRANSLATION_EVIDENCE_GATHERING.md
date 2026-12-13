# Evidence-Gathering: Can TTTTTT's Own Daily-Level Insider-Flow Setup Be Captured as a Same-Day Scalp?

**Not a pre-registered hypothesis test — Discovery-phase evidence-gathering only (RESEARCH_RULES.md 0.15/0.20),
budget-free, dev block only (2020-2023; validation and the spent 2025 holdout untouched).**
`scripts/intraday_scalp_translation_evidence_gathering.py`.

## Motivation

Owner directive: for MNQ, find edges wherever research locates them (any timeframe), but the *final deployed
trade* must be executed as a scalp — a small, tight, research-derived stop, entered at a well-chosen 1-minute
price, not necessarily a large multi-day hold. Since TTTTTT's own insider-flow "go" condition is known
strictly before day t's own open (its own frozen construction), it is operationally legitimate to look at day
t's own intraday price action for a genuine entry, rather than only the day's close (TTTTTT's original entry
point).

## What was checked

For every dev-block trading day where the "go" condition holds (n=437 of 1,032 total days, 42.3% — a much
higher raw frequency than TTTTTT's own already-published 57-trade sequential-hold count, since sequential
non-overlap collapses many adjacent qualifying days into a single trade):

1. **Same-day (open-to-close) return**: mean +9.29pt, p=0.204, win rate 56.1% — **not statistically
   significant on its own**. The daily-level signal's own edge does not manifest as a reliable same-day pop.
2. **Maximum Adverse Excursion (MAE)** from the open: median −83pt, with a wide spread (10th pctile −240pt,
   90th pctile only −12pt) — informed the day-1 stop level (85pt) tested in the follow-up formal design.
3. **Maximum Favorable Excursion (MFE)** from the open: median +92pt — most "go" days do see a real favorable
   move intraday, even though the CLOSE-vs-OPEN return alone isn't itself significant (consistent with a
   choppy, not simply weak, intraday path on many days).

## Conclusion

A naive "buy at the open, hold to the close" same-day scalp does not capture a statistically real edge from
this signal — confirming the underlying mechanism is a genuine multi-day drift, not a single-session
phenomenon. This directly motivated, and is superseded in decision-relevance by, the formal day-1-entry-filter
test (`reports/PHASE7_HYPOTHESIS_TTTTTT_DAY1_ENTRY_FILTER_RESULTS.md`), which found that filtering entries by
this same MAE data actively destroys the multi-day edge rather than protecting it.

## What does not change

Not a hypothesis test; not logged against the variant budget. TTTTTT's own frozen SUPPORTED disposition is
unaffected.
