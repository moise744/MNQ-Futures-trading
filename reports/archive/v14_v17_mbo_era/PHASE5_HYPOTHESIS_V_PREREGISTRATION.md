# Phase 5 — Hypothesis V: Mechanism Development + Pre-Registration
## Pre/Post-FOMC Volatility Regime on MNQ

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** First
new MNQ Phase 5 hypothesis under the raised 55-trial budget (v17.3, owner-explicitly-authorized). Reuses
XAU/USD Hypothesis H12's own construction (pre/post-FOMC realized-volatility compression-then-expansion,
difference-in-differences vs. non-FOMC weekdays) — H12 was this project's single strongest statistical result
across either track (p=0.0000, and it later generalized cleanly to a second scheduled-event type, NFP, as
XAU/USD H30). Applied here to MNQ for the first time — a mechanism arguably even more directly suited to a US
equity-index derivative than to gold.

## 0. Why this candidate, honestly

MNQ's own closed Hypothesis F ("Pre-FOMC Announcement Drift," `reports/PHASE5_HYPOTHESIS_F_RESULTS.md`) tested
a **directional drift** claim around FOMC (falsified, p=0.121 at the 1-day horizon) — a genuinely different
statistical claim from the **volatility-regime** question tested here. No MNQ hypothesis has tested whether
realized volatility itself compresses ahead of, and expands after, a scheduled FOMC statement — the exact
mechanism XAU/USD's H12 found decisively real (p=0.0000) and which generalized cleanly to a structurally
different scheduled-event type (NFP, XAU/USD H30, also p=0.0000). This is not assumed to transfer from either
XAU/USD result (RESEARCH_RULES.md 0.12's non-transfer principle applies fresh, per track) — it is tested here on MNQ's
own data from first principles, using an already-proven construction rather than an unproven one, per RESEARCH_RULES.md
0.11's "reuse validated methodology" discipline.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Market participants withdraw from active price discovery ahead of a known, scheduled information event (the
FOMC statement, released at a fixed 14:00 ET time on a scheduled date) — reducing realized volatility as
liquidity and directional conviction thin out in anticipation. Once the statement resolves the uncertainty,
information is rapidly incorporated, expanding realized volatility. For MNQ specifically, this mechanism has
an unusually direct, well-understood transmission channel: Fed policy decisions move risk-free discount rates
and growth expectations that mechanically re-price a growth/duration-heavy index (Nasdaq-100) more than most.

**Named loser**: participants who maintain active positions through the scheduled information-arrival window
at ordinary size, rather than those who reduce exposure beforehand and re-enter once the initial repricing has
occurred.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Scheduled-event information-arrival mechanism, hour-scale by construction (matching the "macroeconomic forces"
row of 0.16's table, and the specific hour-scale precedent already established by XAU/USD H12/H30). Data:
already-owned MNQ 1-minute continuous front-month OHLCV, no new data required. FOMC dates: the same
already-verified 31-date list used by Hypothesis F (`scripts/phase5_hypothesis_f_test.py`, independently
confirmed against the Federal Reserve's own published calendars — reused, not re-verified from scratch,
per RESEARCH_RULES.md 0.11).

## 3. Signal definition — fixed before any result is computed, reusing XAU/USD H12's exact construction

**Data**: `engine.corpus.load_continuous_front_month`, 1-minute front-month continuous, roll-adjusted,
2020-01-01 to 2023-12-31 (the standard MNQ development block). `America/New_York` timestamps (DST-aware).

`pre_vol[day]` = std of 1-minute log returns within **13:00–14:00 ET** (the hour immediately before the FOMC
statement).
`post_vol[day]` = std of 1-minute log returns within **14:00–15:00 ET** (the hour immediately after).
`diff[day] = post_vol[day] - pre_vol[day]`, computed for every weekday in the sample.
`is_fomc[day]` = whether `day` is one of the 31 verified FOMC dates.

## 4. Statistical test and decision rule — identical to XAU/USD H12

**Gate 1**: difference-in-differences — `block_bootstrap_difference(diff on FOMC days, diff on non-FOMC
weekdays, block_size_a=3, block_size_b=5, n_bootstrap=2000, seed=0)`. Requires **both** p<0.05 **and** a
positive point estimate (compression-then-expansion confirmed).

**No Category B/C classification is possible for this hypothesis, stated upfront exactly as XAU/USD H12's own
pre-registration did**: a volatility-regime fact, even if confirmed, is not itself a directional trading edge
— MNQ options exist and are liquid, but this project does not currently own options data to model or monetize
a volatility-only view. If Gate 1 passes, the disposition is **"supported, descriptive only"** (RESEARCH_RULES.md 0.17
— not classified A/B/C).

**DSR check mandatory**, against the MNQ track's own separate trial population (never pooled with XAU/USD's,
per RESEARCH_RULES.md 0.19) — though, as with XAU/USD H12/H30, a volatility-regime finding's DSR must be interpreted
with the same explicit caveat those two results required: the logged series is a volatility-difference
statistic, not a return series, so its Sharpe is not comparable to other MNQ trials' Sharpes and any resulting
DSR figure is reported for completeness, not as evidence the finding is a tradeable, multiple-testing-corrected
edge.

## 5. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial` as `H_V_fomc_vol_regime`. First trial under the raised
55-trial ceiling (v17.3) — genuine count 46/55 once logged, 9 remaining.
