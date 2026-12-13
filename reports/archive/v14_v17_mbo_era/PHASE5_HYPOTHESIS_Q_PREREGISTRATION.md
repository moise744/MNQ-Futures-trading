# Phase 5 — Hypothesis Q: Mechanism Development + Pre-Registration
## Overnight-vs-Intraday Return Decomposition on MNQ (Cash-Session Holding Premium)

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.**
Elevates `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md` §4.1 — explicitly named "highest priority by a clear
margin" in that document, "testable immediately with owned data, no new market or dataset required" — from
an informal descriptive check (§4.1a of that document, "not a formal pre-registered trial," p=0.807 on the
difference test) to a genuine, fully-rigorous Phase 5 hypothesis with a fixed decision rule, materiality
floor, and regime breakdown. This is the first time this specific candidate receives this project's actual
evidentiary treatment rather than a rough directional glance.

## 0. Why this candidate, honestly, including its own prior informal result

§4.1a's own informal check (paired cumulative-return comparison, 2020–2023, 1,233–1,234 sessions) found
overnight contributed more of MNQ's cumulative return than the cash session (33.5% vs 21.3%), directionally
consistent with the general equities "overnight effect" literature, but the difference was **not**
statistically significant at this sample size (p=0.807) using a simple, non-block-aware test. This is
disclosed here, before any new number is computed, so the reader can judge this pre-registration's own result
against a known, honestly-reported prior check — not presented as if no one had looked at this before.
**This is not treated as discouraging enough to skip formal testing**: p=0.807 on an informal, non-rigorous
check is not the same evidentiary weight as a properly block-bootstrapped, materiality-gated, regime-audited
formal trial, and the mechanism (§1) is different in *kind* from every other MNQ hypothesis this project has
tested — worth the one remaining trial this represents, per the research-map's own explicit recommendation.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

**Overnight risk-premium / inventory-compensation mechanism**, distinct in *type* from every closed MNQ
hypothesis to date (all of which were information/speed/adverse-selection stories): holding a position
through the extended window between the cash equity market's close and its next open exposes the holder to
unpriced, unhedgeable gap risk — news, macro developments, and order-flow imbalance that accumulate without
continuous two-sided liquidity to absorb them smoothly. Liquidity providers and dealers who must warehouse
inventory risk overnight require compensation for bearing it; benchmark-tracking and passive flow
concentrated at or near the cash close creates a specific, recurring source of closing-period order flow
whose overnight risk consequences someone must be compensated to hold.

**Named loser**: participants structurally required to transact at or near the cash close without being
compensated for the overnight risk this creates for whoever takes the other side — closing-period
benchmark-tracking flow (index funds, closing-auction-linked execution) is the concrete, named source; the
compensated counterparty is whoever is willing to hold the resulting position through the overnight window.

**Why this differs from every closed adverse-selection mechanism (staleness gate, §0.7)**: this is a
risk-bearing compensation story, not an information or timing edge — the same evidentiary category as the
commodity-hedging-pressure and carry-trade mechanisms in `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md` §4.3/§4.4,
which this project's own research explicitly flagged as "plausibly the most durable mechanism type" because
it does not require anyone to be beaten, only compensated. **This is a genuinely well-known, published
academic finding** (the general "overnight effect" is documented across US equities and equity index
futures) — the staleness bar applies with full force, exactly as it did for Hypothesis F (FOMC drift) and
Hypothesis P (pooled announcement drift), both of which tested other published, non-obscure findings and
were both falsified. This candidate should be held to the same skeptical prior, not a more lenient one merely
because its mechanism type is more durable in principle.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

A risk-compensation-for-holding-through-a-window mechanism naturally operates at the session level (one
observation per cash-market day) — matching the "session dynamics" row of RESEARCH_RULES.md 0.16's illustrative
table (minutes to hours), extended here to the specific overnight/intraday session split. Data: already-owned
1-minute continuous front-month OHLCV, resampled to the cash-session (09:30–16:00 America/New_York) and
non-cash-session boundary — no new data required.

## 3. Signal definition — fixed before any result is computed

