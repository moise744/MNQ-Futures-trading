# Mechanism Discovery Pass — 2026-08-07

**Owner directive**: discover genuinely new MNQ mechanisms, not variations of rejected ideas. Survey academic
finance, microstructure, behavioral finance, practitioner/institutional research, exchange documentation. Full
structured writeup per candidate (mechanism, persistence, who wins/loses, why MNQ specifically, data required,
how to operationalize) — no entry/exit rules yet, mechanism identification only.

## 0. Exclusion check (what this pass does NOT re-propose)

Beyond the full exclusion list already compiled in `GENUINELY_NEW_MECHANISM_FAMILIES_2026-08-07.md` (which
covers the 19 closed Phase 5 hypotheses and ~20 candidates from the earlier deep-web-sweeps), this session has
since closed: all five ICT/SMC concepts (FVG, Judas Swing, Order Block, Liquidity Sweep, Market Structure
Shift); a real trading educator's public approach (Schlossberg); VIX level and CBOE SKEW; all five angles in
the CFTC COT dataset (Leveraged Money, Retail, Asset Manager, Dealer, and the concentration/level distinction);
a 7-signal multivariate ML combination; a conditional overnight-to-intraday reversal claim; and three variants
of intracandle entry timing. None of the two candidates below overlap any of this — checked directly (grep for
"variance risk premium"/"VRP" and "Treasury auction" returned zero prior hits in this project).

---

## Candidate 1 — Variance Risk Premium (Implied minus Realized Volatility)

**Causal mechanism**: option sellers demand compensation for bearing the risk that realized volatility could
spike unpredictably (a genuine, undiversifiable tail risk, since large volatility moves cluster with market
crashes). This compensation is priced into options as implied volatility running systematically higher, on
average, than the volatility that actually ends up realized. The gap between the two — the Variance Risk
Premium (VRP = implied variance − realized variance) — is not noise; it is a real, priced risk premium with
its own documented time-variation, and that time-variation has established predictive content for subsequent
equity index returns (Bollerslev, Tauchen & Zhou 2009, a foundational, widely-cited result; a 2025 *Journal of
Futures Markets* paper further decomposes VRP into overnight and intraday components with different
predictive horizons — overnight VRP predicts better at longer horizons, intraday VRP at shorter ones).

**Why it should persist**: this is explicitly a *compensated* risk premium, not a mispricing — but unlike
duration risk (already rejected for MNQ on exactly this "correctly-priced, not mispriced" ground), the VRP
literature's own claim is that its *time-variation* (not its average level) has forecasting power, because the
premium widens and narrows with the market's own risk-aversion/uncertainty cycle in ways that don't fully,
instantly get arbitraged into the *current* index level — it shows up in *subsequent* realized returns instead.
This is a real distinction worth testing on its own terms rather than assumed to fail the way duration did.

**Who benefits, who loses**: option sellers (who systematically collect the premium) benefit on average;
option buyers pay for genuine tail-risk insurance and lose it on average, in exchange for protection they may
value regardless of expected value (a rational, insurance-like trade — not obviously an *exploitable* mistake
by the loser, which is an honest, disclosed weakness of this candidate's "named loser" story compared to, say,
Hypothesis O's momentum-chaser story).

**Why MNQ specifically**: MNQ tracks the Nasdaq-100, one of the most actively-optioned indices in the world
(via NDX and QQQ options) — if a VRP effect exists anywhere in equity index futures, it should be *at least*
as present here as in broader-market indices, and the Nasdaq-100's own higher realized-volatility character
(tech-heavy, higher beta) plausibly makes its variance premium dynamics more pronounced, not less.

**Data required**: NONE NEW. Implied variance is directly approximable from already-owned VIX data (VIX² is a
standard, well-established implied-variance proxy for the broad market; a more precise NDX-specific
implied-variance measure would require options data this project doesn't own, a disclosed approximation, not a
blocker). Realized variance is computable directly from the already-owned MNQ 1-minute OHLCV corpus.

**How to operationalize into a pre-registered hypothesis**: define VRP_t = VIX²_t (or a trailing-window
average) minus trailing realized variance of MNQ's own returns over a matched window; test whether VRP_t
(or its week-over-week change) predicts MNQ's forward return over multiple horizons (matching this project's
own established 5/20/60-day convention), with the overnight/intraday decomposition from the 2025 paper as a
stated, pre-registered robustness split rather than a post-hoc one. Materiality floor and significance testing
identical to every other Phase 5 hypothesis. Given this session's VIX/SKEW checks both showed instability
across regimes, a regime-breakdown disclosure should be built into the pre-registration itself, not added after
seeing results.

