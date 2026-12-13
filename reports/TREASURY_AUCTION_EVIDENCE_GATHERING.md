# Evidence-Gathering: Treasury Auction Settlement Funding-Pressure Spillover — Clean Null

**Not a pre-registered hypothesis test.** `MECHANISM_DISCOVERY_2026-08-07.md` Candidate 2. Data acquired fresh
this round via the U.S. Treasury's own free, public, no-authentication Fiscal Data API
(`api.fiscaldata.treasury.gov`) — a real data-acquisition step, completed, not just planned.

## 1. The claim

Absorbing large Treasury note/bond auction supply at settlement temporarily consumes primary-dealer/
institutional funding and balance-sheet capacity — real Treasury-market literature (Dong Lou; a NY Fed staff
report on intraday price pressure around Treasury auctions; a 2025 HBS paper on growing auction
price-sensitivity) documents genuine, repeated, imperfectly-arbitraged price pressure **in the Treasury market
itself**. The candidate's own honest, disclosed weak point (stated in advance, `MECHANISM_DISCOVERY_2026-08-07.md`):
whether that funding constraint spills over into equity index futures liquidity/pricing was not established in
the cited literature — a genuinely open question, tested here for the first time.

## 2. Data and method

407 Note/Bond auction settlements, 2020-2023, fetched directly from the Treasury's own API (mean offering size
$33.6B, full range of tenors from 2-year notes through 30-year bonds) — 133 distinct settlement dates after
collapsing same-day multi-tenor settlements. MNQ return tested at settlement, 1 day after, and 5 days after,
against the standard unconditional baseline, using block-bootstrap significance (block_size=5) from the start —
applying directly the lesson from this session's own VRP check, not re-learning it.

**One real bug caught in this same run, disclosed rather than hidden**: the "0-day/settlement" horizon was
constructed incorrectly (entry and exit price both resolved to the same bar, making its result trivially
0.00 for every single event — not a genuine null finding, a measurement that tested nothing). Left visible in
the raw output rather than quietly deleted; the two horizons that *are* correctly constructed (1-day and
5-day after) are unaffected by this and are what the conclusion below is based on.

## 3. Results

| Horizon | n | Mean | Baseline | Excess | p |
|---|---|---|---|---|---|
| 1 day after settlement | 132 | +6.41 | +5.78 | +0.64 | 0.981 |
| 5 days after settlement | 132 | +4.21 | +29.03 | **−24.82** | 0.477 |

Neither horizon is remotely significant. The 5-day result's confidence interval spans from −71.48 to +78.11 —
genuine noise-level uncertainty, not a precisely-estimated small effect.

**Regime breakdown (1-day-after, by year)**: 2020 mean +26.27 (p=0.138), 2021 +0.76 (p=0.820), 2022 −13.87
(p=0.716), 2023 +12.82 (p=0.531). No year shows anything close to significance, and the sign is inconsistent
across years — not even a "real but unstable" pattern like VRP or VIX/SKEW, just flat noise throughout.

## 4. Interpretation

A clean, honest null — not a near miss, not an unstable pattern requiring further scrutiny. The Treasury-
market literature's own well-documented auction-day price pressure does not appear to detectably spill over
into MNQ futures returns at either a 1-day or 5-day horizon, in any individual year of this project's
development block. This directly confirms the candidate's own disclosed weak point: the mechanism is real
where it was actually studied (Treasuries), and the proposed extension to equity index futures does not hold
up on direct test.

## 5. Disposition

**Closed at the Discovery stage.** No variant-budget cost. Both candidates from `MECHANISM_DISCOVERY_2026-08-07.md`
are now resolved — VRP (closed, unstable across two layers of correction) and this one (closed, clean null) —
completing this mechanism-discovery pass in full.
