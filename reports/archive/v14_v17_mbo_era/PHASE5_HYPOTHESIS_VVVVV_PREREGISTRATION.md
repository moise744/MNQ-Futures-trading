# Phase 5 — Hypothesis VVVVV Pre-Registration: Overnight Compression Conditions Whether the Opening-Window Move Predicts Rest-of-Day Direction

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 2 (validation) is run (RESEARCH_RULES.md 0.7/0.20).

## 1. Mechanism and novelty check (RESEARCH_RULES.md 0.6, 0.22)

**Claim**: MNQ's own opening 30-minute RTH window (09:30–10:00 ET) net move is a more reliable predictor of the
remainder of that day's own net move (10:00–16:00 ET) specifically when that opening move follows a
**compressed (quiet, low-range) overnight session** than when it follows an overnight session that was already
volatile. The overnight session is defined as MNQ's own price action (not an external instrument) from the
**prior trading day's own RTH close (16:00 ET) through today's own RTH open (09:30 ET)**.

**Mechanism (0.6)**: a decisive directional move that follows a genuinely quiet overnight tape is a plausible,
information-driven breakout — the market had nothing meaningful to do overnight, then something happened at or
near the US session, more likely to reflect real, persistent order flow. The identical-looking opening move
following an *already* volatile overnight session is more likely to be continued noise from a market that was
already agitated, with no fresh reason to expect that specific opening move to persist. **Named loser**: a
participant who treats every opening move identically regardless of whether the overnight tape was quiet or
already choppy, extrapolating a move that is, in the volatile-overnight case, more likely already exhausted or
directionless chop rather than a fresh signal.

**Novelty check, full log searched** (`reports/variant_budget_log.jsonl`, 154 prior entries) — **genuinely
distinct from every prior construction**:
- `opening_direction_evidence_gathering.py` (Discovery-phase only, never pre-registered) and **H_UUUUU**
  (low-relative-VOLUME conditioning on the opening window itself) both condition on something happening
  *during* the opening window. This conditions on the **overnight regime that preceded it** — a different clock
  window (16:00 ET prior day → 09:30 ET today) and a structurally different kind of predictor (a realized
  volatility/compression regime classifier, not a volume or price-position measure).
- **H_GGGGG** (VIX-conditioned opening-range breakout) used an *external*, options-implied volatility gauge as
  the regime filter and tested a breakout/hold trading construction (NOT SUPPORTED, essentially exact zero,
  p=0.93). This uses MNQ's **own realized overnight range** — an intrinsic, directly-comparable-but-distinct
  signal — and tests a raw directional correlation, not an executed breakout trade.
- **H_RRRR/H_SSSS** (60-minute-lagged SMA-slope trend context, REVERSION) test a much finer, rolling
  *intraday* trend measure over a materially shorter lookback, predicting reversion, not an overnight-session
  compression regime predicting continuation reliability.
- **H_HHHHH** (gold's own overnight/same-session lead-lag) uses gold's own price as the predictor; this uses
  MNQ's own overnight range exclusively — no cross-asset data.
- **H_CCCCC/H_DDDDD/H_XXXX/H_AAAAA/H_BBBBB/H_FFFFF** (the whole VIX/opening-range/gold-range volatility family)
  all predict forward **magnitude** (range), never direction, and never condition an existing directional
  predictor's own reliability on a regime.
- The already-closed Discovery-phase CLV check (`opening_clv_direction_evidence_gathering.py`, this same
  session) and the gold-overnight-leadlag check (`gold_overnight_leadlag_mnq_evidence_gathering.py`, this same
  session) both found clean nulls and are unrelated constructions (a range-position measure and a cross-asset
  overnight predictor respectively, neither a volatility-regime conditioning variable).

**No hypothesis in this project's history has tested an overnight-realized-range regime filter as a
conditioning variable on the opening-window direction → rest-of-day direction relationship.** This is a
genuinely new mechanism, not a re-parameterization or a same-round sign-flip of any closed result.

## 2. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31 (already examined during
  Discovery per RESEARCH_RULES.md 0.20's explicit allowance), validation block 2024-01-01 → 2024-12-31 (genuinely
  blind, untouched until Gate 2 below).
