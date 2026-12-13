# Phase 5 — Hypothesis XXXXX Pre-Registration: Consecutive Same-Direction-Day Streak Length Predicts Reversal

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 2 (validation) is run (RESEARCH_RULES.md 0.7/0.20).

## 1. Mechanism and novelty check (RESEARCH_RULES.md 0.6, 0.22)

**Claim**: after a **sustained (3 or more consecutive) same-direction trading day streak**, MNQ's own next
day's move — measured in the streak's own direction — is more likely to be negative (a reversal) than after a
short (1–2 day) streak. This conditions on **streak length**, not merely yesterday's own single-day sign.

**Mechanism (0.6)**: a directional move sustained for several consecutive days progressively depletes the pool
of fresh, uncommitted participants willing to extend it further — each additional same-direction day adds a
cohort of increasingly late, increasingly momentum-chasing capital, while the pool of still-uncommitted
counter-trend capital available to reverse the move, once it finally does, grows correspondingly larger.
**Named loser**: a trend-following participant entering on the Nth consecutive day of an already-extended run,
extrapolating persistence from a streak statistically closer to its own exhaustion point than a fresh
first-day move.

**Novelty check, full log searched** (`reports/variant_budget_log.jsonl`, 156 prior entries) — **genuinely
distinct**:
- The raw AR(1) daily-return autocorrelation (checked as a due-diligence baseline during H_WWWWW's own
  pre-registration, r=−0.0645, p=0.0387, itself weak) uses only yesterday's own **single-day** sign. This
  conditions on **how many consecutive days** have already closed the same direction — a genuinely richer
  variable an exhaustion mechanism specifically implies, never itself tested in this project.
- **H_Y** (weekly return short-term reversal, falsified, p=0.79) tests **week-over-week** aggregate returns —
  an entirely different resolution and construction from a day-level consecutive-streak count.
- **H_VVV** (1-minute consecutive-bar momentum, decisively reversed, p=0.018) operates at **1-minute intraday**
  resolution with a fixed 3-bar window inside a single session — not a variable-length, cross-day daily
  streak.
- **H_WWWWW** (prior-day close vs. own RTH VWAP, NOT SUPPORTED, reversed sign on validation) uses a
  volume-weighted **within-day** measure, not a **multi-day streak count** at all.

**No hypothesis in this project's history conditions on the length of a multi-day consecutive same-direction
streak.** This is a genuinely new mechanism.

## 2. Discovery-phase due diligence, applying the lesson learned from H_WWWWW's own year-breakdown (RESEARCH_RULES.md 0.7)

Discovery-phase evidence gathering (`scripts/streak_length_reversal_evidence_gathering.py`) found: the
**unconditioned, continuous** correlation between streak length and reversal magnitude is weak (r=−0.0265,
p=0.395) — the effect, if real, is not a smooth linear relationship across every streak length. Splitting into
**short (length 1–2) vs. long (length ≥3) streaks** — a single, a priori-defensible threshold matching the
mechanism's own "sustained" framing, not searched over multiple candidate cutoffs — shows a materially larger,
directionally-consistent effect specifically in the long-streak subset: short streaks mean aligned-move
−6.02pt (not significant, p=0.28); **long streaks mean aligned-move −19.69pt, a genuine near-miss (p=0.0661,
one-sample t-test)** — roughly 3× the magnitude of the short-streak subset, consistent with the mechanism's
own prediction that exhaustion strengthens with streak length rather than being uniformly present.

**Directly applying this session's own newly-learned lesson (H_WWWWW's dev-block signal turned out to be
almost entirely a 2020 artifact) before committing a trial**: a year-by-year breakdown of the long-streak
subset was run:

| Year | n | mean aligned_move | p |
|---|---|---|---|
| 2020 | 49 | −24.95pt | 0.226 |
| 2021 | 68 | **+6.81pt** | 0.580 |
| 2022 | 70 | −49.60pt | 0.091 |
| 2023 | 58 | −10.24pt | 0.558 |

**This is a materially different, more reassuring pattern than H_WWWWW's own year breakdown showed**: 3 of 4
years (2020, 2022, 2023) are correctly signed, with only 2021 wrong-signed; the single strongest year is
**2022**, not 2020 — direct evidence this is not simply a COVID-crash-whipsaw artifact the way H_WWWWW's own
signal was (which showed a clean, monotonic decay from an enormous 2020 effect down through zero and into a
reversal). **This does not make the effect strong — the pooled Gate 1 result below is itself only a near-miss,
disclosed honestly, not rounded up — but it is a meaningfully more distributed signal than the two prior
directional attempts this session, and specifically checked for the exact failure mode that closed both of
them, before spending a trial.**

## 3. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month RTH bars, dev block 2020-01-01 → 2023-12-31 (already
  examined during Discovery per RESEARCH_RULES.md 0.20's explicit allowance), validation block 2024-01-01 →
  2024-12-31 (genuinely blind, untouched until Gate 2 below).
- **Daily move**: `rth_move` = RTH close − RTH open per trading day.
- **Streak length**: for each day D, the number of consecutive trading days up to and including D−1 that all
  closed the same direction as D−1 itself (implementation:
  `scripts/streak_length_reversal_evidence_gathering.py`'s `build_streak_panel`, reused verbatim — RESEARCH_RULES.md
  0.11, no logic re-derived after seeing this script's own dev-block output).
- **Long-streak subset**: `prior_streak_len >= 3` — the single, a priori-chosen threshold from Discovery,
  frozen and applied identically to both blocks (no threshold-fitting on either block's own data).
- **Aligned move**: `aligned_move = prior_streak_sign × rth_move` — today's move measured in the prior
  streak's own direction (positive = continuation, negative = reversal).
- **Statistical test**: `engine.features.significance.block_bootstrap_mean` on the long-streak subset's own
  `aligned_move` series, `block_size=1` (each day is an independent, non-overlapping observation, matching the
  convention already established for H_NN's comparable daily-resolution reversal test), `n_bootstrap=5000`,
  `null_value=0.0`.

## 4. Decision rule (frozen)

- **Gate 1 (dev block, already examined during Discovery — RESEARCH_RULES.md 0.20's explicit allowance)**:
  `point_estimate < 0` **AND** `p_value < 0.05`. **Already known** (via the simpler one-sample t-test used
  during Discovery): a near-miss, p=0.0661 — **not yet confirmed to independently clear 0.05 under the
  project's own standard `block_bootstrap_mean` tool**, which will be computed fresh below and may differ
  slightly from the Discovery-phase t-test. **Per RESEARCH_RULES.md 0.7, this pre-registration proceeds on the
  strength of the disclosed pattern (a mechanism-consistent, magnitude-graded split, checked and found
  reasonably robust across years, unlike the two immediately preceding directional attempts this session) —
  not because the near-miss p-value alone would independently justify testing.**
- **Gate 2 (validation block, genuinely blind)**: identical construction (same `>=3` threshold, computed
  fresh on 2024's own streak sequence — no dev-block threshold to freeze here, since the threshold is a fixed
  integer cutoff, not a data-derived statistic) applied to the validation block. `point_estimate < 0` **AND**
  `p_value < 0.05`.
- **Overall SUPPORTED only if both Gate 1 and Gate 2 pass.**

## 5. Variant budget

This is a new Phase 5 trial, to be logged as `H_XXXXX_streak_length_reversal_mnq` once run. **MNQ variant
budget before this trial: 152 of 155 used, 3 remaining.**
