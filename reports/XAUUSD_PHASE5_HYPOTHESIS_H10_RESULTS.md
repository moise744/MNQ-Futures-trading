# XAU/USD Phase 5 — Hypothesis H10 Results: Day-of-Week Effect — FALSIFIED (with the confound check doing real work)

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H10_PREREGISTRATION.md` (with a disclosed pre-decision implementation fix, see its Addendum).

## A bug caught mid-run, before any decision — disclosed, not glossed over

The first run crashed: the day-of-week label came from converting each already-UTC-daily-resampled bar into `America/New_York` local time, which shifted every Friday bar into Thursday's bucket and left Friday empty. Caught immediately (empty-sample crash), fixed by deriving the weekday directly from the bar's own UTC calendar date — a disclosed, stated construction choice (UTC trading day, not NY trading day), not a silent change to what was pre-registered. Full detail in the pre-registration's addendum.

## Result

**FALSIFIED — none of the five weekdays clear the pre-registered Bonferroni-corrected threshold (p < 0.01).**

| Day | n | mean return | diff vs. rest | p (uncorrected) | clears p<0.01? |
|---|---|---|---|---|---|
| Monday | 574 | −0.8097 | −1.1282 | 0.052 | No |
| Tuesday | 573 | −0.2298 | −0.4321 | 0.449 | No |
| Wednesday | 574 | −0.1334 | −0.3165 | 0.546 | No |
| Thursday | 574 | −0.1927 | −0.3878 | 0.499 | No |
| Friday | 574 | +1.2278 | +1.3170 | 0.048 | No |

## Why the built-in confound check mattered here, concretely

Both Monday (p=0.052) and Friday (p=0.048) sit right at the edge of the *uncorrected* 0.05 threshold — and in **opposite directions** (Monday negative, Friday positive). Had this hypothesis tested only "Friday" in isolation, with no Bonferroni correction and no five-day view, it would have reported a nominally "significant" positive Friday effect at face value. Seeing that a *second* day (Monday) is simultaneously near the same uncorrected threshold is exactly the kind of pattern this pre-registration's confound check was built to catch (per the MNQ-track OpEx precedent, where a "real, robust" single-day finding turned out to be a generic pattern present across multiple days). Under the correctly pre-registered Bonferroni threshold, **neither clears it**, and the honest, decisive verdict is a clean falsification — not a "nearly found something" story.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** No day proceeds to Gate 2. Testing a single day in isolation post-hoc, or a different correction method, would each be a new, separately-logged variant (0.19) — not pursued here, and not implied to be more promising merely because Friday's uncorrected p-value looked closer than the others.

## Variant budget

Trial logged: `hypothesis_id="XAU_H10_day_of_week"`, trial_id 10, phase 5 (one trial for the full five-day pre-registered test, per Section 5 of the pre-registration). **Cumulative XAU/USD trial count: 10 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #11 — **FOMC/scheduled-event drift** — is next; needs a small calendar-building step (FOMC meeting dates, free/public) before testing.
