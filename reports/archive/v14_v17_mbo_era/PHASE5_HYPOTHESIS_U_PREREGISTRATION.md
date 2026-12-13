# Phase 5 — Hypothesis U: Mechanism Development + Pre-Registration
## Asian-Session-to-London/NY-Session Liquidity-Vacuum Reversion on MNQ

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** This
is the **last trial in the declared 45-trial MNQ variant budget** (44/45 genuine trials used as of Hypothesis
T) — chosen deliberately, not as a default, after Stage 2 execution-structure work on H_S (delayed-confirmation
entry, early VAL-recovery exit — both diagnostic, not budget-consuming) and a survey of the existing 55/56
closed candidates found no readily-testable, sufficiently-independent mechanism remaining among them.

## 0. Why this candidate, honestly

A genuinely new mechanism family for the MNQ track: **session-liquidity-vacuum reversion**, timezone-based, not
timeframe-based — distinct in kind from every closed MNQ candidate. The closest prior MNQ test, Hypothesis Q
(overnight-vs-intraday return decomposition, falsified), used a coarse two-way split (cash session vs.
everything else) testing a *risk-compensation-for-holding-overnight* mechanism. This candidate is different in
construction and in mechanism type: a three-way session split (Asian / London / New York, standard FX/futures
trading-session convention) testing whether the **thinnest-liquidity window's own return partially reverts**
once deeper-liquidity trading resumes — the same *liquidity-vacuum* mechanism already found genuinely real
(though not cost-net tradable) on a structurally different instrument this project studies, XAU/USD Hypothesis
H2 (`reports/XAUUSD_PHASE5_HYPOTHESIS_H2_...md`, r=−0.075, p=0.005). **RESEARCH_RULES.md 0.12 is explicit that a
finding on one instrument is never assumed to transfer to another** — this is treated purely as motivation for
why the mechanism is worth testing fresh on MNQ, not as evidence it will replicate; MNQ's futures/CME
market structure and XAU/USD's OTC spot structure are genuinely different, and this test stands entirely on
its own MNQ evidence.

**Data check performed before committing to this design, not assumed**: verified MNQ's own 1-minute continuous
front-month series has near-continuous coverage across all 24 hours (a small daily CME maintenance-break gap
around 17:00 ET, expected and immaterial) and a real, substantial liquidity gradient — mean 1-minute volume
during Asian hours (~19:00–03:00 ET) runs 100–400 contracts/minute vs. 2,000–3,300 during the NY 9:00–11:00 ET
peak, a genuine ~10–20× difference (checked directly on January 2023 data before writing this pre-registration).
This confirms the mechanism's own precondition — a real liquidity gradient exists for MNQ across session
boundaries — rather than assuming it by analogy to gold's OTC market alone.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

MNQ trades nearly continuously via CME Globex, but liquidity is heavily concentrated in the NY session
(overlapping US cash-equity hours) — the Asian session specifically is thin (§0 above). A price move that
occurs during this thin window may reflect a small number of participants moving price with limited two-sided
liquidity to absorb or contest it, rather than a genuine, broadly-agreed repricing. Once deeper-liquidity
London and NY trading resumes, that imbalance is more likely to be partially corrected than extended.

**Named loser**: participants who react to or extrapolate from a thin-Asian-session move without accounting
for how little genuine two-sided liquidity was behind it — the counterparty to whoever fades that move once
broader participation returns.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

A session-structure/liquidity mechanism, naturally operating at the session-segment level (minutes to hours per
RESEARCH_RULES.md 0.16's "session dynamics" and "liquidity provision/consumption" rows). Already-owned 1-minute
continuous front-month OHLCV, no new data required.

## 3. Signal definition — fixed before any result is computed

**Data**: `engine.corpus.load_continuous_front_month`, 1-minute front-month continuous, roll-adjusted,
2020-01-01 to 2023-12-31 (the standard MNQ development block). Session boundaries, `America/New_York`
(DST-aware `tz_convert`, no hard-coded fixed offset):

- **Asian session**: 19:00 ET (day *t−1*) → 03:00 ET (day *t*).
- **London session**: 03:00 ET → 08:00 ET (day *t*).

`asian_ret[t] = close(last bar ≤ 03:00 ET, day t) − close(first bar ≥ 19:00 ET, day t−1)`
`london_ret[t] = close(last bar ≤ 08:00 ET, day t) − close(first bar ≥ 03:00 ET, day t)`

Days missing either segment (data gaps, holidays) are dropped, not imputed.

## 4. Statistical test and decision rule — sign-gated

**Gate 1 (primary)**: `block_bootstrap_correlation(asian_ret, london_ret, block_size=5, n_bootstrap=5000,
seed=0)`. The mechanism predicts **reversion**: a **negative** correlation between the Asian-session move and
the following London-session move. Decision requires **both** p<0.05 **and** a negative correlation — a
significant positive correlation is FALSIFIED (wrong-signed), not supported.

**No materiality floor or Gate 2 cost check is specified for the primary correlation test itself** (matching
XAU/USD H2's own precedent — a correlation is a statistical-existence question; if Gate 1 passes, an actual
trading-rule P&L check, analogous to H2's own cost-net evaluation, is a natural immediate follow-up reported in
the same results document, not a separate trial).

## 5. What would NOT count as a fair test

- Adjusting the session-boundary times after seeing results.
- Testing additional session pairs (e.g. London→NY) as part of this same trial — a separate, distinct
  candidate correlation, not tested here (would be a new variant per 0.19).
- Using 2024 or 2025 data — 2020-2023 development block only.
- Reporting only a favorable sub-period if the pooled result is null.

## 6. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial` as `H_U_asian_london_session_reversion`. **This is the
last trial in the declared 45-trial MNQ budget** — raw log will reach approximately 48 (47 + 1), genuine count
45/45 once logged. No further new MNQ Phase 5 hypotheses should be proposed after this one without the owner's
own explicit decision to raise the declared budget, per RESEARCH_RULES.md 0.5/0.19's variant-budget discipline.
