# Phase 5 — Hypothesis P Results: Pooled Scheduled-Announcement Drift on MNQ (FOMC + CPI + NFP)

**Result: NEGATIVE. H_P is falsified as specified.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_P_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_p_test.py`.

## 1. What was tested

126 distinct event-days (31 FOMC + 48 CPI + 48 NFP, minus 1 same-day overlap; 125 matched to a T-1 trading
day), 2020–2023, using CPI/NFP dates newly verified this session (`data/econ_calendar/`, see the
pre-registration §0 for the full verification log) — resolving a data blocker that had stopped this exact
candidate across two prior dedicated owner-directed sessions. Long signal entered at each event's T-1 close,
forward markouts at 1/2/3/5-day horizons, tested against an unconditional baseline and the same
mechanism-consistency check used for Hypothesis F.

## 2. Results

| Horizon | n | mean (pts) | 95% CI | p | Baseline (pts) | Excess |
|---|---|---|---|---|---|---|
| 1d | 125 | +15.83 | [−23.9, +53.2] | 0.450 | +5.78 | +10.06 |
| 2d | 125 | −9.12 | [−66.3, +44.8] | 0.740 | +11.54 | −20.66 |
| 3d | 125 | +2.20 | [−64.1, +65.0] | 0.962 | +17.40 | −15.20 |
| 5d | 125 | +22.87 | [−48.2, +90.4] | 0.527 | +29.03 | −6.16 |

**Decision rule**: horizon 1 is directionally positive and economically material (+10.06 points, above the
2.0-point floor) but not statistically significant (p=0.450) — condition 1&2 fails, so H_P is not supported.
The mechanism-consistency check passes on its own terms (no later horizon dwarfs horizon 1), but per the
pre-registration this cannot substitute for the missing significance.

## 3. The most informative comparison this project has run in a while: pooling made the result *weaker*, not stronger

This is worth stating plainly rather than filing as an ordinary null. Hypothesis F's own horizon-1 result (31
FOMC-only events) was **+71.77 points excess, p=0.121** — the single most suggestive-looking point estimate
of Hypotheses A–F, explicitly *not* treated as evidence at the time because of its enormous confidence
interval and tiny sample. The entire premise of Hypothesis P was that quadrupling the event count (to 126)
would sharpen that same underlying signal, per Savor & Wilson's own broader claim that the effect is not
FOMC-specific.

**Pooling in more, independently-verified events shrank the point estimate by roughly 7x (71.77 → 10.06) and
made the p-value worse, not better (0.121 → 0.450).** This is exactly the signature of regression to the
mean: F's own +71.77-point estimate was very likely an artifact of its small sample (31 events, an enormous
CI of ±100+ points already flagged at the time as "high uncertainty, not evidence of an effect") rather than
a genuine, larger effect that a bigger sample would confirm and sharpen. Having the data to actually run this
comparison — rather than being permanently stuck speculating about it — is itself the direct payoff of
resolving this session's CPI/NFP data blocker, independent of which way the result came out.

## 4. Does this invalidate the underlying academic finding?

No — Savor & Wilson (2013) is not disproven by one MNQ-specific, 2020–2023 test any more than Hypothesis N's
falsification disproved time-series momentum at the asset-class level. This closes the specific implication
tested (pooled FOMC+CPI+NFP T-1 drift, on MNQ, at this materiality floor, over this 4-year sample) to this
project's own evidentiary standard. It also does not retract Hypothesis F's own disposition — F remains
closed at its own, narrower specification; P is a new, independently falsified hypothesis per RESEARCH_RULES.md §0.22,
not a retroactive correction of F.

## 5. Category 6 disposition: unblocked and now tested

Per `MNQ_EDGE_DISCOVERY_PHASE_SURVEY.md` Category 6, this candidate was the one remaining non-data-blocked
scheduled/structural-event lead (options-dealer gamma/pinning remains separately blocked on unowned options
data). **Category 6 is now fully closed**: every accessible sub-question has been tested and falsified
(Hypothesis F, Hypothesis H, and now Hypothesis P), and the one previously-inaccessible sub-question has been
resolved and tested to a clean negative result rather than remaining a standing "what if" for future
sessions to keep re-raising.

## 6. Disposition: closed

**H_P is closed at this specification.** Eighteen hypotheses now tested across this project's full v15.0
Phase 5 program (A–P, ML1, ML2, M — N and O bring the letter-named sequence to eighteen total individual
mechanisms including the two multivariate reopenings): all eighteen falsified.

## 7. Variant budget

1 trial logged (`H_P_pooled_scheduled_announcement_drift`, phase 5, "2020-2023 development block").
**Cumulative count: 38/45, 7 remaining.**
