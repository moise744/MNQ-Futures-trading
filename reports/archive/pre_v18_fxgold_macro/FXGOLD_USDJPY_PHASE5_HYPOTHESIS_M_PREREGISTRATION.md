# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis M Pre-Registration: Turn-of-Month Effect

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 13 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely distinct calendar construction from Hypothesis E

Hypothesis E tested calendar-*month-identity* seasonality (is April specifically different from other months,
NOT SUPPORTED). **This hypothesis tests a structurally different calendar construction: turn-of-month**, a
day-of-month-*position* effect (does the handful of trading days spanning a month boundary behave differently
from ordinary mid-month days, independent of which specific calendar month it is) — a well-documented, classic
financial-markets seasonality pattern in the broader academic and practitioner literature (portfolio
rebalancing, pension-fund and index-fund flows, and corporate month-end funding/repatriation activity
concentrating around month boundaries), distinct from any single Kathy Lien seed but consistent with the
corpus's own general emphasis on calendar-anchored flow patterns (the already-logged monthly-disclosure and
scheduled-release timing candidates, seeds #70/#80). Per RESEARCH_RULES.md 0.15, technical/calendar-pattern claims are
neither auto-accepted nor auto-rejected — tested here on its own merits, not because of any specific named
source's own authority.

## 2. Mechanism, named participant, and sign — an honestly disclosed weaker mechanism-certainty case

**Mechanism**: month-end and month-start trading days see disproportionate cross-border capital flow activity
— pension funds and index funds rebalancing to target allocations, US-based multinational corporations
repatriating foreign earnings and managing USD funding needs around month-end reporting cycles, and
custodial/settlement flows concentrating around this window. **Disclosed honestly, per this track's own
existing standard (matching Hypothesis E's own §2 disclosure)**: there is no single crisp, universally-agreed
directional theory for which way this pushes USD/JPY specifically — the academic turn-of-month literature is
strongest and most consistent for equity-index returns, not FX. The specific directional prediction here rests
on a plausible but unproven mechanism: US corporate month-end USD funding/repatriation demand modestly
increasing dollar demand around this window.

**Named participant**: a diffuse, macro-level flow rather than a single identifiable counterparty — the same
kind of disclosed limitation already present in this track's own calendar-seasonality hypothesis (E).

**Sign, stated in advance**: **positive** — turn-of-month days show higher mean USD/JPY returns (dollar
strength) than mid-month days.

## 3. Construction — frozen

For every trading day `t` in the development block, compute `daily_ret[t] = ln(close[t]) − ln(close[t-1])`.
**Turn-of-month definition** (a standard convention from the academic turn-of-month literature, not tuned to
this data): the **last trading day of the calendar month** plus the **first three trading days of the
following calendar month** — a 4-day window. **Group A = turn-of-month days**, **Group B = all other
("mid-month") days**.

**Statistical tool**: `block_bootstrap_difference` (mean turn-of-month return − mean mid-month return), the
same tool already used for Hypothesis E's own calendar test, `block_size=5` for both groups (consistent with
Hypothesis E's own already-used, disclosed judgment-call block size for daily-return series).

## 4. Sample period and split — identical to prior USD/JPY hypotheses, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed positive (turn-of-month mean >
mid-month mean). Gate 2 (validation block): same construction, run and reported regardless of Gate 1's
outcome for transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; and, given the weaker a priori mechanism
  certainty disclosed in §2, would warrant the same explicit "statistically real but less mechanism-grounded"
  framing this track already applies to comparable calendar findings).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_M_turn_of_month"`, phase 5, trial 13 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No single
specific named participant is asserted with certainty (§2, an explicit, disclosed departure from this track's
usual "name the loser" standard, consistent with how Hypothesis E's own calendar test was already handled).
