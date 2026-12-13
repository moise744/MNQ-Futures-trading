# Phase 5 — Hypothesis B Results: Structural-Break "Slow Regime Recognizer" Continuation

**Result: NEGATIVE. H_B (continuation) is falsified as specified.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_B_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script: `scripts/phase5_hypothesis_b_test.py`.

## 1. What was tested

207 CUSUM-detected structural-break events on MNQ's continuous front-month daily series, 2020–2023
development block only (threshold = 2 standard deviations of *this window's own* daily log returns,
0.02822, deliberately not reusing Phase 2's full-corpus threshold to avoid leaking 2024–2025 information
into a development-block-only test). Signal direction matched the triggering branch (continuation, per the
mechanism's own stated implication). Forward markouts at 1/5/10/20-day horizons, tested against both a
zero-mean null and an unconditional baseline drift (mean forward return across every day in the window,
representing constant long exposure/beta).

## 2. Results

| Horizon | n | CUSUM mean (pts) | 95% CI | p | Baseline drift (pts) | Excess vs. baseline | Significant? |
|---|---|---|---|---|---|---|---|
| 1d | 207 | −20.76 | [−45.8, −0.5] | **0.047** | +5.78 | −26.54 | Yes, but wrong direction |
| 5d | 206 | −19.59 | [−64.2, +7.3] | 0.129 | +29.03 | −48.62 | No |
| 10d | 206 | −24.24 | [−82.1, +26.7] | 0.300 | +57.30 | −81.54 | No |
| 20d | 205 | −4.33 | [−99.2, +85.3] | 0.928 | +109.39 | −113.72 | No |

Applying the pre-registered decision rule (Section 6): support requires ≥2 horizons that are significant,
in the continuation (positive) direction, and exceed the baseline by ≥2.0 points. **Zero horizons qualify** —
the one significant horizon (1d) is significant in the *opposite* direction from what H_B predicted, and
every horizon's excess over baseline is strongly negative, not positive. **H_B is not supported.**

## 3. Why it failed, and an incidental observation that must NOT be treated as a finding

**Why H_B failed**: no evidence that CUSUM-detected shocks are followed by continuation in MNQ's 2020–2023
daily data. If anything, the data point the opposite way — CUSUM event days are consistently followed by
below-baseline (in three of four horizons, outright negative) forward returns, with the 1-day horizon
reaching nominal significance (p=0.047) in the *reversal* direction.

**This reversal signal is explicitly flagged as an unplanned, incidental observation — not a confirmed
finding, and not adopted here.** Two reasons for restraint, stated plainly per RESEARCH_RULES.md's multiple-testing
discipline: (1) this trial tested 4 horizons; finding one at p=0.047 (barely under the 0.05 threshold) is
weak, unremarkable evidence on its own — almost exactly the base-rate false-positive frequency the Phase 3
infrastructure validation (last session) demonstrated a well-calibrated 4-horizon test should produce
roughly 1-in-4 times by chance alone; (2) short-horizon reversal-after-a-sharp-move is itself a
well-documented, heavily-traded phenomenon (mean reversion after overreaction/liquidity-provision dynamics),
so even if genuine, it would carry significant staleness risk (§0.7). **Per this project's explicit rule
against expanding hypotheses after observing outcomes, this observation is logged as a new, distinct,
untested candidate for a possible future, independently pre-registered trial — it is not folded into this
trial's conclusion, and H_B's own result (falsified) stands as reported above regardless of this
observation.**

**Does this invalidate the "slow regime recognizer" mechanism entirely?** It falsifies the *continuation*
implication tested here, at daily resolution, with this exact CUSUM specification, on 2020–2023 MNQ data.
The underlying mechanism (slow adjustment to a genuine regime change) is not disproven in general — only
this specific, falsifiable prediction from it (continuation over 1–20 days) is disproven here.

## 4. Disposition: closed, one new candidate logged for the catalog

**H_B (structural-break continuation) is closed** at this specification — not queued for threshold or
horizon adjustment, per the same discipline applied to Hypothesis A. **New candidate logged, not tested**:
short-horizon (≈1-day) reversal following a CUSUM-detected shock, on MNQ daily bars. This requires its own
mechanism statement beyond "the opposite of what I originally predicted" (§0.6 — a real, stated reason a
reversal would occur, e.g. overreaction/liquidity-provision dynamics, not just "the data went this way"),
its own economic-materiality check (the significant 1d excess of −26.5 points net of baseline is
*directionally* real but needs its own materiality floor decided in advance, not reverse-engineered from
this number), and its own independent pre-registration before being tested — added to the Phase 4 catalog
as a flagged follow-up, explicitly not promoted to Tier 1 without that work being done first.

## 5. Variant budget

1 trial logged (`H_B_structural_break_continuation`, phase 5, "2020-2023 development block"). **Cumulative
count: 4/45.**

**Added 2026-08-02**: this test's n=207 daily-bar sample is in the range later shown (`reports/PHASE5_
POWER_ANALYSIS.md`) to have low statistical power even for true effects well above this project's
materiality floor. The falsification per the pre-registered rule stands, but should be read as "not
demonstrated at this specification," not as strong evidence the underlying mechanism is absent.
