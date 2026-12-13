# Evaluation: What (If Anything) Is the Highest-EV Next Edge-Discovery Research Question?

**Requested by the owner**: given everything closed (12 OHLCV hypotheses, ML1/ML2, the full MBO program),
identify genuinely different, mechanism-first research directions for a new discovery cycle — not reopening
prior work, not adding complexity, prioritizing mechanism over indicators. Judge candidates on: who is forced
to act, why the behavior repeats, what inefficiency may exist, and why prior research hasn't already answered
the question. **Analysis only. No implementation, no infrastructure, no mechanism-free ideas.**

## 1. What "prediction alone did not solve the trading problem" actually means, read from this project's own record

Every hypothesis tested so far — A–L, ML1, ML2, and all sixteen MBO mechanisms — shares one structural trait:
each asks *"does some observable condition (a technical pattern, a calendar date, a joint feature state, an
order-book event) statistically predict subsequent direction or reversion, historically?"* This is
**correlational prediction**, and this project has now tested it exhaustively across two datasets, two
modeling paradigms (rule-based and ML), and dozens of specific conditions — with a uniform result: either no
detectable signal, or a signal too small/fragile to survive realistic costs. The lesson is not "try another
indicator" — it is that **statistical correlation, discovered by scanning historical price/feature
relationships, is not where this project's remaining research value lives.** Every genuinely justified
candidate below is instead evaluated on a different, stricter question: **is someone *structurally compelled*
to transact, for reasons unrelated to their view of value, at a knowable time or condition** — because a
forced, price-insensitive transaction is a mechanism that does not depend on a discovered correlation holding
up out of sample; it depends on institutional plumbing that either exists or doesn't.

## 2. What has already been tested, checked explicitly before any candidate is proposed

This step matters as much as the candidates themselves — proposing something that only *sounds* new because
it uses different words for an already-tested mechanism would violate the instruction not to reopen prior
work. Full inventory, mechanism by mechanism:

- **Technical/price-pattern** (A, C, D, E, I): range expansion, opening-range breakout, ADX-conditioned
  breakout, consecutive-highs, rejection-tail bars — all falsified.
- **Detected-shock/regime continuation or reversal** (B, G): structural-break capitulation continuation;
  transient-impact post-shock reversal (daily and intraday) — both falsified.
- **Scheduled calendar/institutional-flow events** (F, H): pre-FOMC drift; turn-of-month price-insensitive
  buying — both falsified, both explicitly flagged by this project's own power analysis as *small-sample,
  few-occurrence* designs (31 and ~72 events respectively).
- **Execution-benchmark-driven mechanical flow** (L): VWAP-deviation reversion from VWAP-tracking execution
  algorithms — falsified.
- **Entropy/regime-state conditioning** (J, K): falsified, one methodologically corrected and re-tested.
- **Joint/multivariate regime-conditioning** (ML1, ML2): Random Forest over trend/vol/liquidity/calendar
  features, daily and intraday-measured — both falsified; MDA/SFI show no feature carries information alone
  or jointly.
- **MBO microstructure** (16 mechanisms + 3 foundational questions, full audit this session): every real
  signal found was either non-replicating or killed by passive-fill adverse selection/cost, confirmed twice
  more this session under an open execution-method assumption with a corrected full round-trip cost model.

**Four of these (C, F, H, L) already occupy exactly the category this task's own suggested list points
toward — "event-driven mechanisms" and "forced participant behavior."** Any new candidate in that same
family needs to be judged against this project's own **4-for-4 failure rate** in it, not evaluated as if the
category were untouched.

## 3. Candidates evaluated

### Candidate 1 — Cash-index closing-cross convergence window (auction dynamics / forced participant)

1. **Research question**: In the window immediately surrounding the Nasdaq cash-equity market's official
   close (its closing cross, ~15:50–16:16 ET), does MNQ exhibit a distinct volume/volatility/mean-reversion
   signature — beyond what the same clock-time window shows on an ordinary basis — consistent with mechanical,
   non-informational order flow converging the futures price to the newly-fixed official closing level?
