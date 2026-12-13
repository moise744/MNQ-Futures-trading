# Evidence-Gathering: GGGGGGG's Own Multi-Day Extension — A Second Self-Caught Overlapping-Window Artifact

**Not a pre-registered hypothesis test. No variant-budget cost.** A second disclosed self-catch this round,
following the same VXN-closing-window pattern (`VXN_CLOSING_WINDOW_MOMENTUM_EVIDENCE_GATHERING.md`) — recorded
per this project's own transparency culture.

## 1. Motivation

After Hypothesis GGGGGGG's own robustness confirmation (CPCV/leave-one-month-out, `PHASE10_HYPOTHESIS_
GGGGGGG_CPCV_ROBUSTNESS.md`), checked whether the same GEX-amplifying + high-VXN filter, applied to TTTTTT's
own already-validated 10-day holding period (rather than GGGGGGG's own same-day construction), shows an even
stronger effect than TTTTTT's own unconditioned 10-day edge.

## 2. The overlapping-window bug, caught before trusting a striking result

**Initial (buggy) check**: for each of GGGGGGG's own 191 qualifying days, computed the cumulative forward
return through 1, 2, 3, 5, and 10 trading days, treating each of the 191 rows as an independent observation.
Result looked extremely strong and MONOTONICALLY improving: day1 p=0.067 → day2 p=0.053 → day3 p=0.028 → day5
p=0.025 → **day10 p=0.0020** (mean growing from +23.31pt to +154.93pt).

**Root cause, identified before escalating — directly analogous to the already-known JJJ/H47 pooled-P&L bug**:
checking the qualifying dates' own spacing found 92.1% of qualifying days fall within 10 calendar days of the
PREVIOUS qualifying day (median gap: 1 trading day). This means the "191 independent 10-day trades" are
overwhelmingly overlapping in time — the same underlying price action is counted repeatedly across many
different "trades," an inflated, non-independent sample, not 191 genuine bets. This is the identical failure
mode already disclosed for MNQ Hypothesis JJJ and XAU/USD Hypothesis H47 (RESEARCH_RULES.md v17.9): summing/testing
overlapping positions as if they were independent, achievable trades.

## 3. Corrected, genuinely sequential reconstruction

**Fix**: process qualifying days in chronological order; once a trade is opened, skip forward past its own
full 10-trading-day hold before considering the next entry — matching TTTTTT's own already-established
sequential-trade discipline (`tttttt_fullhold_worst_case_mae_evidence_gathering.py`).

**Corrected result**: only **30** genuinely independent, non-overlapping qualifying trades remain (not 191).
mean=+179.92pt, p=0.1480 — a much weaker, non-significant result. Year breakdown: 2020 (n=7, +481.93pt), 2021
(n=3, +613.50pt), 2023 (n=3, +375.50pt) all strongly positive, but **2022 (n=17, the largest single-year
sub-sample) is NEGATIVE (-55.47pt)** — a genuinely unstable, inconsistent pattern across years, unlike
GGGGGGG's own already-formalized same-day version (which showed all 4 years correctly signed).

## 4. Disposition

**Not escalated to a formal trial.** The multi-day extension does not hold up under a correct, non-overlapping
construction — it was substantially an artifact of counting the same underlying price moves multiple times.
GGGGGGG's own already-formally-tested same-day (day-1) construction is unaffected by this catch, since each
of its own 191 observations is a genuinely distinct calendar trading day's own RTH session, with no
cross-day overlap of the kind that contaminated this multi-day extension.

## 5. What is preserved for future use

A second, reinforcing instance of the general lesson already recorded for the JJJ/H47 bug: **any multi-day
holding-period construction must explicitly verify genuine sequential (non-overlapping) trade independence
before trusting a pooled significance test** — a striking, monotonically-improving result across increasing
hold lengths is itself a specific red flag worth checking directly, not just a reassuring sign of a "stronger"
effect.
