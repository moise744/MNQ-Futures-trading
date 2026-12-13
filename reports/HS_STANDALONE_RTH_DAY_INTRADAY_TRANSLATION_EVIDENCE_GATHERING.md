# H_S — Standalone RTH-Day Intraday Translation — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.418).
**Status:** Owner-directed interactive session work on the already-live H_S strategy — Stage 2
execution-layer research on top of the already-registered mechanism, matching the precedent of
the existing Phase 8 intraday-execution-layer work. Not logged against any variant budget.
H_S's own frozen daily-level signal and stop are entirely unmodified.

## 1. Motivation

The owner asked directly: can H_S be made intraday-compatible? Two prior attempts are already in
the record and both failed or fell short:

- **Hypotheses KK/LL** (`reports/MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md`) tested
  whether the reversal completes on the SAME DAY as the breakdown itself (enter on the first
  intraday cross below the prior day's VAL, exit that same day's close) — FAILED decisively:
  full-24h n=632 p=0.2364; RTH-only n=556 p=0.7752 (weaker still).
- **The day-5 midday-exit/re-entry overlay** (`PHASE8_HYPOTHESIS_S_INTRADAY_EXECUTION_LAYER_
  INVESTIGATION.md`) refines the *exit* on days 1-4's own still-intact overnight hold — real in
  direction but the paired improvement over baseline was never statistically significant, and it
  never removes the overnight exposure from days 1-4 regardless.

This screen tests a third, genuinely different question, motivated directly by the already-
existing Phase 8 intraday-characterization table (which decomposes the 5-day hold's own net move
into an overnight component and an RTH component per hold-day, showing hold-days 1, 3, and 4 each
carry a real positive RTH-move contribution while 2 and 5 do not): **once the market has had at
least one full night to digest an unconfirmed Value-Area breakdown, does that SPECIFIC later
session's own RTH move — entered fresh at THAT day's own open, exited at THAT day's own close,
zero overnight exposure for the trade itself — show a standalone, independently significant
reversal?** This is a genuinely intraday-compatible construction if any hold-day clears both
gates on its own terms: unlike KK/LL, the reversal is not required to complete inside the
breakdown day itself; unlike the day-5 overlay, the trade never carries overnight risk at all.

## 2. Construction

Reuses H_S's own actual live signal (a session's own RTH close below the *prior* session's
Value Area Low, the frozen MIN_GAP-deduplicated construction already used throughout
`HYPOTHESIS_S_CONSOLIDATED_STATUS.md` and `HS_DAILY_WEEKLY_MONTHLY_YEARLY_PNL_2020_2024.md`) —
not a different trigger definition. For each signal day D and each hold-day offset k ∈ {1..5},
the candidate trade enters at day D+k's own RTH open and exits at day D+k's own RTH close.
Verified via a hand-built boundary case (`_self_test()`) before trusting real data: a signal at
row_idx=2 with k=1 must resolve to row 3's own open/close, never the signal day's own, and a
target day beyond the available profile must be correctly excluded. Fully causal: the signal is
known at day D's own close; day D+k's own open and close are both strictly after it. Full sample
2020-2025, standard dev 2020-2022/validation 2023-2025 split. All five hold-days pre-registered
and reported with equal seriousness (no cherry-picking after seeing results), since the
existing descriptive table already flagged multiple days as plausible without naming a winner in
advance. Both the win-rate/probability metric and the mean-point-return metric are reported for
every cell, per the project's own standing probability-and-magnitude convention.

## 3. Result

| Hold-day | Block | n | Win rate | prob p | Mean (pt) | mean p |
|---|---|---|---|---|---|---|
| 1 | dev | 107 | 0.514 | 0.819 | +15.55 | 0.419 |
| 1 | validation | 107 | 0.645 | **0.0020** | +39.54 | **0.0400** |
| 1 | pooled | 214 | 0.579 | 0.0430 | +27.55 | 0.0500 |
| 2 | dev | 107 | 0.477 | 0.612 | +6.55 | 0.811 |
| 2 | validation | 107 | 0.579 | 0.089 | +2.55 | 0.933 |
| 3 | dev | 107 | 0.617 | **0.0120** | +33.45 | 0.052 |
| 3 | validation | 107 | 0.495 | 0.800 | −3.89 | 0.861 |
| 4 | dev | 107 | 0.636 | **0.0010** | +9.82 | 0.473 |
| 4 | validation | 106 | 0.557 | 0.343 | +39.91 | 0.075 |
| 5 | dev | 107 | 0.533 | 0.552 | −17.15 | 0.435 |
| 5 | validation | 106 | 0.509 | 1.000 | +5.79 | 0.787 |

