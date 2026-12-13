# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis Q Pre-Registration: Monday Day-of-Week Effect

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 17 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a third, genuinely distinct calendar construction

This track has now tested calendar-*month-identity* seasonality (Hypothesis E, April, NOT SUPPORTED) and
calendar-*day-of-month-position* seasonality (Hypothesis M, turn-of-month, NOT SUPPORTED). **This hypothesis
tests a third, structurally distinct calendar construction: day-of-week seasonality**, specifically the classic
"Monday effect" / "weekend effect" documented in the broader academic financial-markets literature (French
1980 and a substantial subsequent literature; average Monday returns are historically found to differ,
typically negatively, from the average of other weekdays across many markets and eras) — directly motivated by
this project's own Kathy Lien source corpus, which twice independently observes a "markets sell off on Monday,
rally on Tuesday" pattern (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`, seed #85 "Turnaround Tuesday" and
a separate, independent panic-episode reinforcement of the identical Monday-weakness/Tuesday-rebound
observation, §2ba/§1887).

**Disclosed honestly, matching this track's own established standard for weaker-certainty calendar claims
(Hypotheses E and M's own §2 disclosures)**: the source material's own specific observations were made in an
equity-index context (NASDAQ/S&P), not FX — per RESEARCH_RULES.md 0.12's non-transfer principle, this is tested fresh
on USD/JPY, not assumed to carry over. The classic academic weekend-effect literature itself, however, spans
multiple asset classes including FX, giving this candidate a broader evidentiary basis than a single-source
observation alone.

**Mechanism**: negative information (news, economic developments) plausibly accumulates disproportionately over
the weekend, when markets are closed or thin, and is priced in disproportionately at or shortly after Monday's
open; additionally, thin weekend/early-Monday liquidity itself can amplify whatever directional pressure exists
at the reopen. **Disclosed honestly**: this is one of several competing explanations in the academic literature
for the historically observed effect, none conclusively established — the claim tested here is the observed
*pattern* (Monday returns differ from other weekdays), not any specific proposed cause.

**Named participant**: not a specific counterparty — a diffuse, weekend-information-accumulation/thin-liquidity
mechanism, an explicit, disclosed departure from this track's usual "name the loser" standard, consistent with
how Hypotheses E and M's own calendar tests were already handled.

**Sign, stated in advance**: **negative** — mean Monday daily return is lower than the mean daily return of
Tuesday through Friday.

## 2. Construction — frozen

For every trading day `t`, `daily_ret[t] = ln(close[t]) − ln(close[t-1])` (identical construction already used
for Hypotheses E and M). **Group A = Monday returns** (day-of-week == Monday). **Group B = Tuesday-Friday
returns** (all other weekdays; weekend days do not appear as separate trading-day rows in the daily-resampled
corpus).

**Statistical tool**: `block_bootstrap_difference` (mean Monday − mean Tue-Fri), `block_size=5` (consistent
with this track's own established default for daily-return group-difference tests).

## 3. Sample period and split — identical to prior USD/JPY calendar hypotheses (0.19 consistency)

Dev 2008-01-01 to 2021-12-31, validation 2022-01-01 to 2024-12-31, holdout 2025-present reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed negative (Monday mean < Tue-Fri mean).
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy; and, given the weaker a priori
  mechanism certainty disclosed in §1, would warrant the same explicit "statistically real but less
  mechanism-grounded" framing this track already applies to comparable calendar findings).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_Q_monday_day_of_week"`, phase 5, trial 17 of the declared 40. Logged via
`engine/fxgold_usdjpy_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No single
specific named participant is asserted with certainty (§1, an explicit, disclosed departure from this track's
usual "name the loser" standard). No claim that the source corpus's own equity-specific Monday/Tuesday
observation transfers directly to USD/JPY (RESEARCH_RULES.md 0.12) — tested fresh, on its own merits, informed but not
assumed by that observation.
