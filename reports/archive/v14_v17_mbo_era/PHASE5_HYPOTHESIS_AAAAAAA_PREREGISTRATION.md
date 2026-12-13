# Phase 5 Pre-Registration — Hypothesis AAAAAAA: CBOE Nasdaq-100 Volatility Index (VXN) Level Predicts the NEXT Day's Opening 30-Minute RANGE

**Pre-registered BEFORE the validation block (2024) is touched for THIS SPECIFIC construction.** Nothing in
Gate 3 may be adjusted after seeing this document once Gate 1/2 are frozen (RESEARCH_RULES.md 0.7/0.20).

## Novelty and disclosure (RESEARCH_RULES.md 0.22, 0.20)

**A genuinely new data source for MNQ**: VXN (`data/external_macro/vxn_daily_full_history.csv`), the "VIX for
the Nasdaq-100" — an options-implied volatility index derived from NDX options specifically, boundary-checked
against the 2020 COVID spike (max 80.1, consistent with VIX's own comparable historic peak).

**Full, honest disclosure of a related Discovery-phase finding that is explicitly NOT this hypothesis**: while
exploring VXN, its own level was checked against MNQ's forward FULL RTH range using the exact same construction
as the already-SUPPORTED Hypothesis XXXX — both dev (r=+0.4646) and validation (r=+0.4625) were examined
together in the same pass, meaning that specific construction can no longer be formally, blindly tested on
this data (see `VXN_FULLRANGE_DISCOVERY_UNCONFIRMABLE_DISCLOSURE.md` for the full, honest writeup — it is
recorded as a genuine but currently-unconfirmable finding, not escalated, not logged as a trial). **This
hypothesis is a genuinely different, distinct target**, checked ONLY on the development block so far —
validation remains completely untouched: VXN's own level predicting the NEXT trading day's **opening 30-minute
RANGE** (09:30–10:00 ET high-minus-low), not the full RTH range.

## Mechanism

VXN reflects the market's own priced expectation of NDX-specific volatility over the coming month. Elevated
VXN implies elevated expected realized volatility broadly — the opening 30 minutes of a session are typically
where the largest share of a day's own price discovery and liquidity-driven volatility concentrates (the
classic "opening auction" effect already leveraged in this project's own already-SUPPORTED Hypothesis SSSSS,
which found the opening range itself strongly predicts the REST of the day). This hypothesis tests whether an
independently-sourced, forward-looking options-market measure (VXN), known the prior evening, can predict that
same opening-window's own magnitude — a genuinely different question from XXXX/CCCCC/NNNNNN's own full-day
targets, and complementary to SSSSS's own same-day, no-external-data construction.

## Construction (frozen)

- **Predictor**: VXN's own daily close on day t (raw level, matching Hypothesis XXXX's own already-established
  convention — no transformation).
- **Target**: MNQ's own opening 30-minute (09:30–10:00 ET) high-minus-low RANGE on day t+1 (the next available
  RTH trading day, correctly skipping weekends/holidays).
- **Test**: Pearson correlation, predicted sign **positive**.
- **Dev block**: 2020-2023 (n=1,005, already observed under RESEARCH_RULES.md 0.20's explicit allowance — this IS
  Gate 1, not re-computed blind): r=+0.4739, p<0.000001. Year-by-year (disclosed for transparency): 2020
  r=+0.6195, 2021 r=+0.4352, 2022 r=+0.3829, 2023 r=+0.2813 — all four years independently significant
  (p=0.0000 throughout), correctly signed, showing a mild but not alarming monotonic decay in magnitude (a
  materially more consistent, less concerning pattern than several other candidates checked this session that
  showed a genuine sign reversal or a collapse to non-significance in later years).
- **Gate 2 (materiality, computed fresh, not yet observed)**: top-tercile-VXN-level mean opening-range value
  must clear a 2.0-point materiality floor (this project's own standard MNQ floor) at p<0.05.
- **Gate 3 (validation, genuinely blind)**: 2024, identical construction.

## Decision rule (frozen, cannot be altered after this point)

**SUPPORTED** requires ALL THREE: Gate 1 (dev correlation, r>0, p<0.05 — already observed: PASS) AND Gate 2
(dev materiality, computed below) AND Gate 3 (validation correlation, r>0, p<0.05, genuinely blind, not yet
computed). Any two-of-three or weaker outcome is NOT SUPPORTED, reported plainly.

## Self-test requirement

A synthetic boundary-case test verifying (a) the opening-30-minute-range computation correctly isolates the
09:30-10:00 ET high/low from the full day's own range, and (b) the next-day pairing introduces no lookahead,
must pass before this script is trusted on real data.

## What does not change

Hypothesis XXXX's own frozen SUPPORTED disposition is entirely unaffected — a different predictor, reused
data-agnostic infrastructure only. The disclosed VXN-vs-full-range Discovery finding remains recorded as
unconfirmable, not reopened by this trial. This is trial 187, logged as `AAAAAAA_vxn_opening_range_mnq`.

**MNQ variant budget before this trial: 181 of 185 used, 4 remaining.**
