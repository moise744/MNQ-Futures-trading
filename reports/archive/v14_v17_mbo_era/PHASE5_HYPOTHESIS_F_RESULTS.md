# Phase 5 — Hypothesis F Results: Pre-FOMC Announcement Drift on MNQ

**Result: NEGATIVE. H_F is falsified as specified.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_F_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_f_test.py`.

## 1. What was tested

31 of 31 verified, regularly-scheduled FOMC announcement dates (2020–2023, independently confirmed against
the Federal Reserve's own published calendars, not recalled from memory) matched to a trading day. Long
signal entered at each event's T−1 close, forward markouts at 1/2/3/5-day horizons, tested against an
unconditional baseline and a mechanism-consistency check (Section 5 of the pre-registration).

## 2. Results

| Horizon | n | mean (pts) | 95% CI | p | Baseline (pts) | Excess |
|---|---|---|---|---|---|---|
| 1d | 31 | +77.55 | [−23.7, +175.3] | 0.121 | +5.78 | **+71.77** |
| 2d | 31 | +5.30 | [−113.8, +109.6] | 0.948 | +11.54 | −6.24 |
| 3d | 31 | +25.29 | [−115.9, +161.7] | 0.711 | +17.40 | +7.89 |
| 5d | 31 | +35.43 | [−97.9, +169.8] | 0.639 | +29.03 | +6.40 |

**Decision rule**: horizon 1 is not statistically significant (p=0.121) — condition 1&2 fails outright, so
H_F is not supported regardless of the mechanism-consistency check (which, for the record, *did* pass: the
2d/3d/5d excesses are all much smaller than horizon 1's, exactly the "concentrated in the pre-announcement
window, not general drift" pattern the mechanism predicted — but this alone cannot substitute for the
missing statistical significance).

## 3. An honest characterization — the most suggestive-looking result of the six tested so far, but explicitly not evidence

This point estimate is larger, and its shape more consistent with the stated mechanism, than any of
Hypotheses A–E: a +71.8-point excess at horizon 1, essentially unrepeated at later horizons, is exactly the
concentrated pre-announcement pattern the mechanism specifically predicted, not a coincidental generic drift
spread evenly across horizons. **This must not be read as "almost confirmed" or as grounds for any special
treatment.** The pre-registration stated the reason plainly *before* this result existed: only 31 events
exist in the entire development block, a much smaller sample than any prior Phase 5 test (159–352 signals),
and the resulting confidence interval is enormous (±100+ points) — this test simply does not have the
statistical power to distinguish a real, sizeable effect from an unusually large run of noise at this sample
size. A large point estimate with a wide, zero-straddling confidence interval is not evidence of an effect;
it is evidence of high uncertainty. The pre-registered decision rule exists precisely to prevent an
attractive-looking point estimate from being reported as a finding when the actual statistical test doesn't
support it — applied here exactly as designed.

## 4. Does this invalidate the mechanism?

Pre-FOMC drift is not shown to be present in MNQ's 2020–2023 data at a statistically defensible level — but
unlike Hypotheses A, C, and E's clean nulls, this result does not cleanly argue against the mechanism either;
it is genuinely inconclusive due to sample size, a limitation stated in advance rather than discovered after
the fact. Extending the test to a larger sample (e.g., waiting for more FOMC dates to accumulate, or
incorporating FOMC dates from outside the 2020–2023 development block) is **not done here** — that would
require either extending into the 2024 validation year (against the holdout discipline, since this remains
exploratory Phase 5 work) or waiting for real time to pass, neither of which is a same-trial adjustment.
Any future revisit is a new, separately motivated, separately pre-registered trial.

## 5. Disposition: closed, with a note for the record

**H_F is closed** at this specification. Flagged explicitly for any future revisit: if this general category
(scheduled macro-event risk premia) is tested again, the small-sample power limitation identified here in
advance — not after the fact — should inform the design (e.g., a longer sample period, or combining multiple
related scheduled-event types) rather than being treated as a surprise.

## 6. Running tally and an updated reflection — six hypotheses tested, six falsified, a pattern by test type

A, B, C, D, E, and F are now all tested and closed. Per RESEARCH_RULES.md §1, six falsified ideas out of ~70 logged
candidates remains legitimate, expected research texture, not evidence to change methodology or stop
searching. An updated version of the pattern first named after Hypothesis D (`PHASE4_PRIORITIZED_RESEARCH_
QUESTIONS.md` §7): the two cleanest nulls (A, C) were the most crowded/textbook ideas; three of the remaining
four (B, D, F) showed some directionally-suggestive-but-not-significant signal, while only E was both
distinctive *and* cleanly null. This project's own two structural constraints — a comparatively short
development sample (4 years) and, for event-driven ideas like F, few event occurrences — mean genuinely
modest effects may be difficult to detect with statistical confidence at this stage. This remains a stated,
open uncertainty (per this session's own explicit instruction to state uncertainty rather than resolve it
prematurely), not grounds to loosen any hypothesis's evaluation bar.

## 7. Variant budget

1 trial logged (`H_F_pre_fomc_drift`, phase 5, "2020-2023 development block"). **Cumulative count: 8/45.**

**Added 2026-08-02**: this trial's own n=31 return series was used directly as one of three real noise
references in `reports/PHASE5_POWER_ANALYSIS.md`, which found detection rates of only 5-10% even for true
effects up to 30 points at this sample size — the smallest, least-powered of the three scenarios tested. The
falsification per the pre-registered rule stands; this is the strongest quantitative confirmation yet that
the power limitation flagged in advance (Section 4 of the pre-registration) was real and substantial, not a
formality.
