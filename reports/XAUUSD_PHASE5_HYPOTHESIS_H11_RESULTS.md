# XAU/USD Phase 5 — Hypothesis H11 Results: FOMC Announcement-Window Drift — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H11_PREREGISTRATION.md`, frozen before this test ran.

## Data acquisition note

All 88 scheduled FOMC meetings (2008–2018, 8/year, matching the Fed's own well-known cadence) were scraped and parsed from `federalreserve.gov`'s historical calendar pages, handling three distinct date-format conventions found across the 11 years (`scripts/download_fomc_calendar.py`). All 88 dates matched a corresponding trading window in the gold corpus — full coverage, no missing dates.

## Result

**FALSIFIED.** Mean gold return in the 13:00–16:00 America/New_York window on FOMC statement days vs. the same window on non-FOMC weekdays: **difference = +1.6082 points** (FOMC mean +1.4923 vs. non-FOMC mean −0.1160), 95% CI **[−0.8527, +4.5737]**, **p = 0.219** — not significant. n=88 FOMC-day observations vs. 2,782 non-FOMC-weekday observations.

## Interpretation

Worth being honest about the shape of this null rather than reporting only the pass/fail: the point estimate is not tiny (FOMC windows average roughly 13× larger in magnitude than non-FOMC windows over the same clock hours), but with only 88 FOMC-day observations — a real, structural sample-size ceiling for this specific mechanism, since the Fed only meets 8 times a year — the confidence interval is wide enough to comfortably include zero. This is a case where the honest, pre-registered statistical bar (p<0.05) is not cleared, even though the raw numbers might look suggestive to an eye not applying that discipline — exactly the kind of result RESEARCH_RULES.md 0.7's staleness/curve-fitting caution exists to guard against over-reading. A larger event-window sample (more years) or a different, more targeted intraday window could plausibly change this, and would be a new, separately-justified hypothesis, not a reason to relitigate this one with a hopeful eye on the same numbers.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A narrower/wider window, a volatility-based (rather than mean-drift) version of this test, or a longer sample period would each be a new, separately-logged variant (0.19).

## Variant budget

Trial logged: `hypothesis_id="XAU_H11_fomc_window_drift"`, trial_id 11, phase 5. **Cumulative XAU/USD trial count: 11 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #12 — **pre/post-event volatility-regime pattern** — is next; it can now reuse the FOMC calendar just built (`data/external_macro/fomc_meeting_dates.csv`), no new data-acquisition step required.
