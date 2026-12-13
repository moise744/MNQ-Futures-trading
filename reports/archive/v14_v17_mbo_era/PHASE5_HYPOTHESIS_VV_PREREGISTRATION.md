# Phase 5 — Hypothesis VV Pre-Registration: Quarter-End Window-Dressing Effect

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_vv_quarter_end_window_dressing.py` is run.

## 1. Novelty check

Full-text `Grep` across `reports/` for "window dressing", "quarter-end", "quarter end" returns hits only in
XAU/USD-track and video-transcript-notes files — no prior MNQ Phase 5 hypothesis has tested this. Genuinely
distinct from the already-tested (and falsified) turn-of-month candidate (Hypothesis OO): that tested a
symmetric 4-day window spanning month boundaries, motivated by contribution-flow timing; this tests specifically
the **last 3 trading days of each calendar quarter**, motivated by a different, well-documented institutional
mechanism (Lakonishok, Shleifer, Thaler & Vishny 1991; Musto 1997) — fund managers adjusting reported holdings
before quarterly disclosure deadlines, concentrated at quarter-end specifically (not every month-end).

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6)

Institutional fund managers facing quarterly disclosure deadlines have a documented incentive to adjust
positioning in the final days of each quarter — reducing exposure to recent losers and/or adjusting overall risk
ahead of reporting. For a broad equity index future like MNQ, the net effect of many funds engaging in
correlated end-of-quarter risk adjustment is a candidate source of anomalous price pressure distinct from
ordinary month-end flows. Named loser: counterparties transacting against non-price-motivated, deadline-driven
institutional flow concentrated in this specific 3-day window.

**Explicit, honest disclosure of a real power constraint before the test runs**: quarters occur only 4 times per
year — roughly 16 events in the 2020–2023 development block. This is comparable to, or thinner than, Hypothesis
OO's own turn-of-month sample (n=47), which was itself underpowered relative to a decisive test. This caveat is
stated up front, not discovered after a null result.

## 3. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 to 2023-12-31 (development block), corrected
  trading-day sequence (`build_fully_corrected_profile`, reused directly).
- **Quarter-end window**: the last 3 trading days of each calendar quarter (Mar/Jun/Sep/Dec).
- **`event_return`** = cumulative return from the close immediately before the 3-day window through the close
  of the window's final day (one bet per quarter, matching OO's own per-event convention).
- **No a priori direction presupposed** — unlike OO (which had a specific, literature-sourced predicted positive
  direction from contribution flows), window-dressing literature does not give this project a single confident
  directional prediction for an index future (individual-stock winner-buying/loser-selling nets out ambiguously
  at the index level) — so this follows H21-style (XAU/USD)/undirected correlation-free simple two-sided testing:
  report the sign and magnitude honestly, gate on significance only, not a presupposed sign.

## 4. Statistical test

- `block_bootstrap_mean` on `event_return`, block_size=1, n_bootstrap=5000, seed=0, two-sided (no sign gate).
- **Materiality floor**: 6.0 MNQ points (3 × the session's 2.0pt single-day standard, matching OO's own
  per-day-scaled floor convention).
- **Decision rule, fixed**: SUPPORTED iff `p < 0.05` (two-sided) AND `|mean| > 6.0`. Otherwise NOT SUPPORTED.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Institutional-execution/calendar-cadence mechanism, natural timeframe of days (0.16's "institutional execution"
row). No new data source needed.

## 6. Variant budget

MNQ trial 73 of the 75-trial budget (3 remaining before this trial; 2 after). This is deliberately treated as
likely the **last** new-mechanism MNQ trial this session, given the budget is nearly exhausted — logged via
`log_trial()` regardless of outcome.
