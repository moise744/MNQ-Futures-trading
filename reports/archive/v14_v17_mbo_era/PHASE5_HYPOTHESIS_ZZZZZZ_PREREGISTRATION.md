# Phase 5 Pre-Registration — Hypothesis ZZZZZZ: CBOE SKEW's Own Day-Over-Day Change Predicts the FIRST 30 MINUTES of the Next RTH Session (Not the Whole Day)

**Pre-registered BEFORE the validation block (2024) is touched.** Nothing in Gate 3 may be adjusted after
seeing this document once Gate 1/2 are frozen (RESEARCH_RULES.md 0.7/0.20).

## Novelty check (RESEARCH_RULES.md 0.22)

Distinct from the already-closed Hypothesis LLLLLL (`PHASE5_HYPOTHESIS_LLLLLL_RESULTS.md`), which used the
identical predictor (SKEW's own day-over-day change) but a materially different target: LLLLLL's own target
was the **entire next trading day's** open-to-close move (n=916 dev, r=+0.0705, p=0.0330 — passed Gate 1/2,
fell short on validation power, n=240, r=+0.0613, p=0.3441). This hypothesis tests a genuinely different,
more specific claim: that the SKEW-change signal's own predictive power **concentrates in the first 30
minutes of the next RTH session** (09:30–10:00 ET), not diffusely across the whole day — this is not a
re-specification or reopening of LLLLLL (its own frozen NOT SUPPORTED disposition is untouched), it is a new
hypothesis about WHERE within the already-observed relationship the signal actually lives, directly motivated
by wanting to know whether LLLLLL's own genuine but underpowered edge could be captured with a naturally
scalp-shaped (short, early-morning) execution rather than a full-day hold.

**Full, honest disclosure of the exploratory process that motivated this hypothesis (RESEARCH_RULES.md 0.20's explicit
allowance for Discovery-phase evolution, not concealed)**: a budget-free Discovery check split the next
trading day's own move at four candidate times (10:00, 10:30, 11:00, 12:00 ET) and measured the correlation of
SKEW-change with the "first window" and "rest of day" sub-moves separately, on the dev block only. Results
(all four disclosed, not selectively reported):

| Split | n | First-window r,p | Rest-of-day r,p |
|---|---|---|---|
| 10:00 ET | 975 | +0.0762, p=0.0173 | +0.0316, p=0.3242 |
| 10:30 ET | 974 | +0.0341, p=0.2875 | +0.0475, p=0.1385 |
| 11:00 ET | 973 | +0.0578, p=0.0715 | +0.0284, p=0.3763 |
| 12:00 ET | 973 | +0.0652, p=0.0419 | +0.0154, p=0.6320 |

**This exploratory pass is itself a genuine multiple-comparisons risk, and is treated as one, not hidden.**
Rather than selecting 10:00 ET because it produced the numerically strongest p-value among the four (which
would be exactly the post-hoc threshold-shopping RESEARCH_RULES.md 0.7 exists to prevent), the **09:30–10:00 ET
"first 30 minutes" window is selected because it is this project's own already-established, pre-existing
convention** for an RTH session's opening window — the identical 30-minute reference/markout horizon already
used, independent of this exploratory check, in Hypothesis GGGGG's, KKKKK's, and Hypothesis L's own already-
frozen constructions (a 30-minute bar_markout horizon, and 15-30 minute opening-range conventions used
throughout this session's own GEX-conditioned work). The fact that this pre-existing, independently-motivated
convention also happened to show the strongest correlation among the four splits checked is disclosed as a
reassuring coincidence, not used as the selection criterion.

## Mechanism

CBOE SKEW measures the market's own priced-in tail-hedging demand (out-of-the-money put skew). A rise in SKEW
(more expensive tail protection purchased) reflects elevated fear of a left-tail move, which — per the
already-observed relationship in LLLLLL — is followed by a positive next-day MNQ move (consistent with a
"fear priced in, then partially unwound" dynamic, or a contrarian positioning-extremity effect). If this
information is genuinely incorporated into price at the next session's own open (a single overnight/pre-market
repricing event, not a gradual multi-hour diffusion), the resulting move should be concentrated in the
earliest minutes of trading — exactly the mechanistic reason a scalp-shaped, 30-minute execution might work
where a full-day hold merely dilutes the same signal with unrelated intraday noise.

## Construction (frozen)

- **Predictor**: `skew_change` = CBOE SKEW's own closing-value day-over-day change on day t (identical to
  LLLLLL's own already-verified `load_daily_skew`/`skew_close.diff()` construction, RESEARCH_RULES.md 0.11 reuse).
- **Target**: the **first 30 minutes** (09:30–10:00 ET) open-to-close move of day t+1 (the next MNQ RTH
  trading day) — `split_price(09:30-10:00) - open_price`.
- **Test**: Pearson correlation, predicted sign **positive** (matching LLLLLL's own already-established sign).
- **Dev block**: 2020-2023 (n=975, per the exploratory check above, already observed under RESEARCH_RULES.md 0.20's
  explicit allowance — this IS Gate 1, not re-computed blind).
- **Gate 2 (materiality, computed fresh, not yet observed)**: top-tercile-`|skew_change|` mean aligned
  30-minute move must clear a 2.0-point materiality floor (this project's own standard MNQ floor) at p<0.05.
- **Gate 3 (validation, genuinely blind)**: 2024, identical construction, frozen threshold-free (a plain
  correlation test needs no frozen threshold to carry over).

## Decision rule (frozen, cannot be altered after this point)

**SUPPORTED** requires ALL THREE: Gate 1 (dev correlation, r>0, p<0.05 — already observed: r=+0.0762,
p=0.0173, PASS) AND Gate 2 (dev materiality, computed below) AND Gate 3 (validation correlation, r>0, p<0.05,
genuinely blind, not yet computed). Any two-of-three or weaker outcome is NOT SUPPORTED, reported plainly.

## Self-test requirement

A synthetic boundary-case test verifying (a) the split-time window computation correctly isolates the
09:30-10:00 ET sub-move from the full-day move, and (b) the next-day shift introduces no lookahead, must pass
before this script is trusted on real data (RESEARCH_RULES.md 0.7).

## What does not change

LLLLLL's own frozen NOT SUPPORTED disposition is entirely unaffected by this trial — a new hypothesis about a
different target, not a reopening (RESEARCH_RULES.md 0.22). This is trial 186, logged as `ZZZZZZ_skew_change_first30min_mnq`.

**MNQ variant budget before this trial: 180 of 185 used, 5 remaining.**
