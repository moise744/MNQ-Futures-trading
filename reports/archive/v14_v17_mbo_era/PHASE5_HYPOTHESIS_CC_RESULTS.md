# Phase 5 — Hypothesis CC Results: Weekly Value Area Breakdown → 1-Day Reversion — FALSIFIED

**Result: NOT SUPPORTED.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_CC_PREREGISTRATION.md`
— no definition, threshold, or decision rule was changed after seeing output. Full console output and script:
`scripts/phase5_hypothesis_cc_weekly_va_breakdown.py`.

## 1. What was tested

209 weekly Value Area profiles (2020-2023 development block), built on the now-canonical, bug-fixed
`build_fully_corrected_profile` trading-day construction. Signal: a new week's first trading day closes below
the immediately prior week's Value Area Low. Target: the 1-trading-day-forward return from that close — a
faster horizon than H_S's own 5-day one, chosen because the mechanism predicts a weekly-stale reference should
resolve faster than a daily one, not slower (see pre-registration §1-2 for the full mechanism and timeframe
justification).

## 2. Result

**Not significant, though correctly signed and material.** n=45 effective bets (0 overlapping label windows,
verified directly), mean **+18.33 pts**, p=**0.5116**, 95% CI **[−37.12, +74.41]** — a wide interval comfortably
spanning zero. The point estimate is positive and clears the 2.0pt materiality floor, consistent with the
predicted direction, but the evidence is far too weak to distinguish from noise at this sample size.

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.5116 ≥ 0.05).

Regime breakdown (descriptive): 2020 n=9 mean+18.50 p=0.837; 2021 n=9 mean−1.61 p=0.928; 2022 n=18 mean+24.53
p=0.606; 2023 n=9 mean+25.69 p=0.599. Every year except 2021 (near-zero, not negative) is directionally
positive, but every single year is individually far from significant — consistent with a genuinely weak or
absent effect, not one masked by a single bad regime the way H_S's 2022 was.

## 3. Interpretation

**Established fact**: this specific multi-timeframe extension of H_S's mechanism — weekly reference, 1-day
reaction — does not show a statistically distinguishable effect in this corpus. The small sample size (45
weekly breakdown events across 4 years, vs. H_S's own 141 daily events) limits this test's own power
considerably; a wide CI spanning both a plausible real effect and zero means this result is closer to
"underpowered, no evidence found" than "cleanly disproven." Per RESEARCH_RULES.md §6, this is reported as NOT SUPPORTED
under the pre-registered rule, not overclaimed as "proof the mechanism doesn't generalize."

**What this does and does not mean for H_S itself**: this does **not** weaken H_S's own (already marginal,
p=0.0560) daily-level finding — H_S stands on its own evidence, per RESEARCH_RULES.md 0.12's per-claim evidence
standard, regardless of whether a different-timeframe extension of the same underlying idea also holds. It is
a mildly informative negative data point suggesting the daily-level effect, if real, may be closer to a
daily-liquidity-cycle-specific phenomenon than a scale-free auction-theory pattern that generalizes cleanly
across timeframes — stated as a hypothesis for future consideration, not a conclusion this single test can
support on its own.

## 4. Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A at this timeframe/horizon combination).** Not queued for a
relaxed threshold, a different reaction horizon, or a larger sample via a corpus extension — a genuinely
different horizon choice (e.g., 2-trading-day forward) would be a new, separately-justified hypothesis variant
(0.19), not a re-run of this one, and is not currently planned given the weakness of this result (large CI,
correctly signed but far from significant even directionally consistent across years).

## 5. Variant budget

Trial logged: `hypothesis_id="H_CC_weekly_value_area_breakdown_1d_reversion"`, trial_id 56, phase 5. **First
trial under the v17.4-raised 75-trial ceiling — genuine MNQ trial count now 53 of 75, 22 remaining.**
