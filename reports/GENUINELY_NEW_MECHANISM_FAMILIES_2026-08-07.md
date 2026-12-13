# Genuinely New Mechanism Families — Exclusion-Checked Against the Full Prior Research History

**Owner directive**: treat all previously tested/considered mechanism families as exhausted unless there is
genuinely new external evidence; find only mechanism families not yet investigated; explain why each is
fundamentally different from every prior hypothesis (not a variant), why it could create a *persistent* MNQ
edge, what data it requires, and how it would be objectively tested.

## 0. What was checked before proposing anything

Before generating candidates, the full prior research history was re-checked by direct grep/read, not from
memory: all 19 closed Phase 5 hypotheses (A-Q, ML1, ML2, M), the five prior independent mechanism-discovery
passes (`MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V1/V2`, `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP`,
`MNQ_EXCHANGE_DOCS_AND_ACADEMIC_SOURCING_2026-08-06`, the two `MNQ_MECHANISM_DISCOVERY_DEEP_WEB_SWEEP` reports
— fifteen additional candidates checked and rejected in the latter two alone), the Johnson DMA book's own
rejected-candidates list, the video-transcript claims catalog, and this session's own five ICT-concept tests.

**Confirmed already excluded** (tested, falsified, or explicitly considered-and-rejected on stated grounds —
not re-proposed): passive/queue-position microstructure; undifferentiated shock reversal (G); RSI reversal
(O); VWAP-deviation reversion (L); opening-range breakout continuation (C); session-open reversal/Judas Swing;
FVG/Order Block/Liquidity Sweep/Market Structure Shift (all this session); COT contrarian retail flow; COT
leveraged-funds momentum; VIX-level regime; fundamental valuation/CAPE; pre-FOMC drift (F); pooled
FOMC+CPI+NFP drift (P); post-news overreaction; overnight-vs-intraday level comparison (Q); turn-of-month (H);
futures contract-roll/CTA rebalancing; Nasdaq-100 index reconstitution/quadruple witching; cross-instrument
same-session lead-lag (ES/NDX constituents); VPIN/flow toxicity; Fed reverse-repo (no falsifiable mechanism as
stated); market-maker inventory/dealer-gamma (data-blocked); 0DTE dealer-gamma (same data block); corporate
buyback blackouts (institutional research already found null); mega-cap earnings concentration (weak loser,
overlaps F's family); Nasdaq-100 duration/interest-rate sensitivity (correctly-priced risk factor, not a
mispricing — a genuinely new *rejection category*, not a data or power problem); all MBO-era H-series
(iceberg absorption, thin-book impact, cascade acceleration, net drain, queue promotion); ML1/ML2 regime
conditioning; day-of-week seasonality (repeatedly flagged, never independently mechanism-motivated enough to
test, high staleness prior if pursued).

This is an unusually thoroughly-picked-over search space. Three candidates below survive this check.

---

## Candidate 1 — QQQ ETF Primary-Market Flow (Creation/Redemption) as a Distinct Institutional-Demand Channel

**Why fundamentally different from every prior hypothesis**: every institutional-positioning candidate this
project has tested (COT contrarian flow, COT leveraged-funds momentum) uses **CFTC futures positioning data**
— a weekly snapshot of *derivatives* exposure. This candidate uses **ETF primary-market flow data** — the
daily change in QQQ shares outstanding, driven by Authorized Participants creating/redeeming shares to match
investor demand for the *cash* product. This is a structurally distinct channel: different participants
(ETF issuer/APs vs. futures market speculators), different data source (fund administrator disclosures vs.
CFTC), different frequency (daily vs. weekly), and a different economic act (primary-market share
creation/redemption vs. derivatives positioning). It is also not the video-transcript "QQQ options gamma
wall" claim (catalog entry 17, data-blocked on options open interest) — this uses *share count*, not options
data, and needs no options open interest at all.

**Why it could create a persistent edge**: real, peer-reviewed academic support exists — Xu, Yin & Zhao
(2018/2021) decompose ETF flow into a demand component and an arbitrage component and report a strategy
exploiting unexpected flow with 14.02% annualized performance, net of costs, over 2012-2016 (a different ETF
universe, but a directly analogous mechanism). **Named loser**: retail/momentum investors whose net buying
(via QQQ share purchases) shows up as ETF inflows *after* the move that prompted their buying has already
happened — flow is a lagging, sentiment-revealing signal, not a forecast; if a large net-inflow day is
followed by continued index strength only because the underlying names are already being bought by APs
executing the creation basket, that is a real, mechanical (not narrative) reason for short-horizon
continuation, distinct from the psychological "smart money footprint" stories already tested and rejected in
the ICT concepts this session.

