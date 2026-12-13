# Phase 5 — Hypothesis L Results: Intraday VWAP-Deviation Reversion

**Result: NOT SUPPORTED — falsified per the pre-registered decision rule.** Executed exactly as specified in
`reports/PHASE5_HYPOTHESIS_L_PREREGISTRATION.md`; no definition, threshold, or decision rule was changed after
seeing output. Full console output and script: `scripts/phase5_hypothesis_l_test.py`.

## 1. Infrastructure verified before use

`engine/features/session_vwap.py` (the session-reset cumulative VWAP, genuinely new to this project) was
checked against a hand-computed synthetic boundary case (`scripts/validate_session_vwap.py`) before this test
ran — all four checks passed (session boundary falls exactly at 23:00 UTC; cumulative VWAP matches hand
arithmetic within a session; a new session correctly resets rather than carrying over the prior session's
accumulation; accumulation persists correctly across a full day once reset). Per this project's "verify via
boundary case" discipline.

## 2. Results

| Horizon | n | mean (pts) | 95% CI | p | baseline | excess |
|---|---|---|---|---|---|---|
| 5m | 3,608 | +0.415 | [−0.265, +1.124] | 0.220 | +0.026 | +0.390 |
| 15m | 3,577 | +0.845 | [−0.386, +2.233] | 0.181 | +0.076 | +0.768 |
| 30m | 3,522 | +0.353 | [−1.749, +2.623] | 0.699 | +0.153 | +0.200 |
| 60m | 3,375 | −1.062 | [−4.607, +2.604] | 0.588 | +0.306 | −1.367 |

3,625 fresh threshold-crossing signals detected over the 2020-2023 development block; 27,044 bars excluded
during the ATR(20) daily warmup period; 418 horizon-observations dropped for crossing a session boundary, per
the pre-registration's explicit exclusion rule.

**No horizon meets the pre-registered decision rule** (α=0.05 significance, positive direction, ≥2.0-point
excess over baseline, at ≥2 of 4 horizons). Zero horizons are even nominally significant at α=0.05.

## 3. Honest characterization — not a clean null, an underpowered-looking one

Unlike Hypotheses A, C, E, and H (whose point estimates sat close to zero with tight confidence intervals),
**this result is directionally consistent but noisy**: three of four horizons (5m, 15m, 30m) show a positive
excess over baseline, and 15m's confidence interval — while including zero — extends up to +2.23 points,
comfortably past the materiality floor. This is a materially different texture from a "the effect clearly
isn't there" result; it is closer to "there might be a small positive effect, but this sample cannot
distinguish it from noise at the required confidence level." The 60m horizon's flip to negative, with the
widest CI of the four, is consistent with reversion effects (if real at all) decaying or reversing by an hour
out — plausible, but not established by this test, which was not designed to resolve horizon-decay shape.

This places Hypothesis L in the same category as Hypotheses B, D, and I (previously observed pattern:
distinctive-but-not-maximally-crowded ideas tend to produce ambiguous, wide-CI results rather than clean
confirmation or clean rejection) — consistent with, not a new departure from, the pattern already logged in
`PHASE5_HYPOTHESIS_I_RESULTS.md` §6 and reaffirmed here as a sixth instance (B, D, F, I, J's 1d-negative
finding, and now L).

## 4. A discovered methodological footnote, disclosed rather than silently absorbed

Building this test's session-aware daily ATR(20) surfaced an honest observation about every *prior* daily-bar
Phase 5 hypothesis (A, B, D, E, F, H, I, J, K): their "daily bars" were constructed via calendar-date
resampling (midnight UTC boundaries), not the corpus's actual, Phase-2-audited CME session boundary (23:00
UTC). This means roughly the final hour of each real trading session (23:00–00:00 UTC) was historically
attributed to the *next* calendar day's bar in every one of those tests, not the session it actually belonged
to. **This is not grounds to retest any of those nine hypotheses**: each one's own decision rule compared a
signal arm against a baseline computed under the *same* (slightly off) daily-bar convention, so the internal
comparison in each case remains valid — a consistent, if imprecise, definition of "day" applied uniformly
within each test, not a differential bug favoring one arm over another. It is logged here as a footnote for
any *future* daily-bar work: constructing daily bars via the 23:00 UTC session boundary (as this test did,
via `build_session_daily_bars`) is the more precise convention and should be the default going forward,
not calendar-date resampling.

## 5. Does this invalidate the mechanism?

The VWAP-execution-benchmark mechanism itself is not disproven — the moderate-magnitude, directionally-
consistent-but-non-significant result leaves open whether a real, modest effect exists that this specific
operationalization (0.5×ATR threshold, fresh-crossing-only, these four horizons) lacks the power to detect
cleanly, versus there being nothing there at all. This is the same honest, unresolved power question already
carried forward from `PHASE5_POWER_ANALYSIS.md` and reaffirmed, not newly discovered, by this result. Per
this project's standing rule against retesting a hypothesis with loosened criteria after seeing a near-miss,
this specification is closed at this result — a future revisit (a different threshold multiple, additional
horizons, or a formal power calculation specific to this signal) would require its own independent
motivation and separate pre-registration, not a response to this result's own texture.

## 6. Disposition: closed

**H_L is closed at this specification.** Twelve hypotheses now tested (A–L): eleven falsified/closed cleanly
or near-cleanly, one (J) methodologically corrected by K. No candidate has yet met this project's joint
significance-and-materiality bar.

## 7. Variant budget

1 trial logged (`H_L_intraday_vwap_deviation_reversion`, phase 5, "2020-2023 development block"). **Cumulative
count: 14/45.**
