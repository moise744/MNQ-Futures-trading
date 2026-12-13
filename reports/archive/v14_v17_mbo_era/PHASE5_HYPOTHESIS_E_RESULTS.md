# Phase 5 — Hypothesis E Results: Reversed Momentum-Confirmation ("Overextension Fade") on MNQ

**Result: NEGATIVE. H_E is falsified as specified.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_E_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_e_test.py`.

## 1. What was tested

336 "overextension fade" signals (221 short-fades of a new 10-day-high + 3-consecutive-up-close extension,
115 long-fades of the symmetric down-extension) on MNQ's continuous front-month daily series, 2020–2023
development block. Forward markouts at 1/5/10/20-day horizons, tested against an unconditional baseline
(mean forward return across every day in the window).

## 2. Results

| Horizon | n | mean (pts) | 95% CI | p | Baseline (pts) | Excess |
|---|---|---|---|---|---|---|
| 1d | 336 | +10.89 | [−5.5, +27.6] | 0.204 | +5.78 | +5.11 |
| 5d | 334 | −2.44 | [−46.3, +49.4] | 0.997 | +29.03 | −31.47 |
| 10d | 332 | −4.34 | [−79.5, +77.9] | 0.964 | +57.30 | −61.65 |
| 20d | 326 | −7.38 | [−144.5, +124.6] | 0.866 | +109.39 | −116.77 |

No horizon is remotely close to significant (lowest p=0.204 at 1d). **H_E is not supported.**

## 3. An honest note on the widening "excess," so it isn't misread

The excess-vs-baseline becomes more strongly negative at longer horizons (+5.1 at 1d down to −116.8 at 20d).
**This does not mean the fade signal is "getting more wrong" over time** — it primarily reflects that the
unconditional baseline itself grows steadily (+5.8 to +109.4 points), consistent with the strong overall
2020–2023 bull market, while the fade arm's own mean markout stays close to zero at every horizon (never
exceeding ±11 points). A near-zero, two-sided signal will mechanically look increasingly "behind" an
always-long baseline as the horizon lengthens during a trending sample — this is a property of the
comparison, not new evidence against the mechanism. The decision, in any case, does not depend on this
distinction: no horizon met the significance threshold at all, so the qualitative conclusion (falsified) is
unambiguous regardless of how the excess figure is interpreted.

## 4. Does this invalidate the mechanism?

The specific implication tested — that a systematic-trend-follower crowding/unwind effect produces a
detectable fade opportunity after a 10-day-high-plus-3-consecutive-close extension — is not supported on
2020–2023 MNQ daily data. As stated in the pre-registration's own §0, the underlying idea (fading
overextension) is a common retail concept, so a null result here doesn't contradict prior expectations set by
the staleness gate. The more specific, index-targeted crowding argument developed in this pre-registration
also finds no support at this specification — though, as with all four prior negative results, this
falsifies the *specific test*, not every conceivable version of the underlying idea.

## 5. Disposition: closed

**H_E is closed** at this specification — not queued for a different N, a different consecutive-close
count, or a different horizon set. This was the single most source-specific, targeted hint anywhere in the
Phase 1 catalog (the author explicitly named "stocks and stock indices" as the intended application), and it
still did not survive contact with MNQ's own data — a useful, concrete reminder that even an unusually
specific practitioner tip is exactly as unverified as any other rank-6 source claim (RESEARCH_RULES.md §0.12) until
independently tested.

## 6. Running tally — five hypotheses tested, five falsified

A, B, C, D, and E are now all tested and closed. Per RESEARCH_RULES.md §1, this remains legitimate, expected research
output (5 of ~70 logged candidates), not evidence to change methodology or stop searching. Candidate #147
(reversal-after-shock, surfaced during Hypothesis B) remains the next flagged candidate requiring its own
mechanism development — held back from earlier sessions specifically to avoid testing it too soon after the
tempting result that produced it.

## 7. Variant budget

1 trial logged (`H_E_overextension_fade`, phase 5, "2020-2023 development block"). **Cumulative count:
7/45.**