**Data**: `engine.corpus.load_continuous_front_month`, 1-minute front-month continuous, roll-adjusted,
2020–2023 development block only. Session boundary: 09:30 and 16:00 America/New_York (DST-aware,
`tz_convert`), the same convention already used and verified for Hypothesis C and the informal §4.1a check —
reused, not reinvented (RESEARCH_RULES.md §0.11).

**Two arms, one paired sample of trading days**:
- **Overnight arm**: for each trading day *t* with a following trading day *t+1*, LONG from the last bar at
  or before 16:00 ET on day *t* to the first bar at or after 09:30 ET on day *t+1*. Return = close(entry
  bar) subtracted from close(exit bar), in points.
- **Intraday arm**: for the same day *t*, LONG from the first bar at or after 09:30 ET to the last bar at or
  before 16:00 ET, same day. Return in points, same convention.

Both arms are computed over the **identical set of trading days** (paired by construction), matching the
informal §4.1a check's own design, for direct comparability and to control for common day-level factors
(e.g., a single unusually volatile day contributes to both arms' variance identically, not asymmetrically).

**Side**: long-only in both arms — the mechanism predicts overnight-specific compensation, not a
directional claim about the intraday arm's own sign.

## 4. Baseline and significance testing

**Primary comparison is arm-vs-arm** (overnight vs. intraday), not vs. an unconditional daily-bar baseline —
the mechanism's own claim is specifically about which *segment* of the day earns disproportionate
compensation, making the paired intraday arm the natural, mechanism-motivated control, exactly as the
informal §4.1a check already used. `block_bootstrap_mean` per arm (block size = 10 trading days, the
established convention for this project's daily-frequency hypotheses, e.g. A/B/D/E/H/I/J/K — reused, not a
fresh choice); `block_bootstrap_difference` for the arm-vs-arm comparison. 5,000 bootstrap resamples, seed=0,
two-sided, α=0.05.

## 5. Decision rule, fixed in advance

**Two conditions, both required jointly** — mirroring Hypothesis M's own "materiality AND relatively larger
than control" structure, the established template for this project's arm-vs-control hypotheses:

**H_Q (overnight holding premium) is supported if:**
1. The overnight arm's mean return is statistically significant (α=0.05, positive direction) **and** exceeds
   the **2.0 MNQ point materiality floor** — the same floor used throughout every Phase 5 hypothesis.
2. The overnight arm's mean return is significantly **greater** than the intraday arm's mean return
   (`block_bootstrap_difference`, p<0.05) — the decisive check that any effect is specifically an
   overnight-vs-intraday asymmetry, not generic positive drift present in both arms equally (which the
   informal check's own descriptive numbers already hint at: both arms were directionally positive).

**Not supported** if condition 1 fails, **or** condition 1 holds but condition 2 does not (both arms earn
comparable returns — real drift, but not the specific overnight-compensation asymmetry this mechanism claims).

## 6. Regime reporting, fixed in advance (RESEARCH_RULES.md §0.8, and directly responsive to §4.1a's own flagged caveat)

Report both arms and the decision-rule comparison **separately for 2020 (the COVID-crash year, whose own
extreme overnight gap moves could dominate the full-sample estimate) and 2021–2023** — §4.1a explicitly
flagged this as a needed robustness check before treating any result as more than a plausible pattern; this
pre-registration commits to actually running it, not just noting it as a limitation after the fact. Full-
sample (2020–2023) remains the primary decision-rule evaluation; the regime breakdown is reported alongside
it descriptively, per this project's standing multi-regime disclosure requirement, not as an alternative
decision path or a chance to select a favorable sub-period.

## 7. What would NOT count as a fair test

- Adjusting the session-boundary times, the block size, or the materiality floor after seeing results.
- Treating condition 1 alone (without condition 2) as confirmation — an already-flagged risk given both arms
  showed positive point estimates in the informal check.
- Discarding the 2020 sub-period after seeing an unfavorable regime breakdown.
- Using 2024 or 2025 data — 2020–2023 development block only.

## 8. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 39/45 once run.
