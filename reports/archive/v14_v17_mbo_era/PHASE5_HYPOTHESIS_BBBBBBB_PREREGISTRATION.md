# Phase 5 Pre-Registration — Hypothesis BBBBBBB: VXN Level Predicts the NEXT Day's CLOSING 30-Minute RANGE

**Pre-registered BEFORE the validation block (2024) is touched for THIS SPECIFIC construction.** Nothing in
Gate 3 may be adjusted after seeing this document once Gate 1/2 are frozen (RESEARCH_RULES.md 0.7/0.20).

## Novelty and disclosure (RESEARCH_RULES.md 0.22, 0.20)

Distinct from every prior VXN construction this session: the already-SUPPORTED Hypothesis AAAAAAA used the
identical predictor (VXN level) but targeted the **opening** 30-minute range (09:30–10:00 ET); the disclosed,
currently-unconfirmable full-RTH-range and SSSSS-joint-model findings (`VXN_FULLRANGE_DISCOVERY_
UNCONFIRMABLE_DISCLOSURE.md`, `VXN_SSSSS_JOINT_MODEL_DISCOVERY_UNCONFIRMABLE_DISCLOSURE.md`) used other
targets entirely. This hypothesis targets the **closing** 30-minute window (15:30–16:00 ET) instead — the
mirror-opposite end of the session, motivated directly by AAAAAAA's own success and the standing lesson
recorded this session (dev-only-first discipline): **this construction was checked ONLY on the development
block before this document was written; validation remains completely untouched.**

## Mechanism

The closing 30 minutes of an RTH session concentrate a large share of institutional rebalancing, index-fund
benchmark-tracking flow, and position-squaring activity (this project's own already-logged "market-on-close
order-imbalance" mechanism family from the Kathy Lien corpus, RESEARCH_RULES.md 0.24). If VXN's own priced-in
NDX-specific volatility expectation, known the prior evening, genuinely reflects the day's own overall expected
turbulence, it should predict the magnitude of this concentrated closing-window activity just as it predicts
the opening window's own magnitude (AAAAAAA) — a symmetric, mechanism-consistent extension to the other end of
the session.

## Construction (frozen)

- **Predictor**: VXN's own daily close on day t (raw level, identical convention to AAAAAAA).
- **Target**: MNQ's own closing 30-minute (15:30–16:00 ET) high-minus-low RANGE on day t+1 (the next available
  RTH trading day).
- **Test**: Pearson correlation, predicted sign **positive**.
- **Dev block**: 2020-2023 (n=997, already observed under RESEARCH_RULES.md 0.20's explicit allowance — this IS Gate
  1, not re-computed blind): r=+0.5719, p<0.000001. Year-by-year (disclosed for transparency): 2020 r=+0.6815,
  2021 r=+0.4586, 2022 r=+0.2679, 2023 r=+0.2896 — all four years independently significant (p=0.0000
  throughout), correctly signed, with the magnitude decay pattern stabilizing rather than continuing in the
  final two years (a healthier signature than several other candidates checked this session).
- **Gate 2 (materiality, computed fresh, not yet observed)**: top-tercile-VXN-level mean closing-window range
  must clear a 2.0-point materiality floor (this project's own standard MNQ floor) at p<0.05.
- **Gate 3 (validation, genuinely blind)**: 2024, identical construction.

## Decision rule (frozen, cannot be altered after this point)

**SUPPORTED** requires ALL THREE: Gate 1 (dev correlation, r>0, p<0.05 — already observed: PASS) AND Gate 2
(dev materiality, computed below) AND Gate 3 (validation correlation, r>0, p<0.05, genuinely blind, not yet
computed). Any two-of-three or weaker outcome is NOT SUPPORTED, reported plainly.

## Self-test requirement

A synthetic boundary-case test verifying (a) the closing-30-minute-window computation correctly isolates the
15:30-16:00 ET high/low from the rest of the day, and (b) the next-day pairing introduces no lookahead, must
pass before this script is trusted on real data.

## What does not change

Hypothesis AAAAAAA's own frozen SUPPORTED disposition is entirely unaffected — a different target, reused
data-agnostic infrastructure only. Spending this trial leaves only 2 of the 185-trial ceiling remaining —
deliberately chosen given the strength and consistency of the dev-block evidence (stronger even than
AAAAAAA's own already-strong figure), not a reflexive spend. This is trial 188, logged as
`BBBBBBB_vxn_closing_range_mnq`.

**MNQ variant budget before this trial: 182 of 185 used, 3 remaining.**
