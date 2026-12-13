# Phase 8 Follow-up — Hypothesis S: Delayed, Next-Session-Confirmed Entry vs. Immediate Entry

**Not a new hypothesis test.** A genuine higher-timeframe-mechanism/lower-timeframe-execution design (RESEARCH_RULES.md
0.16, explicitly encouraged by the owner's standing directive) applied to the already-validated H_S mechanism:
does waiting one extra session for confirmation that a Value Area breakdown isn't simply continuing to fall —
a common practitioner "don't catch a falling knife" concern with mean-reversion entries — improve outcomes
relative to the already-validated immediate-entry-at-signal-close rule? Diagnostic Stage 2 execution-structure
engineering, not logged against the variant budget (same convention as the prior stop-comparison follow-ups).

## Design

For every H_S signal day *t* (identical construction to the original Hypothesis S trial): classify day *t+1*
as **CONFIRMED** if `close(t+1) > close(t)` (price did not continue falling the day right after the signal) or
**UNCONFIRMED** otherwise. Compare immediate entry (`close(t)` → `close(t+5)`, the already-validated rule)
against a delayed, confirmed-only entry (`close(t+1)` → `close(t+6)`, skipping UNCONFIRMED signals entirely,
holding 5 trading days from the *actual* entry).

## Result

| Construction | n | Mean (pts) | p |
|---|---|---|---|
| (a) Baseline, all signals (already-validated H_S rule) | 171 | +84.96 | 0.0044 |
| (a2) Baseline, matched to the CONFIRMED subset only | 94 | **+199.39** | 0.0000 |
| (b) Delayed entry, same CONFIRMED subset | 94 | **+71.92** | 0.0508 |
| (c) UNCONFIRMED subset, under the baseline rule | 77 | −54.74 | 0.1988 |

**Delaying entry by one session makes the result meaningfully worse, not better** (+199.39 → +71.92, a loss of
127.47 points, and the significance itself nearly disappears, p=0.0508). The reason is mechanical, not a
methodology artifact: the CONFIRMED subset's outsized baseline return is driven substantially by the very
day-1 price action used to define "confirmed" in the first place — waiting to enter until *after* that
confirming move has already happened means giving up most of the gain that made the subset look strong.

## A genuinely interesting descriptive byproduct, disclosed honestly rather than acted on

The UNCONFIRMED subset (77 of 171 signals, 45%) shows a **directionally negative** (though not individually
significant, p=0.1988) baseline return — meaning H_S's overall edge is concentrated in, and substantially
carried by, the 55% of signals that happen to see continued reversion the very next session, while the other
45% contribute little or slightly negative average return. This is a real, informative fact about *where* the
edge lives within the mechanism (front-loaded in the first post-signal session, not evenly spread across the
5-day hold), **not** an actionable filter — knowing in advance which bucket a given signal will fall into
would require information not available at the moment of entry (this is exactly what "confirmed vs.
unconfirmed" measures, one day *after* the decision would need to be made). Using it as an entry filter is
exactly the mechanical circularity this test itself demonstrates fails. A genuinely different, already-observable-
at-signal-time feature that happened to predict this split would be a legitimate new hypothesis candidate for
the future — none is proposed or tested here.

## Interpretation

This is an honest negative result for the specific execution-structure idea tested, and it is informative
rather than a wasted diagnostic: it rules out a natural-sounding "wait for confirmation" refinement before
anyone spends effort building it into a deployable strategy, and it sharpens understanding of H_S's own return
distribution (concentrated in the immediate post-signal session) in a way that's relevant to any future
execution-engineering work on this mechanism.

## Disposition

Diagnostic, not logged against the variant budget. Does not change H_S's own Category C classification, its
existing entry rule (immediate entry at signal close remains the validated construction), or either
previously-tested stop design. Not a candidate for reopening or further variation — the mechanical reason this
specific idea fails is well understood, not a case of "disappointing result, try a different parameter."
