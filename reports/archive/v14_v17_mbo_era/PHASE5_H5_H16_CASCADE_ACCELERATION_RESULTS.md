# Phase 5 — Ideas #5/#16 (Forced-Flow Cascade / Reflexive-Loop Acceleration, Combined) — Results

Pre-registration: `reports/PHASE5_H5_H16_CASCADE_ACCELERATION_PREREGISTRATION.md`, written and committed
before any number below was computed. Tooling: `engine/features/flow_persistence.py::
AccelerationConditionedResponse` (new, architecturally identical to idea #18's already-tested
`BurstConditionedResponse`, substituting an acceleration-relative-to-baseline condition for #18's plain
single-window persistence threshold). Run via `scripts/test_h5_h16_cascade_acceleration.py`. Same four
2020 days used throughout this cycle, `short_window=5s`/`long_window=30s`/`short_threshold=0.5`/
`acceleration_margin=0.15`, first 300,000 events each (discovery/falsification only, RESEARCH_RULES.md 0.20).

## Results

Sign convention (unchanged from idea #18): `diff = mean(accelerating) − mean(unconditional)`; **H5/16's
prediction is positive** (accelerating episodes should be more continuation-favoring than a typical
moment).

| Day | n accelerating | 100ms diff (p) | 500ms diff (p) | 1s diff (p) | 5s diff (p) | 30s diff (p) |
|---|---|---|---|---|---|---|
| 2020-01-02 | 462 | +0.019 (0.351) ns | −0.048 (0.296) ns | −0.029 (0.714) ns | +0.090 (0.250) ns | +0.132 (0.287) ns |
| 2020-03-13 | 848 | −0.141 (0.364) ns | −0.087 (0.694) ns | −0.124 (0.504) ns | **−0.531 (0.046) SIG, wrong** | −0.414 (0.659) ns |
| 2020-06-15 | 896 | −0.037 (0.196) ns | −0.033 (0.478) ns | +0.014 (0.873) ns | −0.008 (0.887) ns | −0.681 (0.186) ns |
| 2020-03-20 | 1,074 | **−0.201 (0.005) SIG, wrong** | **−0.238 (0.024) SIG, wrong** | −0.098 (0.416) ns | −0.184 (0.468) ns | +0.485 (0.410) ns |

## Reading against the pre-registered criteria

**Every day except 2020-01-02 shows a majority-negative (wrong-direction) pattern**, and **all three
significant results found across the entire test are wrong-direction**: 2020-03-13's 5s horizon
(p=0.046), and 2020-03-20's 100ms and 500ms horizons (p=0.005, p=0.024). Pooling across all four days:
15 of 20 horizon-day combinations point the wrong direction, versus 5 pointing the predicted direction (all
non-significant). **This meets the pre-registered falsification bar exactly** ("wrong direction on a
majority of days/horizons").

## Diagnostic (per pre-registration §4): does acceleration outperform idea #18's plain persistence?

At the 5s horizon — the one horizon idea #18's own result specifically hinged on
(`reports/PHASE5_H18_FLOW_PERSISTENCE_RESULTS.md`: "sig. HOLDS at 5s only" language) — this test's
acceleration-conditioned diff is negative on 3 of 4 days (one significantly so) and positive but
non-significant on the fourth. **This does not show acceleration outperforming plain persistence** — if
anything, the acceleration-specific condition tested here shows *more* consistent wrong-direction results
than idea #18's own mixed record. The additional "self-reinforcing, intensifying relative to baseline"
ingredient idea #16 specifically adds beyond plain persistence does not rescue the signal; it does not
appear to help.

## Interpretation

**H5/16, as pre-registered, is REJECTED — a clean falsification, not an ambiguous null.** The specific
claim that *accelerating* one-sided flow (not just persistently one-sided flow, already found weak by idea
#18) predicts continuation is not supported. If anything, **the data leans toward the opposite: episodes of
intensifying one-sided flow are followed by more reversion than a typical moment**, particularly at short-
to-medium horizons on two of four days. This is a genuinely informative negative result, not merely "idea
#18 again" — it specifically tests and rejects the "self-reinforcing/branching-ratio" mechanism idea #16
proposes as an *improvement* over plain persistence, and finds the improvement does not materialize; the
sharper, more specific condition performs no better (arguably worse) than the already-rejected simpler one.

**This adds to a recurring, cross-idea pattern this cycle**: forceful, multi-event, aggressive episodes
(idea #3's genuine sweeps, and now idea #5/#16's accelerating flow) have repeatedly shown *more*
reversion-leaning behavior than their single-event or steady-state counterparts, not the continuation a
naive "momentum begets momentum" reading would predict. Idea #1 (thin-book impact) found a related but
distinct pattern (thick, not thin, books showed larger impact). None of these individually prove a unified
story, and no such unification is claimed here, but the *direction* of surprise — aggressive/forceful
conditions underperforming their naive continuation prediction — has now recurred across three
independently-designed tests (#1, #3, #5/16) and is worth carrying forward as a standing caution against
assuming "more aggressive flow = more momentum" on this corpus.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- The "sharp reversion at exhaustion" half of both #5's and #16's predictions was deliberately not tested
  here (pre-registration §5) — this result speaks only to the "continuation while accelerating" claim,
  which is rejected; it says nothing about whether a *reversion*-based entry (fading an accelerating
  episode) would fare better, which would be a different, fresh hypothesis requiring its own
  pre-registration, not a free pass from this rejection.
- The short/long window choices (5s/30s) and thresholds (0.5, 0.15) are one pre-registered convention;
  different values were not tried and would each need separate pre-registration.
- Signal-level diagnostic only (RESEARCH_RULES.md 0.16) — no fill probability, queue position at entry, execution
  cost, or window constraint applied.

## Classification

**H5/16: REJECTED.** A clean falsification of the specific "acceleration beyond baseline predicts
continuation" claim, with the interesting secondary observation that the effect leans toward reversion
instead, consistent with a recurring pattern this cycle where forceful/aggressive conditions have
underperformed their naive continuation prediction (echoing idea #3's and, in a different form, idea #1's
findings).

## Multiple-comparisons / variant-budget note

**Cumulative trial count: 10 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7 [H7a/H7b/H7c] =
trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial 6, idea #3 = trial 7, idea #15 = trial 8,
idea #1 = trial 9, idea #5/#16 = trial 10).