---

## Candidate 2 — Treasury Auction Settlement Funding-Pressure Spillover

**Causal mechanism**: large-scale U.S. Treasury auctions require primary dealers and major institutional
participants to absorb and temporarily warehouse significant new supply at settlement. Real, credible academic
literature (Dong Lou, "Anticipated and Repeated Shocks in Liquid Markets"; a NY Fed staff report,
"Intraday Price Pressure and Order Flow Around U.S. Treasury Auctions"; a 2025 Harvard Business School working
paper finding Treasury market price-sensitivity to auctions has grown roughly fivefold since 2010) documents
real, **repeated, even *anticipated*, price pressure around these events that the market still does not fully
arbitrage away** — a genuinely striking, well-evidenced market-frictions finding. The proposed channel into
equity index futures: absorbing large auction supply consumes balance-sheet/funding capacity at the same
dealers and large institutions who also provide liquidity and risk capital elsewhere, including equity index
futures — a temporary, mechanical funding-constraint spillover, not a valuation/discount-rate channel (the
already-rejected duration-sensitivity mechanism).

**Why it should persist**: funding/balance-sheet constraints are a structural, recurring feature of how
Treasury auctions are absorbed (the cited research explicitly finds the market does *not* fully price this out
even though auction dates are fully public and scheduled) — this is closer in character to Hypothesis H's
turn-of-month mechanism (forced, scheduled, imperfectly-arbitraged institutional flow) than to a pure
information/valuation story.

**Who benefits, who loses**: participants who don't need to compete for balance-sheet/funding capacity around
auction settlement (smaller, unlevered participants, potentially including a small futures account) are not
structurally disadvantaged the way large, funding-constrained institutions are during these windows — a
plausible, if not airtight, structural asymmetry.

**Why MNQ specifically, stated honestly**: this is the candidate's weakest link, disclosed rather than glossed
over — the cited research documents effects **in the Treasury market itself**; direct, quantified spillover
into equity index futures specifically is not established in what this search found. This makes the candidate
a genuinely open empirical question, not a borrowed, pre-validated result the way Candidate 1's VRP-predicts-
equity-returns literature is.

**Data required**: U.S. Treasury auction calendar and results (auction dates, sizes, bid-to-cover ratios) —
publicly available, freely, directly from TreasuryDirect.gov / the U.S. Treasury's own fiscal data API; a
real, disclosed data-acquisition step (not yet attempted), but auction calendars are simple, structured,
long-published public records — a materially easier acquisition than the CPI/NFP precise-timestamp problem
this project already solved once this cycle.

**How to operationalize into a pre-registered hypothesis**: identify large Treasury note/bond auction
settlement dates (a specific, stated size/tenor threshold, fixed before looking at results); test MNQ's return
and realized volatility in a fixed pre-registered window around settlement against the standard unconditional
baseline, with the same event-count/power disclosure this project already applies to every calendar-based
candidate (Hypotheses F, H, P all disclosed small-sample power limitations explicitly) — auction frequency is
likely to produce a similarly modest annual event count, a limitation to state in advance, not discover after.

---

## Disposition

Two candidates survive this pass with genuinely new, real academic grounding and a clear data/operationalization
path — Candidate 1 (VRP) is the stronger of the two (established predictive literature, zero new data cost,
directly buildable today); Candidate 2 (Treasury auction spillover) has the more novel, structurally-motivated
mechanism but a real, disclosed gap between "well-documented in Treasuries" and "established in equities,"
plus a genuine data-acquisition step still to complete. A behavioral-finance-specific search (limited
attention/institutional-attention literature) was also conducted and did not surface a candidate with an
equally clean, already-satisfiable data path — not forced into this list to fill the category. No entry/exit
rules proposed, per the owner's explicit instruction — this is mechanism identification only.
