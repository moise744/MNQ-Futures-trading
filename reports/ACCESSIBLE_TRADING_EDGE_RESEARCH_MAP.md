# Accessible Trading Edge Research Map — Beyond MNQ-Intraday

**Scope note, stated before anything else**: RESEARCH_RULES.md (this project's governing document) currently scopes
the entire research program to MNQ specifically — a deliberate, explicit decision, not an oversight. This
document answers a broader question the owner posed directly: where might a small independent trader
realistically find an edge, across markets and time horizons, not constrained to MNQ or to intraday. **This
is exploratory analysis, not a redefinition of the MNQ project's own scope.** If a candidate below is judged
worth pursuing, formally adopting it would require its own deliberate decision and, if it changes what the
active research program covers, a genuine RESEARCH_RULES.md revision — not something this document does on its own.
**No implementation. No strategy proposed merely to have found something.**

---

## Section 1 — Executive Summary

**Final decision: (B) Interesting opportunities exist, but none currently justify testing *by this project,
as currently resourced and scoped*.** Several genuinely different, well-evidenced mechanisms exist outside
MNQ-intraday — most notably overnight-vs-intraday return decomposition (testable immediately, with data this
project already owns) and post-earnings-announcement drift in individual equities (one of the most
robust, long-documented anomalies in finance). The single most promising, immediately-testable candidate was
checked directly on owned data this session (§4.1a): the descriptive pattern (overnight contributing more of
MNQ's cumulative return than the cash session) points the same direction as the general literature, but is
**not statistically significant** at this sample size — inconclusive, not confirmed. Every other credible
candidate requires a market or dataset this project does not currently have, which is a deliberate scope
decision, not a research finding, to make before proceeding.

---

## Section 2 — Lessons From Completed MNQ Research, Carried Forward as Priors

- **Liquidity and competition are correlated.** Every MNQ-intraday mechanism this project found already
  professionally captured (queue position, adverse selection, index-arbitrage-style convergence) was captured
  *because* MNQ/NQ/ES are liquid enough to justify institutional infrastructure investment. This generalizes:
  the most liquid instrument in any asset class is the most likely to already be efficiently priced by
  sophisticated capital at short horizons.
- **Prediction alone did not solve the MNQ problem; forced/structural flow was a better lens, but still
  failed empirically once tested.** This project's own capitulation-mechanism work (Hypothesis M) found a
  real, externally-verified population difference (MNQ retail skew) that still did not produce a
  statistically robust price-action signature. This is a caution against assuming any newly-identified
  "real mechanism" automatically implies a testable edge — it does not; it only earns the right to be tested.
- **A crisp loser and a genuine competition analysis are the two filters that did the most work** in this
  project's own recent mechanism-map exercises (they downgraded the closing-auction candidate specifically).
  Both are applied rigorously below, not just invoked.

---

## Section 3 — Market Areas Where Small Traders May Realistically Compete

Time horizon and market liquidity, together, determine accessibility more than any single market
characteristic:

| Time horizon | Realistic for a small trader? | Why |
|---|---|---|
| Sub-second / HFT | No, categorically | Requires colocation, proprietary infrastructure — excluded outright, all markets |
| Intraday, liquid markets (index futures, FX majors) | Poor, per this project's own completed evidence | Dominated by the same colocated/algorithmic competition MNQ research already found decisive |
| Intraday, illiquid/niche markets | Marginal | Less competition, but wider spreads/costs and thin liquidity largely offset the reduced competition |
| Overnight (close-to-open holding) | **Best-evidenced accessible category** | Not latency-sensitive — the "edge," if real, is earned by *holding through* a window, not reacting faster than anyone else |
| Multi-day to multi-week (swing) | Moderate | Some crowded factors (momentum, value) but also genuinely under-exploited niches (PEAD); requires patience, not speed |
| Multi-week to multi-month (position/trend) | Moderate, capital-constrained here specifically | Real, persistent risk premia exist (trend-following, carry) but need diversification across many markets to be tradable smoothly — a genuine problem for a $400 account |

**The single clearest generalizable principle**: this project's own research already demonstrates that
*speed* is not where a small trader can compete. Every accessible candidate below wins (if it wins at all)
by being willing to hold a position through a window sophisticated, capacity-constrained, or
mandate-constrained capital is unwilling or unable to hold — not by reacting faster.

---

## Section 4 — Candidate Mechanisms, Full Analysis

### 4.1 Overnight vs. intraday return decomposition (equity index futures/products, including MNQ itself)

1. **Description**: for equity index instruments, does the return earned holding a position from the cash
   market's close to its next open ("overnight") differ systematically from the return earned holding through
   the cash session itself ("intraday") — a well-documented empirical decomposition in the US-equities
   academic literature, not yet tested by this project in this specific form.
2. **Mechanism**: proposed explanations in the literature include (a) an overnight risk premium — holding
   through an extended window of unpriced news/gap risk when continuous two-sided liquidity is thinner
   requires compensation; (b) documented patterns of passive/index-fund buying concentrated at or near the
   close; (c) retail order flow concentrated during cash-market hours, with dealers adjusting inventory
   (and pricing) overnight in response. **This project's own honest caveat**: the specific magnitude and
   even the sign of this effect in the published literature should be treated as a claim to verify on this
   project's own data, not assumed true by citation alone — general knowledge of an academic finding is not
   the same as this project's own evidentiary standard.
3. **Participants**: passive/index funds and benchmark-tracking desks (a specific, named class) on one side;
   overnight liquidity providers/dealers required to bear gap risk on the other.
4. **Loser**: whoever is structurally required to be on the other side of concentrated closing-period flow
   without being compensated for the overnight risk they then carry — a clearer, more specific loser than
   this project's own closing-auction candidate managed to identify, because the risk-bearing role (not just
   "whoever trades opposite a mispricing") is the named cost.
5. **Persistence**: if real, plausibly persists because the risk premium is a compensation for a real,
   uninsurable overnight risk exposure, not an exploitable mispricing that pure information advantage would
   erase — this is the single most important distinction from every already-closed MNQ mechanism, which were
   information/timing edges, not risk-bearing compensation.
6. **Competition**: unlike queue-position or index-arbitrage-convergence mechanisms, this does **not**
   require reacting faster than anyone else — it requires only deciding, in advance, to hold through a
   specific window. This substantially weakens the "colocation/speed" competition objection that closed
   almost every MNQ-intraday candidate. The remaining competition concern is capital-scale: large funds
   already systematically manage overnight exposure, but a small trader taking the *same side* they do is not
   competing against them, it is aligning with them.
7. **Accessibility**: high — requires no colocation, no proprietary data (the segmentation uses only public
   session-hour knowledge), and works with data this project already owns (MNQ's own 24-hour OHLCV corpus).
8. **Data requirements**: none beyond what is already owned.
9. **Testing method**: decompose the already-owned 2020–2023 MNQ corpus into cash-session ("intraday": cash
   open to cash close) and non-cash-session ("overnight": cash close to next cash open) return components per
   day; compare cumulative and average per-period returns of each segment, with block-bootstrap significance
   testing (reusing `engine/features/significance.py`, exactly as every other hypothesis in this project has
   done) — a cheap, immediately actionable first check requiring no new infrastructure.
10. **Previous research relationship**: **genuinely not previously tested.** Hypothesis C tested
    continuation *after* the cash open; this tests which *segment* of the full day earns the return in the
    first place — a different question entirely, not a variant of C.
11. **Research decision: Strong candidate for hypothesis development** — but specifically for a
    **verification step on already-owned MNQ data first**, before any decision about whether this becomes a
    dedicated new research thread, given it can be checked immediately at near-zero cost.

### 4.2 Post-earnings-announcement drift (PEAD), individual equities

1. **Description**: following an earnings announcement with a surprise (actual vs. expected), the stock's
   price continues drifting in the surprise's direction for weeks afterward, rather than adjusting instantly.
2. **Mechanism**: under-reaction to new information (slow analyst/investor revision of expectations) combined
   with limits to arbitrage — the mispricing is idiosyncratic to a single stock, making it costly and
   risky for large, diversified institutional capital to correct in size relative to the payoff.
3. **Participants**: under-reacting investors/analysts on one side; sophisticated arbitrageurs constrained by
   idiosyncratic-risk capacity limits on the other, unable to fully correct it.
4. **Loser**: investors who sell immediately after a positive surprise (or buy after a negative one) without
   waiting for the market to fully incorporate the news, leaving the subsequent drift on the table — or
   equivalently, the pre-surprise holders who under-react and hold too little/too much relative to the news.
5. **Persistence**: this is one of the longest-documented anomalies in the academic finance literature (multi
   -decade), and its persistence despite being famous is itself informative — the standard explanation is
   that the required capital allocation, per idiosyncratic bet, is too small and too risk-concentrated for
   large funds to systematically harvest at scale without excess single-name risk, which is a genuine,
   structural (not merely "unnoticed") reason for persistence.
6. **Competition**: partially crowded (dedicated "event-driven" and statistical-arbitrage funds exploit this
   at scale), but its documented persistence across decades of publication suggests it has not been fully
   eliminated the way faster, more capital-efficient anomalies have. A small trader is not competing on
   speed here — the drift plays out over weeks — but does compete for information quality (accurate,
   timely earnings-surprise and consensus-estimate data).
7. **Accessibility**: moderate. No colocation or special execution technology required. The main
   accessibility question is data: reliable earnings-surprise/consensus-estimate data typically requires a
   paid subscription (e.g., IBES-style estimate data) — a real, disclosed cost, though far cheaper than
   colocation or institutional infrastructure.
8. **Data requirements**: earnings-surprise and consensus-estimate history for a stock universe — **not
   currently owned**, a new data source and a new market (equities, not MNQ futures).
9. **Testing method**: event-study design — measure post-announcement returns conditioned on surprise
   direction/magnitude, against a matched non-event control, with purged/embargoed treatment for overlapping
   holding periods across a stock universe (this project's own purged-CV machinery is directly reusable in
   principle).
10. **Previous research relationship**: entirely outside this project's MNQ-only scope — not addressed,
    not closed, genuinely new to this project's own research history.
11. **Research decision: Interesting but difficult** for this project specifically — the mechanism is
    strong and well-evidenced, but requires a new market and new data, which is a deliberate scope decision
    to make explicitly, not a natural next step from current MNQ infrastructure.

### 4.3 Commodity futures roll yield / hedging-pressure risk premium

1. **Description**: commodity futures term structure (contango/backwardation) reflects a risk premium paid
   to whoever takes the other side of commercial producers'/consumers' hedging demand.
2. **Mechanism**: commercial hedgers (e.g., producers wanting to lock in a future sale price) are willing to
   accept a below-expected-future-spot price to transfer risk; speculators who take the other side earn a
   risk premium for providing that insurance (the classical "normal backwardation" theory, later
   substantiated empirically across commodity futures).
3. **Participants**: named and specific — commercial producers/consumers (hedgers) on one side, speculative
   risk-bearers on the other.
4. **Loser**: not a "loser" in the adverse-selection sense — the hedger *willingly* pays the premium as the
   cost of risk transfer, a fundamentally different (and arguably more durable) persistence story than any
   MNQ mechanism tested, none of which had a genuinely willing counterparty.
5. **Persistence**: a compensation-for-risk-bearing story, not an information or speed edge — plausibly the
   most durable mechanism type in this entire document, since it does not require anyone to be "beaten,"
   only compensated.
6. **Competition**: well known and actively harvested by commodity-trading advisors and dedicated
   risk-premia funds; more crowded than it was decades ago, but the underlying hedging-pressure mechanism has
   not disappeared, since commercial hedging need is structural, not a mispricing to be arbitraged away.
7. **Accessibility**: moderate — no colocation needed, some commodity futures now have micro-sized contracts
   fitting smaller capital, but requires a new market and new data this project does not currently track.
8. **Data requirements**: commodity futures term-structure data across multiple commodities — not owned.
9. **Testing method**: measure historical roll yield/term-structure slope per commodity, test whether it
   predicts subsequent returns net of costs, across a commodity universe with regime/time-period robustness
   checks.
10. **Previous research relationship**: entirely outside current scope — new market, not previously
    addressed.
11. **Research decision: Interesting but difficult** — strong mechanism, genuine persistence logic, but a
    new market/data commitment, and increasingly crowded relative to its historical prime.

### 4.4 FX carry trade

1. **Description**: currencies with higher interest rates tend to outperform, on average, currencies with
   lower interest rates, beyond what uncovered interest rate parity would predict.
2. **Mechanism**: compensation for currency-crash risk — carry trades are systematically exposed to sharp,
   infrequent reversals (crash risk), and the average excess return is compensation for bearing that
   left-tail exposure.
3. **Participants**: carry-trade practitioners (large macro funds, banks) earning the premium; the "loser" is
   more precisely a *risk*, not a counterparty — whoever bears the crash risk when it materializes.
4. **Loser/risk-bearer**: the carry trader themselves, in bad states of the world — a genuine, non-trivial
   tail-risk cost, not a free lunch, which is exactly why the average premium persists.
5. **Persistence**: real, multi-decade documented, persists precisely because it is genuinely risky, not
   because no one has noticed it.
6. **Competition**: extremely well known, heavily traded by macro hedge funds and banks; a small trader is
   not disadvantaged by speed here, but the strategy's true risk (large, correlated crash risk, e.g. 2008,
   the 2015 CHF de-pegging) is easy to underestimate from a short backtest window — a serious risk-management
   concern for a small, undiversified account specifically.
7. **Accessibility**: high nominally (FX/currency futures are broadly retail-accessible), but the tail-risk
   profile is a poor match for a small, non-diversified account that cannot absorb an infrequent large loss.
8. **Data requirements**: interest-rate differential and FX data across currency pairs — not owned.
9. **Testing method**: standard carry-portfolio construction and testing, well-established in the academic
   literature; would need this project's own robustness/tail-risk analysis before any real capital exposure.
10. **Previous research relationship**: entirely outside current scope.
11. **Research decision: Real but likely a poor fit given accessibility constraints specific to this
    project's stated $400 starting capital** — the mechanism is genuine, but a small, undiversified account
    is poorly positioned to bear the crash-risk exposure that is the actual source of the premium.

### 4.5 Time-series momentum / trend-following (multi-market, multi-week)

1. **Description**: assets that have trended over recent months tend to continue trending, at a
   multi-week-to-multi-month horizon, across a diversified basket of futures markets.
2. **Mechanism**: gradual information diffusion (slow investor response to fundamental news) and
   behavioral anchoring/disposition effects, compensated further by the strategy's role as a source of
   crisis-alpha (trend-followers have historically profited during major dislocations, a form of insurance
   provision to the rest of the market).
3. **Participants**: slow-reacting fundamental investors on one side; systematic trend-following CTAs on the
   other, who have run this strategy profitably (if with declining/crowded returns) for decades.
4. **Loser**: investors who under-react to gradually-diffusing information, and hedgers/other participants
   willing to pay for the crisis-period insurance trend-following can provide.
5. **Persistence**: genuinely durable at the industry level (CTAs remain a large, ongoing asset class), though
   published returns have become more modest as the strategy has become crowded — an honest, disclosed
   headwind, not a reason to dismiss it outright.
6. **Competition**: significant — a mature, well-capitalized industry (CTAs) already runs this at scale.
7. **Accessibility — the decisive constraint for this project specifically**: the strategy's own risk-control
   logic depends on **diversification across many, largely uncorrelated futures markets** to smooth an
   otherwise choppy, low-hit-rate return stream. A $400 account cannot hold meaningful, appropriately-sized
   positions across even a modest basket of futures markets simultaneously (MNQ-scale micro contracts help,
   but a genuinely diversified multi-asset trend book is a much larger capital commitment) — a real,
   structural accessibility failure specific to this project's capital level, not a flaw in the mechanism.
8. **Data requirements**: multi-market futures data — not owned beyond MNQ.
9. **Testing method**: standard time-series-momentum construction (well documented in the academic and CTA
   literature) — not attempted here.
10. **Previous research relationship**: outside current MNQ-only scope.
11. **Research decision: Real but currently inaccessible** given this project's specific capital constraint —
    not a mechanism problem, a sizing/diversification problem.

### 4.6 VIX futures term-structure roll yield (short volatility)

1. **Description**: VIX futures typically trade in contango, historically rewarding systematically short
   volatility-futures positions with a positive roll yield.
2. **Mechanism**: compensation for bearing tail/crash risk — volatility spikes sharply and unpredictably in
   market stress, and the roll yield is compensation for the (rare but severe) risk of being short volatility
   exactly when it spikes.
3. **Participants**: option/volatility hedgers willing to pay for protection (long-vol) on one side; systematic
   short-vol sellers earning the premium on the other.
4. **Loser/risk-bearer**: the short-vol seller, in a crisis — this strategy has produced well-documented,
   catastrophic single-day losses (February 2018's "Volmageddon" specifically), a real, publicly-documented
   blow-up event, not a hypothetical risk.
5. **Persistence**: the premium is real and has a real risk-compensation logic, similar to carry and
   commodity hedging-pressure premia.
6. **Competition**: extremely crowded — this became one of the most popular systematic strategies in
   retail-accessible form (leveraged/inverse VIX ETPs) prior to 2018, and its own crowding directly caused the
   2018 blow-up, a textbook example of a real premium becoming dangerously over-exploited.
7. **Accessibility**: nominally high (retail-accessible via futures or ETPs), but the risk profile
   (infrequent, severe, correlated-with-everything-else-going-wrong losses) is a poor match for a small,
   undiversified account with no capacity to absorb a single catastrophic loss.
8–9. Data/testing: not attempted, given the disqualifying risk profile below.
10. **Previous research relationship**: outside current scope.
11. **Research decision: Real but competed away, and additionally disqualified on risk-suitability grounds**
    for a small account specifically — the clearest example in this document of a real mechanism that
    should be rejected regardless of edge magnitude, given this project's own capital-preservation priorities.

---

## Section 5 — Rejected Opportunities, and Why

| Opportunity | Rejected because |
|---|---|
| Any sub-second/HFT mechanism, any market | Requires colocation/infrastructure — categorically excluded |
| Index-inclusion front-running | Increasingly and heavily arbitraged by dedicated index-arb funds; documented weakening in the academic literature over time |
| Small-cap/micro-cap "under-coverage" | Real observation, not a crisp, testable mechanism — lacks a specific, falsifiable prediction distinct from "small caps are less efficient in general" |
| FX carry trade | Genuine premium, but its crash-risk profile is a poor fit for a small, undiversified account (§4.4) |
| Time-series momentum/trend-following | Genuine, durable premium, but requires multi-market diversification this project's capital cannot support (§4.5) |
| VIX term-structure roll yield | Genuine premium, but catastrophically crowded and risk-unsuitable for a small account (§4.6) |
| Everything already covered in the MNQ-intraday research program | Directly tested and falsified this project's own extensive prior work (Section 2) |

---

## Section 6 — Highest-Priority Research Candidates

1. **Overnight vs. intraday return decomposition (§4.1)** — highest priority by a clear margin: testable
   immediately with owned data, no new market or dataset required, a genuinely different mechanism type
   (risk-bearing compensation, not information/speed) than anything this project's MNQ-intraday work
   addressed, and a crisp, specific loser identification.
2. **Post-earnings-announcement drift (§4.2)** — the strongest mechanism in this entire document by academic
   evidence quality and duration, but requires a deliberate scope decision (new market: equities; new data:
   earnings surprise/estimates) before any further work.
3. **Commodity futures hedging-pressure risk premium (§4.3)** — a genuinely different mechanism *type*
   (willing risk transfer, not adverse selection), worth keeping on record even though it also requires a
   new market/data commitment.

---

## Section 7 — Recommended Next Research Actions

1. **Immediate, near-zero-cost**: verify §4.1 (overnight-vs-intraday decomposition) on the already-owned MNQ
   2020–2023 corpus. This requires no new data, no scope decision, and directly tests whether this
   project's own instrument shows the pattern the broader literature documents for equities generally —
   a legitimate first step, distinguishable from every other candidate here specifically because it needs no
   authorization to begin looking. **Done, same session, as a descriptive check — see §4.1a below.**

### 4.1a — §4.1 verification result (descriptive check, not a formal pre-registered trial)

Computed directly on the owned 2020–2023 MNQ corpus: cash-session boundaries (9:30/16:00 America/New_York,
DST-aware) applied to 1,234 identified sessions, decomposing each day into an intraday segment (cash open →
cash close) and an overnight segment (prior cash close → this cash open).

| Segment | n | Cumulative log return | Mean per-period | Std | p (≠0) |
|---|---|---|---|---|---|
| Intraday | 1,234 | +0.213 (≈21.3%) | +0.000173 | 0.01058 | 0.501 |
| Overnight | 1,233 | +0.335 (≈33.5%) | +0.000272 | 0.00854 | 0.219 |
| Difference (overnight − intraday) | — | — | +0.000099 | — | 0.807 |

**Descriptively, overnight contributed more of MNQ's total cumulative return than the cash session did over
2020–2023 — directionally consistent with the general academic "overnight effect" finding for equities.**
**Statistically, neither segment's mean is distinguishable from zero, and the difference between them is
nowhere close to significant (p=0.807)** — both confidence intervals are wide and heavily overlapping. This
is an honest, inconclusive-at-this-sample-size result: consistent with the literature's general finding in
direction, but not a validated signal in this project's own data. It does **not** clear this project's own
evidentiary bar for anything beyond "worth remembering, not worth building on yet." A longer sample, a
regime breakdown, or a different segment definition (e.g., excluding the 2020 COVID-crash period, whose
own extreme moves could dominate both segments' variance) would be needed before this could be treated as
more than a plausible, unconfirmed pattern.
2. **Deliberate, before any further action**: if §4.1 shows a real signature, decide explicitly whether to
   develop it as a formal MNQ hypothesis (in-scope, no RESEARCH_RULES.md revision needed) or as the seed of a broader
   overnight-holding thesis across other instruments (a genuine scope expansion, needing its own decision).
3. **Not recommended without an explicit owner decision to expand scope**: any of §4.2–§4.6, all of which
   require a new market, new data, or both — real, interesting mechanisms, correctly not pursued
   automatically just because they were found in this exercise.

---

## Final Decision

**(B) Interesting opportunities exist, but none currently justify testing** — with one specific, narrow
exception (§4.1's verification step) that is cheap enough, and different enough from anything already tested,
to be worth checking immediately without requiring a scope decision first. Every other candidate in this
document is real, economically grounded, and honestly evaluated — and every one of them fails either
competition, accessibility, or risk-suitability for this project as currently capitalized and scoped, or
requires a deliberate expansion beyond MNQ that is the owner's decision to make, not a default outcome of
this research exercise.