Hold-days 2 and 5 are clean nulls on every metric. Hold-day 3 shows a real development-block
effect (win rate) that fully reverses in validation (mean turns negative). Hold-day 4 shows a
probability/magnitude divergence in BOTH blocks with no metric clearing both blocks
simultaneously. **Hold-day 1 hits the dev-insignificant/validation-significant same-sign
asymmetry Part I §10 flags as suspicious** on both metrics — escalated immediately to a
year-by-year replication check before drawing any conclusion.

**Year-by-year, hold-day 1** (deliberate replication exception):

| Year | n | Win rate | prob p | Mean (pt) | mean p |
|---|---|---|---|---|---|
| 2020 | 33 | 0.606 | 0.329 (ns) | +71.52 | **0.0120 (SIG)** |
| 2021 | 35 | 0.629 | **0.0110 (SIG)** | +31.11 | 0.148 (ns) |
| 2022 | 39 | 0.333 | **0.0290 (SIG, wrong sign)** | −45.76 | 0.219 (ns) |
| 2023 | 36 | 0.639 | 0.184 (ns) | +64.49 | 0.054 (ns, near-miss) |
| 2024 | 36 | 0.639 | 0.052 (ns, near-miss) | +13.12 | 0.451 (ns) |
| 2025 | 35 | 0.657 | **0.0020 (SIG)** | +41.04 | 0.272 (ns) |

**2022 is a genuine dissenting year, not merely a weak one**: its own win-rate is
*significantly below 0.5* (33.3%, p=0.029) — real sign instability inside the development block
itself, concealed by that block's own pooled-and-therefore-diluted "not significant" reading
(p=0.819). Within the validation block, the pooled win-rate significance (p=0.002) traces
substantially to 2025 alone (2023 not significant, 2024 a near-miss) — and on the mean-return
metric, **no individual validation year clears significance at all** (closest, 2023, p=0.054),
meaning the pooled validation mean-return "significance" (p=0.040) is itself an artifact of
combining three individually-non-significant same-signed years.

## 4. Classification

**NULL, across every hold-day tested.** Hold-day 1's own pooled validation numbers look
superficially encouraging but do not survive year-by-year scrutiny on either count that matters:
a genuine, statistically significant sign-reversal year (2022) sits inside the development block,
and the validation block's own pooled significance is not independently confirmed by more than
one individual year on either metric. Per this project's own standing discipline (a pooled result
concealing per-year sign instability or single-year concentration is classified NULL, not
MARGINAL — matching the established v22.365 precedent for an equivalent shape), this candidate
does not clear the bar. Hold-days 2, 3, 4, and 5 are decisive or fading nulls with no comparable
near-miss to investigate further.

## 5. Interpretation

A third, genuinely independent, well-motivated attempt to translate H_S into an
intraday-compatible form — distinct in construction from both KK/LL (same-day-as-breakdown) and
the day-5 overlay (an exit refinement on an intact multi-day hold) — also fails, once properly
scrutinized, to produce a standalone RTH-only session with a robust reversal edge. This
reinforces rather than merely repeats the already-settled finding
(`MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md`): H_S's own mechanism appears to
genuinely require the accumulated multi-session window to express itself, and does not
decompose into any single tradable RTH day, whichever day of the 5-day hold is isolated. This is
a disclosed, honest negative result — H_S remains, and is expected to remain, a multi-session
(overnight- and weekend-exposed) strategy; the project's own §26 treats a well-documented "no" as
real research value, not a failure to find one.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Stage 2
execution-layer research on an already-live strategy, not a new hypothesis test.