- **Overnight range**: for each MNQ trading day D (excluding the very first trading day in each block, which
  has no prior-day lookup), `overnight_range = max(high) − min(low)` over all 1-minute bars with NY timestamp
  in `[prior_trading_day(D)'s 16:00 ET, D's own 09:30 ET)` — a strictly causal, timestamp-bound window computed
  directly from MNQ's own full continuous series (not the RTH-filtered corpus), so it is fully knowable before
  D's own RTH open. Implementation: `scripts/overnight_compression_opening_direction_evidence_gathering.py`'s
  `build_overnight_ranges`, reused verbatim (RESEARCH_RULES.md 0.11 — no logic re-derived after seeing this script's
  own dev-block output).
- **Overnight regime**: `overnight_range_ratio = overnight_range / causal_rolling_ratio-style 20-trading-day
  causal rolling mean of overnight_range` — reusing `causal_rolling_ratio` and `ROLLING_WINDOW=20` from
  `scripts/phase5_hypothesis_ttttt_rolling_baseline_joint_model.py` **exactly as already established and
  validated** (not a newly-chosen parameter for this hypothesis). "Compressed" = `overnight_range_ratio` below
  the **dev-block-derived median**, a single numeric threshold **frozen from dev-block data only** and applied
  **unchanged** to the validation block (matching the exact convention already used in H_UUUUU) — never
  re-derived from validation's own distribution.
- **Predictor**: `opening_move` = the 09:30–10:00 ET window's own net move (close of window − open of window).
- **Target**: `rest_move` = the 10:00–16:00 ET window's own net move (close of RTH − open of the 10:00 bar),
  reusing the exact `OPENING_END = time(10, 0)` convention already established in SSSSS/TTTTT/UUUUU.
- **Statistical test**: Pearson correlation (`scipy.stats.pearsonr`) between `opening_move` and `rest_move`,
  restricted to the "compressed" subset only, per block.

## 3. Decision rule (frozen)

- **Gate 1 (dev block, already examined during Discovery — RESEARCH_RULES.md 0.20's explicit allowance)**: within the
  dev-block compressed-overnight subset, `r > 0` (correctly signed, continuation) **AND** `p < 0.05`.
  **Already known**: r=+0.0859, p=0.0540 at n=504 — this is a genuine **near-miss**, not yet a clean pass,
  disclosed honestly here rather than rounded up. **Per RESEARCH_RULES.md 0.7, this pre-registration proceeds anyway**
  because the *pattern itself* (compressed subset >>> active subset, a clean, coherent conditional structure,
  not merely one flattering cut among several tried) is the basis for testing — not because Gate 1's own
  p-value alone would independently justify continuing. **Gate 1's own decision rule as stated (p<0.05) is
  applied literally below, not loosened for this disclosed near-miss.**
- **Gate 2 (validation block, genuinely blind)**: apply the *exact frozen dev-derived* `overnight_range_ratio`
  median threshold (computed once, from dev data only, before this document is finalized) to classify each
  2024 trading day as compressed/active. Within the validation-block compressed subset: `r > 0` **AND**
  `p < 0.05`.
- **Overall SUPPORTED only if both Gate 1 and Gate 2 pass.** Given Gate 1 is already a near-miss rather than a
  clean pass, the honest expectation is this will likely land as NOT SUPPORTED even if Gate 2 itself looks
  encouraging — reported exactly as it comes out either way, per RESEARCH_RULES.md 0.7's discipline against loosening
  a frozen rule after the fact.

## 4. Disclosed, NOT pursued in this pre-registration (RESEARCH_RULES.md 0.7/0.19)

The Discovery-phase run also found a stronger, more specific subset — "compressed overnight AND a top-tercile
(by absolute value) opening move" (n=169, r=+0.1495, p=0.0523) — a further, *compound* conditioning (two
thresholds stacked, not one) that showed a larger point estimate but, on a materially smaller sample, an
equally marginal p-value. **This is explicitly disclosed and explicitly NOT adopted as the primary/frozen
specification** — using the most-tuned-looking cut among several examined during Discovery, rather than the
single least-selected one (the plain median split), would be exactly the kind of after-the-fact cherry-picking
RESEARCH_RULES.md 0.7 exists to prevent. If Gate 1/Gate 2 above land as NOT SUPPORTED, a properly-motivated, freshly
and independently pre-registered "compressed + large opening move" hypothesis would be a legitimate, distinct
future candidate (RESEARCH_RULES.md 0.19) — not tested in this same document.

## 5. Variant budget

This is a new Phase 5 trial, to be logged as `H_VVVVV_overnight_compression_opening_direction_mnq` once run.
**MNQ variant budget before this trial: 150 of 155 used, 5 remaining.**