2. **Mechanism**: Funds benchmarked to the "official close" (index funds, many institutional mandates, some
   settlement-linked derivatives) and index arbitrageurs who must reconcile a futures/cash basis are
   structurally compelled to transact in and around this specific, exchange-mechanical price-setting event,
   independent of any view on value. **Named loser/mechanism-clarity**: momentum-chasing intraday
   participants who trade into the resulting mechanical volume spike, mistaking benchmark-driven flow for
   information.
3. **Why different from prior work**: C tested the *opening* window with a *continuation* (information-lag)
   mechanism; F tested a *pre-event drift*; H tested *month-turn* price-insensitive buying (a directional,
   long-biased flow); L tested *continuous intraday* VWAP-tracking reversion. This candidate is the *closing*
   auction specifically, driven by *basis-convergence arbitrage and benchmark-to-close flow* — a distinct
   institutional mechanism from all four, and (unlike F/H) occurs **every trading day** (~1,500 occurrences
   in the 2020–2023 development block), avoiding the small-sample power problem this project's own power
   analysis flagged as a likely cause of F/H's inconclusiveness.
4. **Evidence needed**: A pre-registered, fixed window (e.g., 15:50–16:16 ET) compared against a matched
   control (the same window on days/via a placebo-shifted time), measuring volume, realized volatility, and
   short-horizon mean-reversion, with a falsifiable directional/magnitude prediction fixed in advance.
   **Material caveat, found while designing this candidate, not glossed over**: the *cleanest* test of the
   actual mechanism (does futures price converge toward the cash index's own newly-set print) requires the
   **cash NDX index level**, a data series this project does not currently own. An MNQ-only proxy (testing
   for an anomalous volume/volatility signature in the window, without directly measuring convergence to an
   external benchmark) is testable with owned data alone, but is a weaker, more indirect test of the stated
   mechanism than the full version would be.
5. **Is the effort justified?** Engineering cost is low (reuses existing session-boundary/OHLCV tooling,
   comparable in scope to Hypothesis L). But its expected value must be weighed against **this project's own
   4-for-4 failure rate in the closely related "scheduled institutional flow" family**, which is a real,
   relevant prior, not a coincidence to wave away. **Recommendation: the best-formed candidate identified in
   this review, but not high-confidence — worth logging for a future, explicitly low-prior-adjusted attempt
   if the owner wants to continue this family, not an immediate active recommendation.**

### Candidate 2 — Quarterly futures-roll forced-rebalancing window

1. **Research question**: In the days immediately surrounding each quarterly MNQ contract roll (IMM date),
   do liquidity (bid-ask/effective spread proxy) and short-horizon volatility show a systematic, forced-flow
   signature distinct from ordinary days, driven by index-tracking funds and CTAs that must roll exposure on
   a fixed schedule regardless of price?
2. **Mechanism**: Passive index-tracking vehicles and systematic trend-followers are contractually or
   mechanically required to close the expiring contract and open the new one within a defined roll window,
   independent of price level — a textbook forced, price-insensitive flow.
3. **Why different from prior work**: Distinct from H (turn-of-month, a *calendar* boundary tied to
   pension/401k contribution timing) — this is a *contract-mechanical* boundary tied to the futures product
   itself, with a different participant base (systematic futures traders, not equity-fund contribution
   flows) and a different expected effect (liquidity/volatility signature, not necessarily a net directional
   bias). Never previously framed as a trading hypothesis — this project's own roll-adjustment tooling
   (`engine/instruments.py`) treats roll dates only as a data-hygiene concern, not a hypothesis input.
4. **Evidence needed**: A pre-registered window around each of the ~24 quarterly rolls in the 2020–2023
   block, comparing volume/volatility/effective-spread proxies against a matched non-roll baseline.
5. **Is the effort justified?** **No — the same power problem this project already demonstrated for F (31
   events) and H (~72 events) applies here with an even smaller sample (~24 roll events over the development
   block)**. This project's own experience says a design at this occurrence count is unlikely to detect a
   modest effect with statistical confidence, and no argument is available for why this specific mechanism
   would produce an unusually large effect size that could clear that bar despite the small n. **Not
   recommended**, on this project's own prior evidence about its power limitations, not on the mechanism's
   plausibility (which is real).

### Candidate 3 — Scheduled macro-release reaction/reversion window (post-announcement, not pre-announcement)

1. **Research question**: In the minutes immediately following a scheduled, high-impact macro release (CPI,
   NFP, FOMC), does MNQ's initial directional reaction show systematic overshoot-and-partial-reversion,
   distinct from the drift-before-the-event mechanism F already tested?
2. **Mechanism**: The first wave of algorithmic/headline-reactive order flow at a scheduled release often
   overshoots fundamental value due to momentum-chasing and stop cascades; calmer, fundamentally-driven
   participants trade against the overshoot once the initial imbalance clears.
3. **Why different from prior work**: F tested *pre-announcement drift* (a risk-premium story, unrelated to
   the announcement's content); this tests *post-announcement overreaction*, a different mechanism and
   window. Genuinely distinct in mechanism from F.
4. **Evidence needed**: Pre-registered reaction/reversion windows keyed to public release timestamps (CPI/NFP
   at 8:30 ET, FOMC at 14:00 ET), same event-count constraint as F.
5. **Is the effort justified?** **No.** Two independent problems, both already demonstrated by this project's
   own prior work: (a) the same small-sample power limitation as F (a few dozen events per release type per
   year), and (b) **this is one of the most heavily studied, heavily arbitraged patterns in all of
   professional trading** — post-news overreaction/reversion on major index futures is textbook material for
   every macro desk and HFT shop, a far higher staleness prior than any other candidate considered here.
   **Not recommended.**

## 4. Candidates considered and excluded before full write-up, stated explicitly rather than silently dropped

- **Options-dealer gamma exposure / strike-level pinning near expiration**: a real, well-documented forced-
  flow mechanism (dealers short gamma must chase price to stay hedged). **Requires options open-interest/
  strike data this project does not own** — blocked on data availability, not on merit; would need explicit
  owner authorization for a new data source before it could even be scoped, per RESEARCH_RULES.md §0.3.
- **Cross-instrument lead-lag** (does ES or NDX-constituent price action lead MNQ): requires data on other
  instruments this project does not own, and is one of the most heavily arbitraged relationships in
  electronic markets (co-located cross-market arbitrage) — very high staleness prior even before any data
  question. Not pursued further.
- **Session-transition liquidity discovery** (thin-to-thick liquidity regime shift, e.g., US cash open):
  this is Hypothesis C in different language — already tested (opening-range continuation) and falsified.
  Not a new candidate.
- **Volatility-regime-triggered systematic deleveraging** (vol-targeting funds forced to reduce exposure
  after a realized-vol spike): substantially overlaps with ML1/ML2's regime-conditioning premise (volatility
  state as a predictive feature), already tested jointly and found to carry zero individual or joint signal
  (MDA/SFI). Not a materially different question.

## 5. Overall conclusion

**No candidate identified in this review clears a genuinely justified bar for immediate pursuit.** Candidate
1 (closing-cross convergence) is the most mechanistically distinct and best-powered idea available, and is
the only one worth preserving as a reference for a possible future attempt — but this project's own
accumulated record (four falsified hypotheses in the same broad "scheduled institutional flow" family, twelve
of twelve OHLCV hypotheses falsified overall, both ML attempts falsified, the entire MBO program exhausted)
constitutes a real, relevant, unfavorable prior that this review will not paper over for the sake of having a
recommendation. Candidates 2 and 3 are excluded on this project's own previously-demonstrated power and
staleness grounds, not on a fresh judgment call. The gamma/pinning and cross-instrument ideas remain blocked
on data ownership and are not evaluated further without owner direction to acquire new data.

**Honest bottom line**: this project has now tested a wide, well-reasoned, mechanism-first cross-section of
the plausible correlational and forced-flow hypothesis space for MNQ, across two datasets and two modeling
paradigms, and found no candidate that survives both signal-level scrutiny and realistic execution economics.
This is not evidence that no edge exists anywhere — it is evidence that this specific, now-extensively-mapped
idea-space does not contain one detectable at this project's current data, sample-size, and cost constraints.
Per RESEARCH_RULES.md's own reopening discipline, further work would need a genuinely new class of mechanism (not
another variant within an already-tested family), new data with explicit owner authorization, or new
evidence — none of which this review found. Returning to the standing Post-Closure Evaluation state.