**Data required**: daily QQQ shares-outstanding (or net creation/redemption units). Likely obtainable from
Invesco's own daily fund disclosures or ETF-flow trackers (ETF.com, ETFdb) — **not yet verified as freely
downloadable for the full 2020-2025 history**; this is a genuine, honestly-disclosed data-acquisition step
(same category as Hypothesis P's CPI/NFP date acquisition), not a known blocker. Per RESEARCH_RULES.md §0.18, if this
turns out to be paywalled or otherwise inaccessible, that will be reported explicitly rather than silently
abandoned.

**How it would be objectively tested**: compute daily QQQ net flow (Δshares outstanding × NAV, or ETF.com's
own reported net flow figure); test whether flow magnitude/direction predicts next-day and multi-day MNQ
returns, against the standard unconditional baseline and block-bootstrap significance, at the same 5/15/30/60m
and daily horizons used throughout this project. A stated materiality floor (2.0 points, this project's
standing convention) and the full anti-overfitting toolkit (purged CV if any parameter search is involved,
PSR before DSR) would apply exactly as they do to every other Phase 5 hypothesis.

---

## Candidate 2 — CBOE SKEW Index (Tail-Risk Hedging Demand) as a Conditioning Variable

**Why fundamentally different from every prior hypothesis**: this session's VIX-level regime check (falsified,
wrong sign) used the **overall level of implied volatility** — a measure of how much movement the options
market expects. SKEW measures something categorically different: **the relative price of far out-of-the-money
puts versus calls** — i.e., how much the options market is willing to pay specifically for crash/tail-risk
protection, independent of the general volatility level. Two days can have identical VIX levels but very
different SKEW readings (calm-but-nervous vs. calm-and-complacent), so this is not a re-parameterization of
the already-tested VIX candidate — it is a different informational channel (tail-hedging demand, not overall
expected-movement level) with its own dedicated academic literature.

**Why it could create a persistent edge**: peer-reviewed research (ScienceDirect: "Skew Index: Descriptive
analysis, predictive power, and short-term forecast"; "The SKEW index: Extracting what has been left") finds
negative-SKEW-derived measures have genuine, out-of-sample predictive power for market downturns. **Named
loser**: participants who do not update their own risk positioning in response to elevated, options-market-
revealed tail-hedging demand from better-informed institutional participants — a classic informed-vs-uninformed
asymmetry, distinct from every reversal/continuation mechanism already tested (which are about price-pattern
recognition, not options-market positioning).

**Data required**: daily CBOE SKEW index (ticker `^SKEW`). **Verified available via the exact same Yahoo
Finance chart-API pipeline already built and validated this session for VIX data**
(`scripts/build_vix_dataset.py`) — this is the lowest-risk data-acquisition step of the three candidates here,
since the technique is already proven to work.

**How it would be objectively tested**: causal trailing-percentile SKEW regime (same non-lookahead
construction already used for the VIX check), tested against forward MNQ returns at multiple horizons — but,
learning directly from this session's VIX-regime finding (an unstable, sign-flipping result across
regimes/horizons), this test would explicitly report regime-by-regime breakdowns *before* forming any
conclusion, and would honestly retire the candidate at the Discovery stage (as VIX was) rather than force a
pre-registration if the same instability appears.

---

## Candidate 3 — Conditional Overnight-Return → Intraday-Reversal (flagged for a dedicated §0.22 judgment)

**Presented separately and more cautiously than 1/2, because this is a genuine judgment call, not a clean
new candidate** — full transparency on why, since the owner explicitly asked to reject mere variants.

`MNQ_MECHANISM_DISCOVERY_DEEP_WEB_SWEEP_2026-08-06.md` §2 already identified this exact literature (Della
Corte & Kosowski, "Overnight-Intraday Reversal Everywhere"; NY Fed Staff Report 917, "The Overnight Drift";
Akbas et al.) and flagged it as "the closest miss" — explicitly *not* developed further in that pass, with a
note that it "deserves dedicated attention" for its own §0.22 reopening assessment. This is that assessment.

**Why it is not simply Hypothesis Q re-run**: Q tested an **unconditional level comparison** — is the mean
overnight return different from the mean intraday return (result: p=0.807, inconclusive). This candidate tests
a **conditional, predictive relationship** — does the *sign and magnitude* of a given night's overnight return
predict that specific day's *subsequent* intraday reversal. These are different statistical objects (a
two-sample mean comparison vs. a correlation/regression test) built on a different, more specific mechanism:
overnight moves happen in relatively thin, retail/noise-trader-dominated liquidity; the "tug of war" claim is
that daytime arbitrageurs, trading in the deeper regular-session liquidity, systematically correct a
meaningful fraction of that overnight move. Q's result (no difference in *average level*) does not bear on
this claim at all — a market could show no average level difference between sessions while still having a
strong session-to-session correlation structure.

**Why it could create a persistent edge**: this is the strongest academic grounding of any candidate proposed
in this document — cross-asset evidence with **reported Sharpe ratios in other futures markets**, from a peer
reviewed journal and a Federal Reserve Bank staff research report, not a practitioner blog. **Named loser**:
overnight noise/retail traders (documented in the cited literature as the dominant overnight participant base
in many markets) whose moves are not information-driven and get partially corrected once deeper, more
informed liquidity returns during the regular session.

**Data required**: none new — this uses only the already-owned, already-audited 1-minute OHLCV corpus.

**How it would be objectively tested**: for each trading day, correlate the overnight return (prior cash close
to today's cash open) against the subsequent intraday return (today's open to close), pre-registered exactly
like Hypothesis Q was, with the same regime-breakdown discipline (2020 vs. 2021-2023) and materiality floor.
If the owner or the framework's own discipline judges this a legitimate new hypothesis (not a reopening) —
the case above argues it is — it would be logged as a new Phase 5 hypothesis (not "Q reopened"), consistent
with §0.22's preference to register genuinely different specifications as new work rather than reopenings.

---

## Disposition

Three candidates, ranked by cleanliness of the "genuinely new" case: **SKEW (2)** and **QQQ flow (1)** are
unambiguous — different data source, different mechanism, never before considered in this project's history.
**Conditional overnight reversal (3)** is the best-evidenced of the three but requires the owner's explicit
agreement that it clears the new-hypothesis bar rather than being an Hypothesis-Q variant, since this
project's own prior work flagged it as needing exactly that judgment before proceeding.
