# Phase 5 — Hypothesis M: Retail-Long Capitulation Reversion — Results

**Result: NOT SUPPORTED — falsified per the pre-registered decision rule.** Executed exactly as specified in
`reports/PHASE5_HYPOTHESIS_M_CAPITULATION_REVERSION_PREREGISTRATION.md`; no threshold, horizon, or decision
criterion was changed after seeing output. Script: `scripts/phase5_hypothesis_m_test.py`.

## 1. Event counts, exactly as the pre-registration's eligibility rule specifies

| Threshold | Never crossed | Crossed too late (<120min remaining) | Eligible events |
|---|---|---|---|
| 330 points (primary) | 1,065 | 13 | **92** |
| 100 points (control) | 638 | 17 | **515** |

92 + 13 = 105, matching `reports/CAPITULATION_THRESHOLD_POWER_ANALYSIS.md`'s pre-registration-stage
occurrence estimate exactly — the eligibility filter (excluding late-session crossings) is the only reason
the usable count is lower than the raw occurrence count, as expected and disclosed in advance.

## 2. Main result

| Horizon | 330pt mean (pts) | 330pt p | 100pt mean (pts) | 100pt p | diff (330−100) | diff p | Cond.1 | Cond.2 |
|---|---|---|---|---|---|---|---|---|
| 15min | +3.96 | 0.356 | −1.15 | 0.475 | +5.10 | 0.252 | No | No |
| 30min | +5.99 | 0.524 | −0.89 | 0.682 | +6.88 | 0.462 | No | No |
| 60min | +15.52 | 0.216 | −0.05 | 0.963 | +15.57 | 0.239 | No | No |
| 120min | +11.17 | 0.448 | +1.67 | 0.525 | +9.51 | 0.578 | No | No |
| Session close | +14.31 | 0.418 | −0.88 | 0.870 | +15.19 | 0.400 | No | No |

**Condition 1 (≥2.0pt materiality and significantly >0) met at 0 of 5 horizons. Condition 2 (330pt effect
significantly larger than 100pt effect) met at 0 of 5 horizons. Both conditions jointly met at 0 of 5
horizons — well short of the required majority (3 of 5).**

## 3. Interpretation — a real-looking point estimate that is not statistically distinguishable from noise

Every horizon's 330-point mean is positive, and grows with horizon (from +3.96 at 15 minutes to +15.5 at 60
minutes) — visually consistent with the predicted bounce direction. **None of it clears significance**: the
smallest p-value across all five 330-point tests is 0.216 (60-minute horizon), far above the 0.05 bar, with
n=92 events. This is not a borderline result narrowly missing significance — the confidence intervals are
wide enough that zero, and even negative values, remain well within the plausible range at every horizon.
The 100-point control shows no consistent pattern either (mixed signs, uniformly non-significant), so
condition 2's comparison is moot in practice — there is no significant primary effect to compare against
the control in the first place.

## 4. Regime breakdown — the point estimate is not even directionally consistent across years

| Year | n | 15min | 30min | 60min | 120min | Close |
|---|---|---|---|---|---|---|
| 2020 | 23 | +19.72 | +32.95 | +55.27 | +66.28 | +29.34 |
| 2021 | 20 | +2.16 | +6.35 | +13.41 | +8.95 | +10.86 |
| 2022 | 44 | −2.70 | −8.69 | −5.70 | −20.26 | +7.43 |
| 2023 | 5 | −2.75 | +9.75 | +27.80 | +43.10 | +19.55 |

**The aggregate positive point estimate is driven almost entirely by 2020** (the COVID-crash year, with by
far the largest per-event bounce magnitude) and, to a lesser extent, 2023's small sample (n=5). **2022 — the
year with the most events (44 of 92, nearly half the entire sample) — shows *negative* point estimates at
three of five horizons**, i.e., continuation, not reversion, following a capitulation-threshold crossing
during that grinding bear-market year. A mechanism claiming a general, repeatable retail-capitulation-
reversion effect should not show its sign flip in the regime contributing the most events. This is a
materially different, more informative finding than the aggregate table alone: **the "effect" is better
described as "2020's crash-and-V-recovery episode," a single, plausibly non-repeating historical event, than
as a persistent structural regularity.**

## 5. What this does and does not falsify

**Does not falsify**: the underlying participant-composition evidence (`reports/
CAPITULATION_CANDIDATE_COT_EVIDENCE_AND_STATUS.md`) — MNQ's retail-long skew is real and remains true
regardless of this result. **Does falsify**: the specific, operationalized claim that crossing a
large-magnitude (330-point), externally-derived downside threshold produces a statistically distinguishable,
regime-independent price reversion at 1-minute-bar resolution over the tested horizons. The mechanism's
plausibility (§2 of the pre-registration) was real; its specific, testable prediction, at this operationalization,
is not supported by this corpus.

## 6. What this does NOT establish

- 2020–2023 development block only; the 2025 holdout and 2024 validation block remain untouched.
- Signal-level test only (RESEARCH_RULES.md §0.16) — no execution, cost, or position-sizing realism applied; moot
  given the signal itself did not clear its own decision rule.
- Does not test whether a *different* threshold, horizon set, or event definition (e.g., conditioning on
  intraday time-of-day, or a genuinely dose-response multi-threshold design) would behave differently — any
  such variant is a new, separately pre-registered trial, not a retroactive adjustment to this one.
- The 2020-concentration finding (§4) is diagnostic, not a proposal to re-test on 2020 alone — that would be
  exactly the after-the-fact regime cherry-picking RESEARCH_RULES.md's own discipline forbids.

## 7. Classification

**H_M is closed at this specification: NOT SUPPORTED.** The point estimates are directionally consistent
with the mechanism at the aggregate level but are statistically indistinguishable from noise at every
horizon, and the aggregate result is not even robust across regimes — the year contributing the most events
(2022) points the opposite way. This is the fifteenth hypothesis tested across this project's Phase 5
program (A–L, ML1, ML2, M): all fifteen falsified. Per this project's own reopening discipline, a further
attempt at this specific participant-composition mechanism would need a materially different operationalization
(not a retry of this exact threshold/horizon design) and its own fresh justification.

## 8. Variant budget

2 trial records logged (`H_M_capitulation_reversion`, one per threshold, phase 5, "2020-2023 development
block") — 1 hypothesis slot consumed per the pre-registration's own bookkeeping convention. **Cumulative
trial count: 30 → 31 of 45.**
