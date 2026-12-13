# Phase 5 — Statistical Power Analysis

Diagnostic only, not a hypothesis test. See `scripts/phase5_power_analysis.py` for method. Motivated by
three of six Phase 5 hypotheses (B, D, F) producing directionally-suggestive but non-significant results —
the same open question ("underpowered, or genuinely nothing?") had been flagged three times without being
answered directly. This answers it, quantitatively, using real, already-collected MNQ markout data as the
noise reference — not a synthetic assumption.

**A bug was caught and fixed before trusting any result**: the first run of this analysis resampled each
noise pool without first subtracting its own (non-zero) empirical mean, so the "true effect = 0" sanity
check showed 15–64% false-positive rates instead of the expected ~5% (α). This was caught by treating
effect=0 as a calibration check, not skipped — the same "verify before trusting" discipline as the roll-
adjustment bug caught during Phase 2. Fixed by demeaning each noise pool before injecting a synthetic
effect; the corrected effect=0 rows below all land close to 5% (4–10%, consistent with Monte Carlo noise at
only 100 simulation replicates), confirming the corrected methodology is properly calibrated.


## n=31 (like Hypothesis F)

| True effect (pts) | Detection rate (power) |
|---|---|
| +0 | 6% |
| +2 | 7% |
| +4 | 7% |
| +6 | 10% |
| +8 | 5% |
| +10 | 7% |
| +15 | 9% |
| +20 | 10% |
| +30 | 10% |

## n=159 (like Hypothesis D)

| True effect (pts) | Detection rate (power) |
|---|---|
| +0 | 4% |
| +2 | 11% |
| +4 | 9% |
| +6 | 12% |
| +8 | 9% |
| +10 | 6% |
| +15 | 10% |
| +20 | 11% |
| +30 | 14% |

## n=352 (like Hypothesis A baseline)

| True effect (pts) | Detection rate (power) |
|---|---|
| +0 | 10% |
| +2 | 6% |
| +4 | 7% |
| +6 | 6% |
| +8 | 12% |
| +10 | 12% |
| +15 | 14% |
| +20 | 11% |
| +30 | 30% |

## Conclusion — this project's daily-bar Phase 5 tests are genuinely underpowered, and this is quantified, not assumed

**Even a true effect of 20–30 MNQ points — 10 to 15 times this project's own 2.0-point materiality floor —
is detected only 10–30% of the time** at the sample sizes Hypotheses A/D/F actually produced (159–352 daily
signals, or 31 event-based signals). This is not a surprising result once seen: MNQ's own realized markout
variance at these horizons is large (std ≈ 250–500 points across the three real noise pools used here,
reflecting genuine 10–20-day return dispersion over a period spanning the COVID crash, a strong 2021 rally,
the 2022 bear market, and the 2023 recovery), and a sample of a few hundred daily signals simply cannot pin
down a mean against that much dispersion with high confidence.

**What this does and does not change:**

- **It does not overturn any of Hypotheses A–F's decisions.** Each was correctly evaluated against its own
  pre-registered, fixed-in-advance decision rule, and each is closed exactly as reported — this analysis
  does not reopen any of them, per this project's explicit rule against modifying evaluation criteria after
  seeing results, and per the equally explicit rule against keeping a failed idea alive without genuinely
  new evidence.
- **It does change how much evidentiary weight a "not significant" result from this specific test design
  (daily bars, single fixed-rule signal, ~150–350 observations) should be given.** A null from B, D, or F is
  weaker evidence of "no effect" than a null from a well-powered test would be — it should be read as "not
  demonstrated at this specification," which is exactly how each was already reported, not as "proven
  absent." This project's own communication standard (RESEARCH_RULES.md §6) already requires this distinction; this
  analysis makes the distinction concrete and quantified rather than a vague caveat.
- **Hypothesis C (opening-range breakout) is a useful contrast, not covered by this analysis**: it used
  1,008 signals at much shorter (15–120 *minute*) horizons, where realized dispersion per signal is far
  smaller in absolute point terms than a 10–20 *day* horizon — its own clean null (lowest p=0.292, nowhere
  close to significant) is much better-powered evidence than A/D/F's daily-horizon tests, precisely because
  of the shorter horizon and larger sample, not because its underlying idea was more thoroughly disproven in
  some other sense.

**Design implication for future Phase 5 hypotheses, stated as a preference, not a new rule**: where a
mechanism can be legitimately tested at a shorter horizon with a correspondingly larger sample (as Hypothesis
C could, being intraday and MNQ's own native bar frequency), that test will carry more evidentiary weight per
unit of research effort than an equivalent daily-bar test with a few hundred signals. This does not mean
daily-bar or small-sample event-driven hypotheses (like F) should never be tested — some mechanisms are
inherently daily or event-scale — but any such test's null result must carry this power caveat explicitly,
and this project should not read a growing tally of "falsified" daily-bar hypotheses as strong cumulative
evidence against an MNQ edge existing at all, only as evidence against the *specific, large* effect sizes
these tests could actually have detected.