# Phase 5 — Hypothesis BB: Mechanism Development + Pre-Registration
## Secular Growth in MNQ's Closing-Volatility Premium (0DTE Gamma-Hedging Flow)

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Seventh
new MNQ Phase 5 hypothesis under the v17.3-raised 55-trial budget. Genuinely MNQ-native, sourced from a fresh
WebSearch discovery pass on a distinct, well-documented, cited-academic-literature mechanism (zero-days-to-
expiration, "0DTE," index-options gamma hedging) — not ported from the XAU/USD track (gold options are not the
same product/liquidity structure, and this specific mechanism, tied to same-day-expiring equity-index options,
is structurally an equity-index-specific phenomenon).

## 0. Why this candidate, honestly, including an explicit limitation

A fresh discovery search on Nasdaq-100/equity-index-specific mechanisms surfaced real, cited academic research
(Brogaard, Han & Won 2024; Adams, Fontaine & Ornthanalai; a CBOE-published academic study, "0DTE Index Options
and Market Volatility: How Large is Their Impact?") establishing that zero-days-to-expiration index options
have grown from a negligible share to the majority of index-option volume over exactly this project's own
2020-2023 MNQ development-block window, and that options-market-maker gamma hedging on these contracts
measurably affects realized volatility, concentrated in the final part of the trading day as gamma accelerates
toward expiration.

**Explicit limitation, disclosed upfront rather than glossed over**: this project does not own actual 0DTE
options volume data for MNQ/NDX, so this hypothesis cannot test the mechanism directly (e.g., against a real
0DTE-volume series) — it can only test the literature's own stated **observable consequence**: a secular
increase, over 2020-2023, in the relative volatility of the final half-hour before the cash close, as 0DTE
gamma-hedging flow grew from negligible to dominant over this exact window. This is a **correlational, not
strictly causal** test — a genuine secular trend could in principle have other causes coincident with this
period (this is disclosed explicitly, not hidden), but the literature's own specific, dated growth trajectory
(0DTE volume share rising sharply within exactly 2020-2023) makes this a meaningfully more targeted test than a
generic "did volatility patterns change over time" fishing expedition.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Same-day-expiring index options have exploding gamma as expiration approaches within the trading day —
literature-cited as 2-5× a weekly contract's gamma rate of change, spiking to 10× or more near the close.
Market makers who are short this gamma must delta-hedge by trading the underlying (or a closely-linked
instrument like MNQ) in the same direction as the move, mechanically amplifying whatever price action is
already occurring in the final part of the session. As 0DTE volume grew from a small fraction to the majority
of Nasdaq-100-linked options volume over 2020-2023, this hedging flow's contribution to MNQ's own closing-
period volatility should have grown correspondingly.

**Named loser**: participants pricing MNQ's closing-period risk using an assumption anchored to the
instrument's own earlier-in-the-sample volatility profile, without accounting for a structural shift in how
much of that volatility is now driven by mechanical options-hedging flow rather than fundamental information
arrival.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

A structural, multi-year secular-trend mechanism — genuinely different in kind from every other hypothesis
this session (which tested discrete scheduled events or session windows), matching 0.16's own explicit
allowance for hypotheses whose natural timeframe is a longer-horizon structural shift, not a single-day event.
Data: already-owned MNQ 1-minute continuous front-month OHLCV, no new data required.

## 3. Signal definition — fixed before any result is computed

**Data**: `engine.corpus.load_continuous_front_month`, full 2020-01-01 to 2023-12-31 MNQ development block.
`America/New_York` timestamps.

`close_vol[day]` = std of 1-minute log returns within **15:30–16:00 ET** (the final half-hour before the cash
close — the literature's own cited window of maximal 0DTE gamma).
`midday_vol[day]` = std of 1-minute log returns within **12:00–13:00 ET** (a stable, liquid, non-event-adjacent
reference window, used to control for each day's own overall volatility level).
`closing_premium_ratio[day] = close_vol[day] / midday_vol[day]`.

**Year groups**: `year2020 = 2020 calendar-year observations`, `year2023 = 2023 calendar-year observations`
— the sample's two endpoints, where the literature's own documented 0DTE volume growth is starkest (negligible
in 2020, dominant by 2023).

## 4. Statistical test and decision rule

**Gate 1 (primary)**: `block_bootstrap_difference(closing_premium_ratio in 2023, closing_premium_ratio in
2020, block_size_a=5, block_size_b=5, n_bootstrap=2000, seed=0)`. The mechanism predicts the 2023 ratio is
**greater** than the 2020 ratio. Requires **both** p<0.05 **and** a positive difference (2023 − 2020 > 0).

**No Category B/C classification is possible** — a secular volatility-structure finding, even if confirmed, is
not a directional trading edge, and this project does not own MNQ options data to monetize it. If Gate 1
passes, disposition is **"supported, descriptive only, correlational"** (RESEARCH_RULES.md 0.17), with the
correlational limitation restated explicitly in the results report, not just here.

## 5. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial` as `H_BB_closing_vol_premium_0dte_growth`. Genuine count
52/55 once logged, 3 remaining.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different reference window, a different closing window, testing all four years as a continuous trend instead
of the two endpoints, or acquiring actual 0DTE volume data to test the mechanism directly (removing the
correlational limitation) would each be a new, separately-logged variant — not pursued here without a fresh,
independent justification, and given the very scarce remaining MNQ budget (3 trials after this one), weighed
carefully before being proposed.
