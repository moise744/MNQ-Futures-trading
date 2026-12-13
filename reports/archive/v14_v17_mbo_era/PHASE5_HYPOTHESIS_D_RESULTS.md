# Phase 5 — Hypothesis D Results: Breakout Timing Conditioned on Low ADX

**Result: NEGATIVE. H_D is falsified as specified.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_D_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_d_test.py`.

## 1. What was tested

159 of Hypothesis A's original 352 N=20-day close-breakout signals (45.2%) that also passed a 15-period
Wilder ADX < 20 filter (evaluated the day before the breakout, no lookahead), 2020–2023 development block.
Compared against Hypothesis A's already-logged, unfiltered baseline arm (reused directly, not recomputed,
per the pre-registration's disclosed design).

## 2. Results

| Horizon | n | mean (pts) | 95% CI | p | Baseline (Hyp. A, pts) | Excess |
|---|---|---|---|---|---|---|
| 1d | 159 | +0.94 | [−15.0, +11.7] | 0.779 | −6.59 | +7.53 |
| 5d | 159 | +18.53 | [−29.2, +74.6] | 0.377 | −6.10 | +24.62 |
| 10d | 159 | +76.78 | [−12.6, +218.7] | **0.087** | +16.51 | +60.27 |
| 20d | 159 | +31.43 | [−135.1, +287.2] | 0.490 | −31.59 | +63.01 |

Per the pre-registered decision rule (Section 5): **zero horizons meet all three conditions** (significant
at α=0.05, correct direction, ≥2.0-point excess). The closest, 10-day, misses the significance bar at
p=0.087. **H_D is not supported.**

## 3. An honest characterization of this result — neither a clean null nor a confirmed finding

This is qualitatively different from Hypotheses A and C (clean nulls, p-values nowhere near 0.05) and from
B (one borderline significant result in the *wrong* direction). Here, **all four horizons show a positive
excess over baseline**, directionally consistent with H_D's prediction, and the magnitudes are not small
(+60 to +63 points at the two longer horizons). None crosses the pre-registered significance bar, so the
honest, rule-following conclusion is falsification — **this must not be re-read as "almost confirmed" or
used to justify a follow-up test with a relaxed threshold**, which would be exactly the "modify evaluation
criteria after seeing results" this project prohibits.

**Two things temper any temptation to read more into the directional consistency**: (1) the four horizons
are heavily overlapping (a 20-day forward window shares nearly all of its price path with the 10-day
window), so "all four positive" is much closer to one noisy observation than four independent
confirmations — it should not be weighted as if it were four separate pieces of evidence; (2) the sample is
small (n=159, down from Hypothesis A's 352) and the confidence intervals are correspondingly very wide (e.g.
±150+ points at 20 days) — this test has limited statistical power, so a genuinely null effect and a
genuinely modest real effect would be difficult to distinguish from each other at this sample size. Both of
these are honest limitations of this specific test, not grounds to go looking for a way to get more signals
(e.g., loosening the ADX threshold) after seeing that the current sample was underpowered — that would be
p-hacking dressed up as a power argument.

## 4. Does this invalidate the mechanism?

The specific implication tested (ADX(15)<20-filtered N=20-day breakout continuation) is not supported at the
pre-registered significance level on this data. The directional consistency, while not meeting the bar, is
also not the kind of flatly-contradicting result Hypothesis B produced — this is closer to "inconclusive"
than to "clearly wrong." Combined with §0 of the pre-registration's honest recalibration (ADX-filtered
breakouts are a known technique, not an uncrowded discovery), the most defensible reading is: no evidence
strong enough to act on, from a test that had real power limitations.

## 5. Disposition: closed at this specification, not silently retried

**H_D is closed** — not queued for a relaxed threshold, a different ADX period, or a larger sample via a
different filter, per the same discipline applied to A, B, and C. If this general family of idea (a
trend-strength-conditioned breakout) is revisited later, it should be as a new, independently motivated,
separately pre-registered trial — ideally with a design that addresses the power limitation honestly (e.g.,
a wider development sample, not a relaxed significance bar), not a response to this specific result.

## 6. Running tally — four hypotheses tested, four falsified

Hypotheses A, B, C, and D are now all tested and closed, all falsified per their own pre-registered rules.
This remains, per RESEARCH_RULES.md §1, legitimate and expected research output at this early stage (4 of ~70
logged candidates), not evidence to change methodology. The pattern worth carrying forward: the two "cleaner"
nulls (A, C) were also the two most textbook/crowded ideas tested; the two less-clean results (B's wrong-
direction significance, D's underpowered-but-directionally-consistent result) came from the two more
distinctive mechanisms — worth keeping in mind, not over-interpreting, when choosing what to test next.

## 7. Variant budget

1 trial logged (`H_D_low_adx_breakout`, phase 5, "2020-2023 development block"). **Cumulative count: 6/45.**

**Added 2026-08-02**: this test's underpowered character (§3 above) is now quantified directly —
`reports/PHASE5_POWER_ANALYSIS.md` used this trial's own n=159 sample as one of three real noise references
and found even a true 20-30 point effect would be detected only 10-14% of the time at this sample size. The
falsification per the pre-registered rule stands; the power caveat already given in §3 turns out to be
substantial, not a minor hedge.
