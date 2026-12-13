# v16.0 Follow-Up: Does Removing the Capital Filter Unlock Fundamental-Valuation Mechanisms? No — Blocked by Corpus Length, Not Capital

**Discovery-phase check, prompted directly by the v16.0 revision.** RESEARCH_RULES.md §0.16's own illustrative table
names "Fundamental valuation" as a mechanism type with a natural timeframe of "weeks to years" — the class of
mechanism most likely to have implied stop distances (hundreds of points, multi-month holds) that would have
been reflexively deprioritized under the old $400/6-point Stage 1 filter, even without ever being formally
tested or rejected. This document checks it directly, honestly, now that the filter is gone.

## 1. What was checked

Confirmed via `grep` across `reports/` that no fundamental-valuation/CAPE-style mechanism has been previously
proposed, tested, or rejected in this project's history — genuinely unexplored territory, not a candidate
sitting in the closed-hypothesis log.

Researched the academic literature directly: Campbell & Shiller's cyclically-adjusted P/E (CAPE) and related
valuation-ratio measures are a real, extensively studied, if actively disputed, predictor of long-horizon
equity returns (high valuation → below-average subsequent returns, and vice versa) — a genuine mechanism with
a statable story (extrapolative/momentum investors push valuations to extremes based on recent growth, then
underperform as multiples normalize; more measured investors are compensated for waiting) and live academic
disagreement about whether it still works out-of-sample, which is itself informative (an unsettled, testable
question, not folklore).

## 2. Screened against the standard criteria

- **Genuinely new relative to this project's closed-hypothesis log**: yes — distinct from Hypothesis N's
  momentum/continuation mechanism (this is mean-reversion toward a valuation anchor, the opposite behavioral
  claim) and from the duration/rate-sensitivity candidate already checked and rejected this week
  (`MNQ_MECHANISM_DISCOVERY_DEEP_WEB_SWEEP_CONTINUATION_2026-08-06.md` §4) on "correctly-priced risk factor"
  grounds — valuation mean-reversion has a more genuine behavioral/extrapolation story, not purely a risk
  premium.
- **Economic mechanism and named loser**: statable, as above (extrapolative investors as the loser).
- **Persistence**: real, disputed, decades-documented — not an obviously stale, fully-arbitraged idea.

## 3. Fails on testability — a data-sufficiency problem, not a capital problem

**This is the decisive, disqualifying finding, and it has nothing to do with v16.0's capital change.** The
literature's own characterization of this effect is explicit: it is predominantly a **multi-year (5–10-year
forward return) phenomenon** — the search finding cited directly states out-of-sample predictive power is
evaluated "for ten-year returns." This project's owned OHLCV corpus spans **2020–2025, six years total.** A
mechanism whose own natural, evidenced horizon is 5–10 years cannot be tested with six years of data — there
is not even room for **one** complete, non-overlapping forward-return observation at the horizon the
mechanism's own literature actually supports, let alone the multiple independent observations any of this
project's validation standards (0.5, 0.8) would require.

A shorter-horizon variant (e.g., a 1-year-forward test, using ~5–6 non-overlapping annual observations across
the owned corpus) was considered and rejected as not worth building: this would be a dramatically underpowered
design even by the standards of this project's own already-disclosed underpowered tests (Hypothesis F's n=31
was explicitly flagged as producing "an enormous confidence interval"; ~5 annual observations would be far
worse) — constructing infrastructure for a test destined to be uninformative by design is not a good use of
effort, independent of whether NDX valuation-ratio data can even be obtained (checked separately: several
sources, e.g. Siblis Research, GuruFocus, provide historical NDX P/E figures — data acquisition itself does
not appear to be the blocker here).

## 4. Conclusion

**Fundamental valuation mean-reversion is now philosophically admissible under v16.0** (no longer pre-filtered
by an implied wide stop distance) **but remains untestable with this project's own owned data** — a
mechanism-timeframe/data-sufficiency mismatch per RESEARCH_RULES.md §0.16, entirely independent of and unaffected by
the capital-constraint removal. This is not a "blocked, pending a data purchase" situation like Category 6's
CPI/NFP candidate was — no feasible data acquisition fixes a corpus that is simply not long enough in
*calendar span* to observe even one full cycle of a 5–10-year phenomenon. This would only become testable if
this project's OHLCV history is extended by several more years of live/updated data in the future, or if a
genuinely shorter-horizon, mechanism-consistent operationalization is found in the literature that this check
did not surface.

**No hypothesis proposed. No new candidate unlocked by this specific line of inquiry.** This is an honest,
bounded negative result, documented so a future session does not have to re-derive the same reasoning from
scratch when the v16.0 change naturally prompts the same question again.
