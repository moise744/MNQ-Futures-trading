# XAU/USD Phase 5 — Hypothesis H11 Pre-Registration: FOMC Announcement-Window Drift

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate and data acquisition (0.3, 0.18)

Phase 1 candidate **#3** (FOMC/scheduled-event drift), ranked #11 in the Phase 4 queue. **Source**: Federal Reserve's own public historical FOMC calendar pages (`federalreserve.gov/monetarypolicy/fomchistorical<YEAR>.htm`), no API key or registration. This required real, non-trivial parsing work (three distinct HTML date-format conventions across the 11 years 2008–2018, confirmed by direct inspection, not assumed uniform in advance) via `scripts/download_fomc_calendar.py`, saved to `data/external_macro/fomc_meeting_dates.csv` (raw HTML preserved in `data/external_macro/fomc_raw_html/` for reproducibility, same raw/derived discipline as the Dukascopy and FRED sources). **Result: 88 scheduled meetings, 8 per year for all 11 years** — matches the FOMC's own well-known, unchanged-since-1981 cadence of 8 regularly scheduled meetings/year, a strong internal sanity check that the scrape is correct. Unscheduled emergency "Conference Call" meetings are explicitly excluded (Section 3) — this hypothesis tests *scheduled*, known-in-advance events, per its own name; an emergency call is not knowable in advance and is a different (out-of-scope) question.

## 2. Mechanism and named loser (0.6)

FOMC statements resolve genuine monetary-policy uncertainty at a known, scheduled time. **Named loser**: uninformed or slow-reacting participants caught by the repricing that follows a scheduled information release, whether or not the decision itself was a "surprise" in the aggregate-expectations sense — the mechanism is about repricing speed and price behavior around a known information-arrival time, not about correctly predicting the Fed's decision itself (which this project makes no attempt to do, consistent with RESEARCH_RULES.md 0.18's out-of-scope statement on trading the *content* of scheduled news).

## 3. Construction — frozen, no parameter search

1. **Event window**: `13:00–16:00 America/New_York`, DST-aware, on each of the 88 FOMC statement dates — a window deliberately wide enough to safely bracket the actual release time (historically ~14:00–14:15 ET across this period) without needing to pin down the exact minute, which has varied slightly across the sample.
2. **Window return**: `gold_close(16:00 ET) - gold_close(13:00 ET)` (bid-close-based) on each FOMC date.
3. **Control sample**: the identical `13:00–16:00 America/New_York` window on every **non-FOMC weekday** in the same 2008–2018 period (a matched time-of-day control, avoiding confounding a real FOMC effect with an unrelated afternoon-session effect).

## 4. Sample period

**2008-01-01 → 2018-12-31** — matches the scraped FOMC calendar exactly (no partial-coverage years).

## 5. Statistical test and decision rule — two-sided, sign not presupposed

**Gate 1**: `block_bootstrap_difference(FOMC_window_returns, non_FOMC_window_returns, block_size_a=3, block_size_b=5, n_bootstrap=2000, seed=0)` — two-sided, H0: equal means. No sign is predicted in advance (an FOMC statement could resolve uncertainty in either direction on average, or show no mean drift despite genuinely differing volatility — this test speaks only to mean drift, not to volatility, which is a distinct, unregistered question).

**Gate 2** (only if Gate 1 passes): `signed_FOMC_return = sign(point_estimate) * FOMC_window_returns`. Mean tested against mean worst-case round-trip spread cost (each FOMC date's own 13:00/16:00 ET bar spreads, same worst-case inflation as prior hypotheses).

- **Gate 1 p ≥ 0.05 → FALSIFIED.**
- **Gate 1 p < 0.05, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 p < 0.05, Gate 2 mean > cost → Category C.**

## 6. Variant-budget logging

`hypothesis_id="XAU_H11_fomc_window_drift"`, phase 5, trial 11 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A narrower or wider event window, testing volatility instead of mean drift, or a different sample period would each be a new, separately-logged variant.
