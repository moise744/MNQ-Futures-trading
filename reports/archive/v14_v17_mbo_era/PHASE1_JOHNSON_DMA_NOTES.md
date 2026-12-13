# Phase 1 — Detailed Notes: Algorithmic Trading & DMA (Barry Johnson)

**Method**: notes taken chapter by chapter, applying the owner's own 8-question framework to every concept
with genuine mechanism potential: (1) participant, (2) objective, (3) constraint, (4) resulting behavior,
(5) winner/loser, (6) why it might survive competition, (7) MNQ-observability, (8) mechanism vs. pattern.
**Explicit discipline being followed**: no trading strategy is extracted here, no concept is prematurely
converted into a hypothesis — this file is knowledge-building only. Cross-referenced against Harris's
*Trading and Exchanges* and Lehalle & Laruelle's *Market Microstructure in Practice*, both already in this
project's corpus, and against this project's own completed research, where directly relevant.

---

## Chapter 1 — Overview

**Core institutional structure established**: buy-side (institutional/hedge fund investors) generates
orders from investment decisions; sell-side (brokers/dealers) execute them. Three "core execution methods"
exist along a control/effort spectrum: manual ("high-touch," a human trader works the order), algorithmic
("low-touch," a rule-based system splits and places child orders automatically), and DMA ("zero-touch," the
client uses the broker's own market-access infrastructure directly, bearing full responsibility for the
child-order decisions themselves). Sponsored access extends this further for latency-sensitive clients, who
connect using the broker's market identifier but their own infrastructure.

**Key mechanism-relevant fact, directly bearing on this project's own history**: the book explicitly states
that co-located, ultra-low-latency sponsored access exists specifically to serve "high-frequency trading
strategies" — an institutional category with its own dedicated access tier. This corroborates, from an
institutional-structure angle rather than a market-microstructure-research angle, this project's own
v14.0-era finding that queue-position competition at the touch is structurally a game played by participants
with dedicated infrastructure this project cannot replicate. Not new information, but an independent,
practitioner-literature confirmation of an already-established conclusion.

**Three generations of trading algorithms, historically**: (1) schedule-driven benchmark algorithms (TWAP,
then VWAP) — vulnerable to being "spotted" by other participants due to predictable, static trading
patterns, which is *why* randomization was later added and *why* dynamic (POV-style) algorithms emerged; (2)
cost-driven algorithms (Implementation Shortfall, following Perold 1988) — arose specifically because
transaction-cost-analysis research found market impact was *not* the only significant cost; timing risk and
opportunity cost could exceed it; (3) liquidity-driven algorithms — arose from market fragmentation
(ECNs/ATSs proliferating) and increasing order-book transparency, requiring algorithms that actively search
multiple venues including dark pools.

**8-question analysis — predictability of first-generation (static, schedule-driven) execution algorithms**:
1. *Participant*: any institution using an early-generation static VWAP/TWAP algorithm (a real, historically
   documented population, not hypothetical).
2. *Objective*: execute a large order near a benchmark (VWAP) at low apparent effort/cost.
3. *Constraint*: a schedule fixed in advance, based on a *historical* volume profile — not adaptive to that
   day's actual conditions.
4. *Resulting behavior*: predictable, roughly-static child-order flow at knowable times/sizes.
5. *Winner/loser*: the book states plainly that "other market participants could easily spot and take
   advantage of such regular trading patterns" — predatory/opportunistic traders are the explicit named
   winner; the institution running the static schedule is the named loser.
6. *Persistence*: **this book itself explains why this does NOT persist** — it directly motivated the
   industry's own shift to randomized and dynamic (POV) algorithms specifically to eliminate the
   predictability. This is a case of a real, once-real mechanism whose exploitation caused its own
   correction — a useful, concrete illustration of "competition erodes an inefficiency" happening within the
   book's own historical narrative, not just asserted in the abstract.
7. *MNQ-observability*: modern algorithms (the ones actually operating on MNQ today) are already
   randomized/dynamic specifically *because* of this history — meaning the naive, exploitable version this
   mechanism describes is very unlikely to be present in current MNQ order flow. This is a useful, concrete
   reason *not* to pursue "detect and trade against static schedule-driven execution" as an MNQ hypothesis —
   the book's own institutional history explains why the target behavior has already been designed out.
8. *Mechanism vs. pattern*: a genuine mechanism (named participant, named loser, explicit persistence logic)
   — but one the book itself documents as already competed away. Recorded here specifically as a candidate
   to **not** pursue, with the book's own reasoning as the citation, rather than needing this project to
   discover the same conclusion independently later.

**The "trader's dilemma" (Kissell & Glantz 2003), cited repeatedly**: trading fast/aggressively raises market
impact cost but reduces timing risk exposure; trading slow/passively lowers impact cost but raises timing
risk. This is presented as the central tension underlying *all* execution algorithm design — directly
relevant vocabulary for framing this project's own already-completed passive-vs-aggressive execution
findings (idea #7, idea #1-refined) in the book's own terms: this project's idea #1-refined finding (passive
entry fails on non-fill risk; aggressive entry fails on cost) is a concrete, empirical instance of exactly
this trade-off resolving unfavorably in both directions for that specific mechanism.

**Agency vs. principal trading**: in agency trading the broker is a pure conduit and the client bears all
market risk; in principal trading the dealer immediately assumes the position risk from their own inventory,
priced to compensate for that risk. This is the institutional vocabulary for a mechanism this project has
already studied in its own terms (dealer inventory risk pricing, idea #8's adverse-selection finding) — not
new, but confirms the book's institutional framing aligns with market-microstructure theory already in this
project's corpus.

**Block trading / crossing / dark pools**: large orders create genuine price risk if shown openly
("signalling risk" — explicitly named). Historically handled "upstairs" (off-exchange, broker-negotiated);
now increasingly via anonymous crossing systems (POSIT, Liquidnet-style ATSs) that match orders at set times
or continuously, with price often derived externally (e.g., primary-market midpoint) rather than
independently discovered. **Explicit trade-off stated**: crossing offers a better price but a materially
lower, non-guaranteed probability of execution — institutions often run a dual strategy (rest part of an
order in a dark pool while working the remainder on-exchange to ensure completion).

---

## Chapter 2 — Market Microstructure

Largely consistent with, and less detailed than, Harris's *Trading and Exchanges* (already fully read in
this project's corpus) on core microstructure theory (quote-driven vs. order-driven markets, price/time vs.
price/pro-rata matching, transparency, market fragmentation). Read specifically for content *not* already in
Harris or Lehalle & Laruelle, or for a genuinely different framing:

**A distinct, useful framing not emphasized the same way in this project's existing corpus**: the book
explicitly separates the trading process into three sequential stages — (1) price formation (deciding what
price you're willing to trade at), (2) price discovery/trade execution (finding a counterparty), (3)
reporting/clearing/settlement. This is a clean vocabulary for auditing any future mechanism candidate: which
of these three stages does the proposed mechanism actually operate on? (Most of this project's already-
tested MNQ mechanisms operate on stage 2 — order-book/queue dynamics; none have specifically targeted stage
1 mispricing or stage 3 settlement/clearing effects as their own distinct mechanism class.)

**Price/pro-rata matching (futures-relevant, distinct from equities' price/time priority)**: the book
explicitly states pro-rata matching is "more common in futures markets" — rewarding order *size* rather than
*time* of entry at a given price level. **This is directly relevant to MNQ and has not been explicitly
checked against this project's own already-closed queue-position findings (idea #7, idea #14/H22)**: those
mechanisms were developed and tested under an implicit or explicit price/time framing (queue formation,
promotion). If CME's actual MNQ matching engine uses (or partially uses) pro-rata rather than strict
price/time priority, the economic logic of "being first in the queue" (this project's own foundational
v14.0 finding about speed-dominated queue competition) could be importantly different from "having the
largest resting size at a price level" — a genuinely distinct competitive dynamic (size competition, not
purely latency competition) that this project has not explicitly verified for MNQ's specific matching rules.
**Flagged as a concrete, checkable fact this project should verify (CME's published rulebook for MNQ/NQ),
not assumed either way** — this is exactly the kind of "genuinely new mechanism explanation" the owner's
reopening criteria require before revisiting queue-position work, if it turns out pro-rata matching applies
and was not accounted for in the original idea #7/#14 designs.

**Transaction cost taxonomy (explicit vs. implicit costs)**: explicit = commissions, fees, taxes (visible,
easily measured). Implicit = spread cost, delay cost, market impact (temporary + permanent components),
price trend, timing risk, opportunity cost (hidden, harder to measure, often larger in practice — "the
hidden part of an iceberg, 9/10ths below the surface," per Wagner & Edwards 1993, cited in the book).
**Directly useful, precise vocabulary this project's own cost-viability work (H16/Q28, idea #1-refined's
corrected round-trip test) has been implicitly reasoning about without this exact taxonomy**: this project's
"commission-plus-fee" cost levels (H16/Q28) map to the book's *explicit* costs; the "spread-crossing cost"
this session's correction added maps to the book's *implicit spread cost*; what neither has yet explicitly
separated out and measured for any MNQ mechanism is the *permanent* vs. *temporary* market impact split, nor
*delay cost* specifically (price movement between signal-generation and order-dispatch) — worth keeping in
mind as a more precise framework for any future cost accounting, not a new hypothesis in itself.

**Delay cost, specifically** — a component this project has not explicitly separated out in any prior
cost analysis: the price change between when a trading decision is made and when the order actually reaches
the market. For any of this project's own hypotheses (which all assume near-instantaneous reaction to a
detected signal), delay cost has implicitly been assumed to be zero or negligible — an assumption worth
naming explicitly as a modeling simplification, not yet a flagged problem.

---

---

## Chapter 3 — World Markets

Largely a reference/survey chapter (asset-class definitions, exchange/ECN/ATS/dark-pool landscape by asset
class, global size/turnover/adoption statistics). Read in full per the owner's "do not skip chapters"
instruction, but most content is background rather than mechanism-bearing. Two things worth recording:

**Direct, explicit confirmation of the pro-rata matching question flagged after Chapter 2** — this chapter
states it plainly, not just implies it: *"Conventionally, stock markets have tended to adopt a price/time
based priority for their trade matching, whilst listed derivatives exchanges have often used a
price/pro­rata based approach."* This is a stronger, more direct citation than Chapter 2's version and
specifically names "listed derivatives exchanges" — exactly CME's category, where MNQ trades. **This
strengthens, but does not resolve, the already-flagged verification item**: whether MNQ/NQ specifically use
pro-rata (size-rewarding) rather than price/time (speed-rewarding) matching remains a fact to check against
CME's own rulebook before it can inform any reopening decision for this project's closed queue-position work
(idea #7, idea #14/H22).

**Order-flow/liquidity structural fact, not previously in this project's corpus**: centralisation and
fragmentation across venues run in "seemingly endless cycles," driven by the network effect (liquidity begets
liquidity, favoring incumbents) counterbalanced by fragmentation pressure from transparency, technology, and
regulation favoring new entrants. Presented as a general market-structure dynamic, not a mechanism with a
specific named loser — noted for context, not as a candidate.

---

## Chapter 4 — Orders

The most mechanism-dense chapter so far. Two findings stand out as directly relevant to this project's own
research history.

**Stop orders — the book's own description matches this project's Hypothesis M mechanism almost exactly**:
*"Whilst stop orders are a useful tool, they can also have considerable market impact, in particular when
the market is at its most vulnerable. Upon activation, all stop orders tend to accelerate the price trend
that triggered them... The stop order is effectively looking for liquidity when it has already decreased. If
it manages to execute then the imbalance will be even greater."* This is a direct, professional-literature
statement of the exact economic logic behind this session's Hypothesis M (forced stop-driven selling
accelerating an already-adverse move, precisely when liquidity is thinnest). **This confirms the mechanism's
underlying plausibility is real and well-documented — it does not retroactively validate Hypothesis M's own
empirical result**, which found the specific 330-point/1-minute-bar operationalization did not produce a
statistically robust reversion signature. The book describes what happens *during* the stop-driven cascade
(accelerating, self-reinforcing); it says nothing about a subsequent *reversion* once the cascade completes,
which is the specific, distinct claim Hypothesis M tested and which failed. Worth keeping this distinction
explicit: the forced-selling mechanism itself is well-evidenced; the reversion-afterward hypothesis built on
top of it is a separate claim this project has already tested and found not supported.

**Implied orders in futures spread trading — genuinely new context for interpreting this project's own MBO
order-book findings**: the book states that a substantial share of trading volume in futures markets is
attributable to *implied* orders — liquidity in an outright contract's order book that is mechanically
derived from calendar-spread (and butterfly-spread) order combinations, not independent standalone risk-
taking interest. Cited figures: up to 44.6% of trades in a newer futures market (NYMEX energy), and still
around 16% of trading (11.5% of volume) even in a mature market (CME Eurodollars). **This raises a
genuinely new consideration for this project's own already-closed MBO order-book research** (idea #7's
"large displayed queues at round numbers," idea #14/H22's queue-promotion work): some fraction of the
displayed depth this project measured in MNQ's own order book may be *implied* liquidity mechanically
generated by calendar-spread trading (front-month vs. back-month MNQ) rather than independent standalone
interest. This does not change any already-reported result (the measurements themselves are of the order
book as it actually was, regardless of what generated the liquidity), but it is a new piece of market-
structure context worth remembering if this project's MBO tooling is ever revisited: whether this project's
`engine/adapters/databento_pre.py` and canonical event model already handle (or need to separately consider)
implied-order-derived liquidity is an open, not-yet-checked question, not a finding.

**Hidden/iceberg order mechanics**: iceberg orders (small visible "peak," large hidden reserve) retain time
priority for their displayed portion but only price priority for the hidden remainder — meaning a later
iceberg order with a *larger* display size can out-fill an earlier iceberg with a smaller one, since each
fully-filled peak generates a new time-stamped child order. This is a precise mechanical detail relevant to
this project's own already-closed idea #4 (iceberg/refreshing-wall absorption, found untestable due to
rarity in the corpus) — not a reason to reopen it, but useful, more precise vocabulary for understanding why
such patterns are hard to detect reliably from the observable order book alone (the *rate* of peak refresh,
not just presence of refreshing, carries information this project's idea #4 design may not have used).

**Pegged, discretionary, and scale orders**: mechanically interesting (dynamic limit prices tracking the
best bid/offer/midpoint, or price latching similar to trailing stops) but did not surface any new mechanism
candidate distinct from material already covered.

---

## Chapter 5 — Algorithm Overview (§5.4–5.8, detailed per-algorithm content)

Covers the three named algorithm families in detail (impact-driven, cost-driven, opportunistic), plus a
closing section on asset-class-specific algorithm variants. Read in full; content below is organized by
mechanism relevance rather than strictly by book order.

**TWAP / VWAP — direct continuation of Chapter 1's static-schedule predictability finding**: TWAP's
fixed-time-slice schedule is the clearest case of the exploitable predictability already logged in Chapter
1's notes; the book repeats that randomization was added specifically to counter this. VWAP is less naively
predictable (volume-weighted, not time-weighted) but carries its own distinct constraint: it depends on a
*historical* volume profile as a forecast for *today's* actual volume distribution. On a day where realized
volume deviates materially from the historical profile (a news day, an unusual session), a VWAP algorithm's
schedule becomes systematically wrong in a predictable direction — noted as background, not pursued further
here since detecting and trading against *other participants'* VWAP algorithms would require observing their
child-order flow, which is not something this project's OHLCV or MBO data can attribute to a specific
execution algorithm rather than to normal order flow.

**POV (percent of volume) — a genuine, named self-reinforcing-impact mechanism, explicitly flagged as a
candidate to record but not pursue at this project's scale**: the book states that when multiple POV
algorithms (from different institutions) are simultaneously active in the same, particularly illiquid, asset,
each one's own participation inflates the very volume the others are measuring and reacting to — a feedback
loop that can push the collective schedule faster and further than any single participant intended. Applying
the 8-question framework:
1. *Participant*: multiple institutional POV-algorithm users, simultaneously active in the same name.
2. *Objective*: each wants to trade a large order while keeping pace with (not exceeding) a fixed fraction of
   market volume, to limit its own footprint.
3. *Constraint*: the volume each algorithm measures already includes the other algorithms' own child orders —
   none of them can see that the "market volume" they're reacting to is partly their own peers' activity.
4. *Resulting behavior*: a self-reinforcing acceleration loop — more POV participation → higher measured
   volume → higher target participation → still more POV participation.
5. *Winner/loser*: the book does not name a clean winner; this reads more as a mutual-harm dynamic (all
   participating institutions pay more impact than intended) than a mechanism with an external counterparty
   profiting from it. This is an important distinction from this project's other mechanism candidates, all of
   which require a *named loser on the other side of the trade* (0.6) — a symmetric feedback loop among
   several similarly-motivated institutions does not obviously produce one.
6. *Persistence*: plausible — this is a coordination failure (no single POV algorithm can see or control the
   others), which is exactly the kind of inefficiency that structurally resists being competed away by any one
   participant acting alone.
7. *MNQ-observability*: genuinely unclear. This mechanism is most plausible in a name with several
   simultaneously active large institutional participants and comparatively thin liquidity — a profile that
   fits illiquid single-name equities far better than MNQ, one of the most liquid, continuously-quoted futures
   contracts in existence. Detecting "multiple POV algorithms feeding on each other" from MNQ's own OHLCV or
   MBO data, without any ability to attribute volume to specific institutional algorithms, would require
   inferring a multi-institution feedback loop from aggregate volume/price behavior alone — a much weaker,
   more circumstantial signal than the mechanism itself.
8. *Mechanism vs. pattern*: a real, named, well-reasoned mechanism — but one whose preconditions (multiple
   simultaneously active institutional POV algorithms, thin liquidity) fit MNQ's own actual liquidity profile
   poorly, and whose lack of a named opposite-side loser is itself a warning sign against this project's own
   0.6 discipline. **Recorded as a mechanism to explicitly not pursue for MNQ**, not because it isn't real, but
   because its evidentiary path from "real institutional phenomenon" to "detectable, tradable MNQ signal" is
   weak on both liquidity-fit and loser-identification grounds.

**Minimal impact algorithms**: route to ATSs/dark pools specifically to avoid displaying size and signalling
intent, trading off execution certainty for reduced footprint. Background/context — MNQ trades essentially all
of its volume on a single lit venue (CME Globex); the multi-venue dark-pool-routing dynamic this section
describes is an equities-market-structure phenomenon with no clear MNQ analogue, since there is no comparable
network of alternative futures venues fragmenting MNQ's own liquidity.

**Implementation Shortfall (IS)**: formalizes Perold's (1988) cost-vs-risk balance (already introduced via the
"trader's dilemma" in Chapter 1) into an actual optimal-execution-horizon calculation — trading faster when
timing-risk aversion is high relative to impact cost, slower otherwise. No new mechanism beyond what Chapter
1 already established; this section supplies the quantitative machinery behind that qualitative trade-off.

**Adaptive Shortfall (AS) — AIM vs. PIM, a genuinely interesting meta-point about what professional execution
algorithms themselves assume about market behavior**: AS extends IS by adapting the trading rate to *current*
market conditions (price/liquidity), not just a pre-computed static schedule. The book (citing Kissell,
Freyre-Sanders & Carrie 2005) names two opposing variants: **AIM (Aggressive-In-the-Money)** trades faster
when price moves favorably, on the assumption that a favorable move is transient and should be captured before
it reverts (a built-in mean-reversion assumption); **PIM (Passive-In-the-Money)** trades slower when price
moves favorably, on the assumption that a favorable move will continue and further gains should be allowed to
accrue before completing the order (a built-in trend-continuation assumption). This is not a mechanism
candidate in itself, but a useful, concrete fact about the population of other participants active in any
market: **a meaningful share of institutional execution flow is already built on one or the other of these two
opposing short-horizon assumptions, chosen by each institution/broker rather than derived from this project's
own evidence.** Worth remembering as context if this project ever investigates short-horizon mean-reversion vs.
momentum behavior in MNQ intraday data — some fraction of the very order flow being measured is itself
generated by algorithms already making that same bet, in one direction or the other, which is a subtle
version of the "reflexivity"/participant-composition consideration this project's own Hypothesis M and COT
research already grappled with from a different angle.

**Market-on-Close (MC) — directly relevant to this project's own already-logged, not-yet-tested
closing-auction-convergence candidate**: MC algorithms target the closing auction price, using a
calculated optimal start time. The book cites **Cushing & Madhavan (2001)**, stating explicitly that "prices
are more sensitive to order flows at the close" and documenting **price reversals after days with significant
auction imbalances** — i.e., a large closing-auction order imbalance predicts a same-direction close-price
distortion that partially reverses afterward. This is a second, independent literature citation (beyond
whatever originally motivated this project's own prior logging of a closing-auction candidate in
`MARKET_EDGE_MECHANISM_RESEARCH_MAP.md`/`MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V2.md`) for the same general
phenomenon. **This does not itself constitute new evidence for MNQ** — Cushing & Madhavan's finding is an
equities-market result (their paper concerns equities closing auctions, a mechanism tied to end-of-day
index-fund/benchmark rebalancing flow that has no direct MNQ analogue, since MNQ is a single continuously
traded futures contract with no comparable closing-auction imbalance-disclosure mechanism or associated
passive-rebalancing flow). Recorded here as reinforcing context for that already-logged candidate's economic
plausibility in equities, not as evidence this transfers to MNQ — the candidate's own prior evaluation (already
downgraded once a genuine competition-analysis lens was applied, per this project's research-map history)
stands unchanged.

**Price Inline (PI)**: an opportunistic, price-sensitive variant of impact-driven scheduling, reusing the
AIM/PIM adaptation logic. No new mechanism beyond what AS already introduced.

**Liquidity-driven algorithms**: aggregate displayed and estimated-hidden liquidity across fragmented venues
(ATSs, ECNs, lit exchanges), each with its own fee/latency/fill-probability profile, to route child orders to
wherever real liquidity is likeliest. Hidden liquidity is estimated indirectly, by reconciling executed trade
prints against the visible order book (a trade printing at a price/size the visible book cannot explain
implies a hidden/iceberg order absorbed it). "Pinging"/"sniping" — small IOC or fill-or-kill orders sent
specifically to probe for hidden liquidity — is named explicitly as a tactic built on this estimation
technique. **Context, not a new MNQ candidate**: this entire mechanism family is a direct consequence of
multi-venue equities-market fragmentation, which MNQ does not have (single primary venue, CME Globex); the
underlying *technique* (inferring hidden liquidity from trade-vs.-book reconciliation) is conceptually
adjacent to this project's own already-closed idea #4 (iceberg/refreshing-wall absorption, closed as
untestable due to rarity in the MNQ corpus) — this section does not change that closure, since the rarity
problem was about MNQ's own data, not about the estimation technique's validity in principle.

**Pair trading**: two named variants — **statistical arbitrage** (mean-reversion on a price spread or ratio
between two related assets, entered/exited via standard-deviation bands, e.g. 2-sigma) and **risk/merger
arbitrage** (a directional, event-driven bet on a specific corporate-action spread converging, e.g. an
announced-but-unclosed M&A deal). The book distinguishes spread-based (dollar-difference) vs. cash-balanced
ratio-based trade construction, and flags "legging risk" — executing one side of the pair without the other —
as the central practical execution problem, motivating linked/simultaneous order handling. **Not directly
applicable to this project's single-instrument MNQ scope** (0.12's accepted MNQ-only limitation), but the
mean-reversion-via-standard-deviation-band mechanic is conceptually the same tool this project's own
Hypothesis M used (2-sigma `barrier_vol` threshold) — recorded as a cross-check that this project's own
statistical-band convention matches standard industry practice, not a new finding.

**Multi-leg, Volatility-driven, and GWAP (§5.7)**: asset-class-specific algorithm variants for bonds, futures
spreads, and options — relative-value multi-leg structures (barbells, butterflies, condors), options
algorithms driven by implied volatility rather than raw price (since an option's fair value depends on
volatility, strike, and time-to-expiry, not price alone, per Black-Scholes), and GWAP (Gamma Weighted Average
Price, Larison 2008) as an options-specific benchmark alternative to VWAP that adjusts for the underlying
asset's own price movement via delta/gamma. **All explicitly out of scope for this project** — MNQ is a single
outright futures contract with no options-chain or multi-leg-spread dimension in this project's own research
scope (0.12). Read in full per the "do not skip chapters" instruction; recorded here only to document that
this material was read and deliberately assessed as non-applicable, not skipped.

**Chapter 5 Summary (§5.8)**: confirms the three-family taxonomy used throughout — impact-driven
(TWAP/VWAP/POV/minimal-impact), cost-driven (IS/AS/MC), opportunistic (Price Inline/Liquidity-driven/Pair
trading) — plus asset-class-specific extensions. No new content beyond what is already captured above.

---

## Chapter 6 — Transaction Costs (complete)

This chapter is primarily a **quantitative cost-accounting methodology**, not a mechanism-discovery source —
it formalizes vocabulary Chapters 1–2 already introduced loosely (delay cost, spread cost, market impact,
timing risk, opportunity cost) into precise, worked formulas, using a single running example (Example 6-1:
a 50,000-share buy order in asset XYZ, filled in three child orders across a rising-price day). No new
mechanism candidates surfaced. Recorded here as a methodological toolkit reference for this project's own
future cost-modeling work (relevant to RESEARCH_RULES.md §0.4's execution-honesty requirement), not as a hypothesis.

**The full transaction-cost decomposition (§6.5), precise enough to be directly useful if this project ever
formalizes its own cost accounting beyond the current commission+spread-crossing approximation**:
`Transaction Cost = Delay Cost + Commission/Fees + Spread Cost + Market Impact (Temporary + Permanent) +
Price Trend Cost + Timing Risk + Opportunity Cost`. Each has a precise formula in the book (delay cost =
order size × price move between decision and dispatch; spread cost = Σ(size × 0.5 × spread at execution);
market impact split into temporary [cost of demanding immediate liquidity, decays back] vs. permanent
[information content, persists] via the Kissell & Glantz (2003) estimation model; price trend cost and timing
risk both measured relative to an interpolated trend line; opportunity cost = unexecuted size × price move
to the final price). **Most relevant single fact for this project's own methodology**: this project's existing
cost-viability corrections (H16/Q28's commission-plus-fee levels, this session's spread-crossing addition to
idea #1-refined) map cleanly onto only two of these seven components (commission/fees, spread cost) — delay
cost, the temporary/permanent market-impact split, price trend cost, timing risk, and opportunity cost have
never been separately estimated for any MNQ mechanism this project has tested. This is not a flagged problem
(this project's mechanisms are typically single-contract, near-instantaneous-reaction designs where several of
these components are plausibly negligible — e.g., opportunity cost only matters for partially-filled large
orders, not this project's single-MNQ-contract sizing) but a more precise vocabulary for stating that
simplification explicitly, worth citing if a future report's cost-methodology section benefits from the
formal taxonomy rather than restating it informally.

**Cushing & Madhavan (2001) cited a second time, independently** in §6.4's discussion of post-trade
(closing-price) benchmarks: "the closing period is exactly when asset prices may be most sensitive to order
flow." Same citation already logged under Chapter 5's Market-on-Close notes above — repeated here only because
it recurs in a different context (benchmark selection rather than algorithm design), not as new evidence. The
already-stated caveat stands unchanged: this is an equities-market finding tied to closing-auction/index-
rebalancing mechanics with no direct MNQ analogue.

**Cross-market cost data (§6.6)**: reported average transaction costs by region/asset class (ITG, Elkins/
McSherry, Russell Investment Group data, 2007–2008) — U.S. large-cap equities cheapest (~54-85 bps all-in),
small-cap/emerging-market equities and less-liquid bonds/currencies far more expensive; costs approximately
doubled across most markets during the 2007–09 financial crisis. Pure reference data — no futures-specific
figures given, and no MNQ-relevant mechanism. Recorded only to confirm the section was read, not skipped.

---

## Chapter 7 — Optimal Trading Strategies (complete)

Completes Part II of the book. Primarily methodological, like Chapter 6 — it operationalizes the efficient
trading frontier (introduced §7.3) into an actual algorithm-selection framework, then closes Part II with a
crisis case study. No new mechanism candidates; two items worth recording as refinements to already-logged
context, plus one useful cross-reference for this project's own regime-reporting discipline.

**Benchmark choice shifts the efficient trading frontier itself (§7.3)**: a pre-trade benchmark (previous
close/opening price) versus post-trade (future close) versus arrival price each imply a different expected-
cost/risk shape for the *same* order, because each includes or excludes different cost components (delay
cost, permanent market impact) by construction. Confirms, quantitatively, why this project's own Hypothesis
tests' choice of benchmark/reference price (e.g. bar open vs. arrival vs. session close) is not a neutral
choice — a methodological point worth remembering for any future MNQ backtest design, not a new finding.

**Mapping algorithms onto the efficient trading frontier (§7.4) refines, with more precision, the Chapter 5
AIM/PIM finding already logged**: an AIM (aggressive-in-the-money) algorithm doesn't just "bet on reversion"
— it produces a **measurably skewed cost distribution**, asymmetric between favorable and unfavorable price
moves (lower expected cost when its bet is right, higher risk exposure when it's wrong), versus PIM's mirror-
image skew, versus a price-insensitive algorithm like POV's roughly symmetric distribution (Figures 7-11,
7-12, citing Kissell & Malamut 2005b's empirical study). **Restating the same context point already logged
under Chapter 5, now more precisely**: a meaningful share of institutional MNQ order flow is generated by
algorithms whose own directional cost/risk exposure is asymmetric by construction, not just by whichever
mean-reversion/trend assumption they encode — a subtlety worth remembering if this project ever examines
realized-return skew or asymmetry in short-horizon MNQ price behavior, though still not converted into a
hypothesis here.

**§7.5 (crossing/dark pools) and Table 7-2/7-3 (data requirements, asset-class applicability)**: confirmed
out-of-scope background for the same reason as Chapter 5's liquidity-driven section — MNQ's single-venue
structure has no multi-venue-fragmentation or dark-pool analogue. Read in full, not skipped.

**§7.6 (market conditions during the 2007–09 financial crisis) — a useful cross-reference, not new MNQ
evidence**: a real-world case study of how transaction-cost structure itself changed during acute market
stress (spreads nearly doubled, displayed order-book depth fell 37%, algorithm selection's value roughly
tripled from ~20 bps savings in calm markets to ~60 bps in the crisis, sales-trader/high-touch flow share rose
at the expense of DMA/dark-pool usage) — and an explicit statement that historical cost/volume models
"often do not act as a good indicator" during such regimes. **This corroborates, from an independent
professional-practice source, this project's own standing discipline (RESEARCH_RULES.md §0.8) of reporting performance
by regime rather than only in aggregate**, and specifically the choice to treat 2020's COVID crash and the
2025 March–April tariff-policy shock episode as named, structurally distinct regime windows — the book's own
2007–09 case study describes exactly the kind of liquidity/cost regime break this project's regime-aware
validation design is built to avoid being fooled by. Not a new finding; a confirmation that this project's
existing methodological choice matches recognized professional practice.

**§7.7–7.8 (decision tree, summary)**: synthesizes the chapter into a practitioner decision tree (urgency/
size/liquidity → algorithm family) — no new content beyond what's already captured above.

---

---

## Chapter 8 — Order Placement (§8.1–8.3, started — already the most mechanism-dense chapter since Ch.4)

Part III begins here, and the book's own framing is borne out immediately: this section is dense with
citations to actual empirical market-microstructure research (not just algorithm-design description), several
of which bear directly on this project's own already-flagged open questions and closed research.

**§8.2 Price formation — inventory-based, information-based, and order-book-data models of the bid-offer
spread**. Three model families, each attributing spread width to a different cause:
- *Inventory-based* (dealer's own position risk: wider spread when far from target inventory). Cites
  **Cushing & Madhavan (2001) for a FOURTH time across this reading** — this time specifically attributing
  their documented cost increase toward the close to market makers being unwilling to carry overnight
  inventory risk, pricing accordingly. Same standing caveat as every prior citation: an equities dealer-
  market finding, no direct MNQ analogue (MNQ's continuous, deep, single-venue futures market has no
  comparable overnight-inventory-averse specialist/dealer structure).
- *Information-based* (adverse selection: spread compensates for the risk of trading with better-informed
  counterparties). **Directly relevant to this project's own idea #8 finding (adverse-selection, already
  closed)**: cites Copeland & Galai (1983) modeling the spread as compensation for writing implicit options
  to informed traders, and — most concretely — **Wang, Zu & Kuo (2006)** on the Taiwan Stock Exchange finding
  the adverse-selection component of the spread is **largest at the open and smallest at lunchtime**,
  consistent with Nyholm (2002) and Hong & Wang (2000) on informed-trading probability being higher in the
  morning. **8-question treatment, since this is concrete and checkable**: (1) participant = informed
  traders vs. market makers/liquidity providers; (2) objective = informed traders profit from private
  information, market makers seek to avoid being adversely selected by them; (3) constraint = market makers
  cannot distinguish informed from uninformed order flow in real time, so must price protection into the
  spread as a population-level average; (4) resulting behavior = time-of-day-varying spread/adverse-selection
  cost, wider near the open; (5) winner/loser = informed traders win against market makers (and, by extension,
  uninformed traders who trade at the wider spread); (6) persistence = plausible — this is a structural
  information-asymmetry effect tied to overnight news accumulation resolving at the open, not an arbitrage-able
  inefficiency in the traditional sense; (7) MNQ-observability = **this project has already implicitly tested
  time-of-day effects** in its Phase 5 hypothesis program (several of the A–L hypotheses and this project's own
  session-time controls); this citation doesn't identify a new candidate but provides an academic mechanism
  citation for *why* open-session behavior might differ, if this project's own already-closed time-of-day
  findings are ever revisited under the reopening criteria; (8) mechanism vs. pattern = a genuine, well-cited
  mechanism, but one whose specific MNQ manifestation (if any) this project has already tested in various
  forms without success — **recorded as literature context for already-closed work, not a new candidate.**
- *Order-book-data models*: **Biais, Hillion & Spatt (1995)** on the Paris Bourse and **Ranaldo (2004)** on
  the Swiss Stock Exchange both found that traders place *more aggressively priced* orders when the
  order book is deep (same side) or thin (opposite side), and *less aggressively priced* orders as the spread
  widens; **Chan (2005)** found more aggressive order placement follows recent positive returns. This is
  **general confirmation, from independent equities-market studies, of the same order-book-depth-driven
  aggressiveness dynamic this project's own MBO queue-position research (idea #7, idea #14/H22) already
  operated on** — not new evidence for MNQ, but corroboration that the underlying behavioral premise (traders
  respond to visible depth/imbalance) is a well-documented cross-market phenomenon, for whatever weight that
  lends if this project's own MBO work is ever revisited.

**§8.3 Price discovery/order matching — directly resolves part of the standing CME pro-rata verification
item flagged since Chapter 2**: this section gives full worked mechanics for price/time priority (standard
equities-style), price/pro-rata priority (standard futures-style), and — critically — **explicitly names a
real CME product using a two-stage pro-rata-then-time mechanism: "the CME for its Eurodollar futures"** (round
down pro-rata allocations, assign zero to any order left with fewer than 2 units, then distribute the
remainder by time priority). **This is a genuinely new, concrete, checkable fact, not just a repeated general
claim**: CME implements pro-rata matching for at least one of its major futures products. **This still does
NOT resolve the standing question of whether MNQ/NQ specifically use price/time or price/pro-rata** — Eurodollar
futures (an interest-rate product) and MNQ (an equity-index product) can and do use different matching rules
on the same exchange, and the book does not state MNQ's/NQ's own rule. The verification item (checking CME's
actual MNQ rulebook) remains open and unresolved, but is now backed by a specific worked example of what
CME-style pro-rata matching would concretely mean for MNQ's queue mechanics, if it turns out to apply. Also
covered: mid-point matching (crossing-venue mechanic, no MNQ analogue — single-venue, no external reference
price to peg to), the NYSE-historical Priority/Parity/Yielding mechanism (of historical interest only, since
NYSE itself has since moved away from it), and call-auction crossing mechanics (executable-volume/order-
surplus/market-pressure price-selection algorithm) — background for the already-logged, already-downgraded
closing-auction candidate, not new evidence for it.

## Chapter 8 — §8.4 (Order placement decisions, complete)

This is the densest single section of the book so far — an extensive survey of empirical market-
microstructure research (dozens of distinct studies, mostly equities, some FX/bonds) on how traders actually
adjust order type, price, and size in response to market conditions. Covered: signalling risk and venue
choice (dark pool concerns — gaming, front-running, toxic order flow, all equities-market-fragmentation
issues with no MNQ analogue); order choice/visibility (a spectrum from limit → discretionary → iceberg →
fully hidden, plus a formal 6-category order-aggressiveness classification scheme, Biais/Hillion/Spatt 1995's
Table 8-2 — a useful methodological taxonomy, not a mechanism); and a full "market factors affecting order
placement" survey organized by liquidity-based (spread, order-book depth/imbalance, trade flow), price-based
(volatility, momentum, tick-size), and time-based (time of day, serial correlation of order arrivals) factors.

**Most important new nuance — the order-book-depth-driven aggressiveness literature (already logged under
§8.2/§8.3) comes with an explicit caveat directly bearing on the standing CME pro-rata question**: the book
states that traders becoming more aggressive when their own side of the book is deep and less aggressive when
the opposite side is deep "is not that surprising for execution venues that enforce strict price/time
priority trade matching... this is **less of an issue for venues based on price/pro-rata based trade
matching**." **This means the entire depth-driven-aggressiveness literature this project has been treating as
general corroboration for its closed MBO queue-position work (idea #7, #14/H22) is explicitly conditioned on
price/TIME priority** — if MNQ turns out to use (full or partial) pro-rata matching, as CME does for
Eurodollar futures (per §8.3), this specific behavioral mechanism would be expected to be *weaker or absent*
for MNQ, not just "possibly different." This sharpens, rather than just repeats, the standing CME-rulebook
verification item: it is no longer just a question of matching-priority mechanics in the abstract, but
directly determines whether this specific, cross-market-validated order-placement regularity should even be
expected to hold for MNQ at all. Still not independently resolved — the actual CME rule for MNQ/NQ remains
unchecked — but now a sharper, more consequential question than when first flagged in Chapter 2.

**Serial correlation of order arrivals — a concrete, cross-market-validated regularity, given the full
8-question treatment since it is specific and checkable**: multiple independent studies (Biais/Hillion/Spatt
1995 Paris Bourse; Ellul et al. 2003 NYSE; Danielsson & Payne 2002, notably for **FX**, not just equities)
found positive serial correlation in order-arrival direction — a buy order is more likely to be followed by
another buy than chance would predict. Yeo (2008) attributes over two-thirds of this to order-splitting
strategies and price undercutting (i.e., large orders being worked as sequences of same-side child orders) —
not an independent, exploitable signal, but largely an artifact of execution-algorithm mechanics already
covered in Chapters 5–7.
1. *Participant*: institutions splitting a large order into a sequence of same-side child orders (the very
   algorithms this book has spent five chapters describing).
2. *Objective*: minimize market impact/signalling risk by disguising a large parent order as a stream of
   smaller, seemingly independent ones.
3. *Constraint*: the order still has to be filled eventually, so the child orders cannot be made statistically
   indistinguishable from independent arrivals without abandoning the parent order's own schedule.
4. *Resulting behavior*: same-side order clustering, observable in the aggregate order-flow data.
5. *Winner/loser*: **not a clean winner/loser relationship at all** — this is a byproduct of legitimate
   execution mechanics, not an exploitable inefficiency with a named counterparty on the losing side, failing
   RESEARCH_RULES.md 0.6 immediately.
6. *Persistence*: trivially persists as long as institutions split large orders, which is definitionally
   permanent (0.6's competition-erosion question doesn't really apply — there's no "edge" to be competed away).
7. *MNQ-observability*: this project's own MBO data could technically measure same-side order-arrival serial
   correlation, but per Yeo's own attribution, detecting it would mostly just be re-discovering that
   institutions use execution algorithms — not information this project doesn't already have from first
   principles.
8. *Mechanism vs. pattern*: explicitly **neither** — this is a structural artifact of how large orders are
   worked, not a mechanism with a counterparty to trade against. **Recorded as a concrete example of the
   "not everything documented in the literature is a candidate" discipline** — some empirical microstructure
   regularities are simply descriptions of already-understood execution mechanics, not new edges.

**A useful retrospective insight for this project's own already-closed idea #4 (iceberg/refreshing-wall
absorption, closed as untestable due to rarity in the MNQ corpus)**: this chapter's hidden-order literature
consistently finds hidden/iceberg order usage driven by *signalling risk* — and signalling risk is explicitly
stated (§8.4's opening) to depend on both order size *and the asset's liquidity*, being much less severe for
liquid assets with deep order books. Since MNQ is an exceptionally liquid, continuously-quoted, single-venue
futures contract, this literature's own logic predicts hidden-order usage should be comparatively rare on
MNQ relative to the illiquid single-name equities most of these studies examine (Bongiovanni/Borkovec/Sinclair
2006 found icebergs concentrated in small/mid-cap names; Bessembinder/Panayides/Venkataraman 2008 found the
same for Euronext's least-liquid stocks). **This provides a plausible, literature-grounded explanation for
why idea #4 found icebergs rare in the MNQ corpus** — not a reason to reopen it (the closure was an empirical
finding about the actual corpus, not a theoretical guess), but a satisfying, independently-sourced confirmation
that the original closure's premise (icebergs are rare on MNQ) is consistent with what the broader literature
would predict for an asset with MNQ's liquidity profile.

**Everything else in §8.4 (time-of-day liquidity patterns, volatility/momentum effects on order aggressiveness,
tick-size effects, hidden-liquidity prevalence by market-cap/asset-class) is standard, well-documented
microstructure regularity, mostly equities-specific, and consistent with — not contradicting — what this
project's own already-closed time-of-day and volatility-conditioned research has implicitly assumed.**
Recorded as read in full, not converted into new candidates.

---

## Chapter 8 — §8.5–8.7 (complete; Chapter 8 now fully done)

**§8.5 (Dealing with hidden liquidity)**: covers spotting hidden/iceberg liquidity by reconciling trade
prints against visible order-book changes (worked examples of inferring an iceberg's existence and remaining
size from discrepancies between reported trade volume and the visible book's own depletion), and estimating
hidden-liquidity probability/size via regression models conditioned on market conditions (spread, volatility,
time of day) — Bongiovanni, Borkovec & Sinclair's (2006) NYSE Arca study is the detailed worked example.
**This is the exact detection methodology this project's own closed idea #4 (iceberg/refreshing-wall
absorption) would have needed to apply** — recorded as a useful methodological cross-check (this project's
approach was directionally the same as the professional literature's own technique) rather than a reason to
revisit the closure, whose actual finding (icebergs too rare in the MNQ corpus to test) is a fact about the
data, not the method. Also notes empirical iceberg display-size conventions (a strong preference for 10% of
parent order size on XETRA per Esser & Mönch 2007; 17% median on Euronext) — pure reference data.

**§8.6 (Estimating execution probability) — a genuinely useful methodological tool for this project's own
future execution-method research, flagged for that purpose specifically**: Lo, MacKinlay & Zhang (2002)
modeled limit-order fill probability using **survival analysis** — treating an order's "lifetime" (time until
fill or cancellation) as the object of statistical study, conditioned on limit price, order size, and market
conditions, producing a survival-probability curve rather than a single point estimate. ITG's own commercial
limit-order model (ITG 2003) extends this into a full probability-of-execution surface across price and time.
**Directly relevant to RESEARCH_RULES.md §0.4's requirement that any execution-method research honestly model fill
probability/uncertainty, not assume it away** — survival analysis is a specific, established statistical
technique this project does not currently use anywhere in its own execution-modeling work, and is exactly
the kind of tool that could formalize the "best-case/worst-case bracket on the fill price" §0.4 already calls
for informally. **Recorded as a candidate methodological tool for a future Phase 7 (execution-method
research) session, not a mechanism and not an immediate action item** — this project's Phase 5 program is
currently closed and no execution-method research is active, so this is filed for whenever that phase is
next opened, per the owner's own instruction not to convert every book concept into present action.

**§8.7 (Summary)**: closes Chapter 8 with a recap — no new content beyond what's captured above. **Chapter 8
(Order placement) is now fully complete** — confirmed as the single most mechanism-relevant chapter of the
book so far, on par with or exceeding Chapter 4.

---

## Chapter 9 — Execution Tactics (started)

Reading has begun (§9.1 Introduction, §9.2 Designing execution tactics — the impact-driven tactics "slicing"
and "hiding" in full, price/risk-driven tactics started with "layering") but the chapter is not yet complete.
**Framing**: execution tactics are "micro-algorithms" operating within a trading algorithm's own schedule —
e.g., a VWAP algorithm's 15-minute volume bucket gets handed to an execution tactic that decides the actual
order-by-order mechanics for that short window. A three-way classification mirrors Chapter 5's algorithm
taxonomy: impact-driven (slicing, hiding), price/risk-driven (layering, pegging), and opportunistic/liquidity-
driven (seeking, sniping, routing, pairing) — Table 9-1.

**One useful mechanical detail, directly clarifying something this project's own MBO order-book work has
implicitly had to reason about**: the book draws an explicit distinction between *order slicing* (a purely
implementation-level tactic — repeatedly sending new independent child orders, each starting fresh at the
back of the queue) and *native iceberg orders* (where the hidden reserve retains queue priority and can cross
immediately upon the visible peak's depletion, without waiting for an external fill confirmation round-trip).
A worked example (Figure 9-3) shows synthetic-iceberg order slicing can lose crossing opportunities that a
native iceberg would have captured, purely due to the confirmation-latency gap. **This sharpens, with a
concrete mechanical reason, the already-logged Chapter 4 note about iceberg queue-priority mechanics** (the
observation that a later, larger iceberg can out-fill an earlier, smaller one) — worth remembering as more
precise vocabulary if this project's MBO iceberg-detection tooling is ever revisited, not a new candidate.

## Chapter 9 — §9.2 (rest) through §9.4 (complete; Chapter 9 now fully done)

**§9.2 remainder — layering, pegging, catching**: Layering (maintaining several standing limit orders spread
across price levels, to preserve queue-position time priority as the market moves) comes with **a fourth,
independent reinforcement of the standing CME pro-rata question**, this time stated as an explicit rule
rather than an aside: *"if priority is given in terms of price and time then it is important for orders to
maintain their position in the queue. Thus, tactics such as layering become more valuable. Conversely, if the
secondary priority is assigned on a pro-rata basis, such as for many futures markets, then it is important to
have orders with sufficient size at that price level."* Two footnotes in this same section make the same
point even more explicitly: reducing an order's size "would have more effect in a venue using price/pro-rata
order matching," while a separate observation ("filling gaps reduces expected market impact") is noted to
hold "regardless of whether the venue uses price/time priority or price/pro-rata." **This is not new
information beyond what §8.3/§8.4 already established, but it is now a recurring, load-bearing design
consideration across multiple independent parts of the book** — the CME-rulebook check for MNQ isn't a
one-off curiosity at this point; it would materially change which execution-tactic literature in this entire
book (layering vs. size-based participation) actually applies to MNQ. Pegging and catching (a directional
"price latch," essentially a dynamically-adjusting trailing-stop mechanic) are standard implementation
patterns with no new mechanism content — recorded as read, not flagged further.

**§9.2 opportunistic/liquidity-driven tactics — seeking, sniping, routing, pairing**: mechanical detail on
how to actually implement the hidden-liquidity-probing (§8.5) and multi-venue-routing (Chapter 5) concepts
already logged — IOC/FOK order mechanics for probing without leaving a footprint, aggregated-order-book-based
routing decisions, and contingent/pegged order pairs for pair trading (still out of scope for MNQ's single-
instrument focus, per the standing 0.12 limitation). No new mechanism content.

**§9.3 (Algorithm selection) — one genuinely useful, MNQ-relevant empirical data point, not a mechanism**:
Table 9-3 (average spreads) lists **"S&P 500 E-mini futures, CME, ~2 bps"** and Table 9-4 (average trade
sizes) lists **"Index futures, CME, 3 [contracts]"** as the average trade size — both citing real, sourced
data (WFE 2008; Fleming & Mizrach 2008 for context). The book also cites **Burghardt (2006, for the FIA)**
finding that **the single most common trade size for E-mini S&P 500 futures was exactly one contract/lot**.
**This is useful, concrete real-world context for this project's own $400-account, single-MNQ-contract
framework (RESEARCH_RULES.md §0.1)**: it confirms that trading in single-contract size on an E-mini-family futures
product is not an unusual, small-account-forced compromise — it is empirically the single most common trade
size for institutional and retail participants alike on the (much larger, non-micro) E-mini itself. Recorded
as reassuring context for this project's own capital-constrained sizing, not a new finding or a change to any
existing conclusion — this project's affordability constraints were derived independently from first
principles (§0.1's own math) and remain unchanged either way.

**§9.4 (Summary)**: recaps the tactic taxonomy — no new content. **Chapter 9 (Execution tactics) is now fully
complete.**

---

## Chapter 10 — Enhancing Trading Strategies (§10.1–10.2, started)

**§10.1 (Introduction)**: frames the chapter around short-term forecasting (price, volume, volatility) and
predictable/unpredictable event handling as ways to make otherwise-reactive algorithms more proactive. No
new mechanism content itself — sets up §10.2.

**§10.2 (Forecasting market conditions) — the most mechanism-dense material since Chapter 8, and the one
section of this chapter warranting the full 8-question treatment.** This section surveys a substantial,
cross-market-validated empirical literature on **short-term price prediction from order-book/trade
imbalance**:
- Yang (2005, ASX): trade imbalance and best-bid/offer-size imbalance both positively predict very-short-term
  price direction (more buy-side trades / larger bid size → price more likely to rise).
- Maslov & Mills (2001, NASDAQ): tracked price impact around large best-bid/best-offer size imbalances,
  finding an approximately linear relationship between imbalance and price change over horizons of **under a
  minute** (their own Figure 10-2 plots impact decaying within ~40 seconds), with the effect stronger for
  lower-volume names.
- Cao, Hansch & Wang (2008, ASX) and Hellström & Simonsen (2006, Stockholm): both find a **weighted-price-
  vs-mid-price order-book-imbalance measure** (a specific, well-defined formula, given in full in the book —
  Σ(quantity × price) across order-book levels) predicts subsequent short-term returns, with relationships
  again "quite short lived, often less than a minute."
- Farmer et al. (2004, LSE): large price changes are mostly explained not by order size sweeping the book,
  but by **gaps in the order book beyond the best price** — ~85% of price-moving market orders matched only
  the size available at the best price, meaning the move came from the *next* order-book level being
  significantly away, not from walking through size.

**8-question treatment, since this is the most concrete, quantifiable, cross-market-validated body of
literature encountered since Chapter 8's adverse-selection findings**:
1. *Participant*: any trader capable of observing and reacting to order-book imbalance faster than the
   imbalance itself resolves — in practice, this is the domain of the fastest, most technologically-
   sophisticated participants (this project's own v14.0-era finding about co-located, speed-dominated queue
   competition, per Chapter 1's notes).
2. *Objective*: capture the short-term price drift implied by observed order-flow imbalance before it fully
   resolves into the quoted price.
3. *Constraint*: the entire effect operates on a **sub-minute, often sub-30-second horizon** — every cited
   study's own stated timescale, not an approximation.
4. *Resulting behavior*: a measurable, positive, roughly linear relationship between order-book/trade
   imbalance and near-term price drift, replicated across ASX, NASDAQ, Stockholm, and LSE.
5. *Winner/loser*: participants who observe and react to the imbalance fastest win; slower participants
   trading into the resolving imbalance (i.e., providing liquidity or trading passively against the flow) are
   adversely selected.
6. *Persistence*: **explicitly NOT expected to persist for a slow participant** — the mechanism is, by the
   literature's own description, a race to react to publicly observable information (the order book itself)
   before it resolves. This is structurally the same "queue-position/speed competition" mechanism this
   project's v14.0 cycle already found decisive negative evidence against for MNQ specifically (adverse
   selection on passive fills, no mechanism clearing costs at retail scale).
7. *MNQ-observability*: this project's own MBO data could, in principle, measure this exact effect for MNQ —
   but per `MBO_HYPOTHESIS_COMPLETE_AUDIT.md`'s own standing conclusion (referenced in this project's memory,
   not re-derived here), the entire MBO hypothesis program is already exhaustively closed, with **execution/
   cost realism, not signal absence, as the demonstrated bottleneck** — i.e., this project's own prior research
   is already consistent with "short-horizon order-flow-imbalance signals may exist but do not survive
   realistic execution/cost accounting at retail scale," which is exactly what this literature's own horizon
   (under a minute, requiring the fastest possible reaction) would predict.
8. *Mechanism vs. pattern*: a genuine, well-evidenced mechanism — but **one whose own defining characteristic
   (sub-minute resolution, requiring the fastest reaction) is precisely the property this project's v14.0
   cycle already found MNQ's queue-position competition to be structurally hard to win at retail scale.**
   **Explicitly not treated as a new candidate or grounds to reopen MBO work**: this is confirmatory
   literature for an already-reached conclusion, not new evidence, a new mechanism, a new dataset, or a new
   methodology — none of the four reopening conditions from `PHASE5_PROGRAM_CLOSING_REPORT.md` §8 are met.
   Recorded specifically as an example of literature that *initially looks like* a promising new candidate
   but, on proper application of this project's own reopening discipline, is not one.

**Volume forecasting, liquidity forecasting, and volatility forecasting (rest of §10.2)**: standard
quantitative-finance forecasting methodology — U-shaped intraday volume profiles (already well-known and
consistent with this project's own implicit assumptions), day-of-week and seasonal volume effects (summer
lull, Monday effect — literature review only, not new for MNQ), volume decomposition into market/idiosyncratic
components via PCA (a specific technique, methodologically interesting but not previously used by this
project and not flagged as needed), and a thorough survey of volatility forecasting techniques (historical/
moving-average, AR/ARMA, the ARCH/GARCH family, and implied volatility from options prices, including the
VIX's construction and the "volatility smile/skew" phenomenon). **None of this is a new mechanism candidate**
— it is standard forecasting methodology that could in principle improve this project's own feature
engineering (e.g., a GARCH-family volatility estimate as a candidate feature, or explicit day-of-week/
seasonal adjustment), but converting a general statistical technique into a specific MNQ feature/hypothesis
is exactly the kind of premature conversion this reading phase's own standing instruction prohibits. Recorded
as available methodological vocabulary, not adopted.

## Chapter 10 — §10.3–10.4 (predictable events complete; unpredictable events started)

**§10.3 (Estimating transaction costs)**: presents two competing market-impact estimation models in full
mathematical detail — Almgren et al.'s (2005) trade-level power-law model (permanent/temporary impact as
power functions of trade rate, fitted via Gauss-Newton optimization to a large Citigroup institutional
dataset, yielding "universal" coefficients the authors themselves caution are U.S.-equities-specific and
require recalibration elsewhere) and Kissell & Glantz's (2003) top-down cost-allocation model (allocating
aggregate market impact to specific trading periods via imbalance share, empirically finding **95% of impact
is temporary, only 5% permanent** — i.e., most impact cost reflects the price of demanding immediacy, not
information content). **Purely methodological — no new mechanism.** Both models are explicitly relevant only
if this project ever needs a calibrated market-impact cost model for OHLCV backtesting (per RESEARCH_RULES.md §0.4's
honesty requirement), and both authors' own caution that recalibration is required per-market means neither
is directly usable for MNQ without independent fitting — filed as candidate tools alongside §8.6's
survival-analysis model, not adopted.

**§10.4 (Handling special events) — predictable events, complete.** Four categories, each with detailed
empirical citations:
- **New bond issues** ("on-the-run"/"off-the-run" liquidity premium) — no MNQ analogue (MNQ has no
  issuance cycle).
- **Futures contract expiration/roll** (Kawaller, Koch & Peterson 2001; Schwartz, Van Ness & Van Ness 2004,
  specifically for **CME S&P 500 futures** — an E-mini-family product closely analogous to MNQ/NQ): a
  well-documented, sharp volume/open-interest handoff pattern around the roll (a ~98-days-to-expiry surge as
  the new lead contract gains volume, an ~8-days-to-expiry cutover as the old lead's volume collapses,
  combined volume rising ~30% during the crossover window), plus the finding that the lead contract carries
  **consistently lower volatility than the next-out contract**. **This is directly relevant background for
  this project's own front-month-resolution infrastructure** (`engine/instruments.py`'s already-implemented
  non-lookahead roll logic, and the Phase 2 OHLCV roll audit) — not a new mechanism, but empirical confirmation
  from an E-mini-family product that the roll window is a real, structurally distinct liquidity/volatility
  regime, worth remembering if this project's own roll-adjustment methodology (`engine/features/
  roll_adjustment.py`) is ever revisited or its assumptions questioned.
- **Witching days** (triple/quadruple witching — index futures, index options, and equity options expiring
  simultaneously, arbitrageurs closing cash positions against derivative settlement prices, causing volume
  spikes up to ~10x normal and short-lived volatility spikes of 28-64bps, both dissipating by ~10am):
  **considered against this project's already-logged, already-downgraded closing-auction-convergence
  candidate, and explicitly not elevated by it.** Witching days are a more extreme, better-documented, and
  more heavily-arbitraged instance of the same general "settlement-price-targeting order flow" family — the
  book's own description of arbitrageurs' role (explicitly systematic, well-capitalized, targeting the
  settlement price by design) reinforces exactly the professionally-arbitraged character that led this
  project's own research-map exercises to downgrade the closing-auction candidate in the first place, not a
  reason to reconsider that downgrade. Recorded as reinforcing citation, not new evidence.
- **Index rebalancing** (S&P 500 additions/deletions — Chen, Noronha & Singal 2006; also FTSE-100, Russell
  3000): a well-known, asymmetric price-pressure effect (permanent abnormal returns for additions, partial
  reversal for deletions), heavily front-run by options-market participants (Qi & Sui 2007 found options
  prices moving up to 10 days before the public announcement) and arbitrageurs. **Assessed and explicitly
  rejected as an MNQ candidate on a "wrong level of analysis" basis, not run through the full 8-question
  framework since the mismatch is structural, not a close call**: this is a *single-stock*-level effect (an
  individual company's inclusion/exclusion from an index), and Nasdaq-100 reconstitution changes are a small
  number of single-name additions/deletions, not a basket-level demand shift — the effect these studies
  document would appear in the *affected individual equities*, not in aggregate NQ/MNQ index-futures pricing,
  since the index level itself is a weighted composite that nets out idiosyncratic single-name flows rather
  than transmitting them. Recorded as read and considered, not a candidate.

**Unpredictable events (§10.4, started)**: trading halts, price limits, and volatility auctions as market-
level circuit-breaker mechanisms — introduced but not yet detailed; continues in the next reading session.

## Chapter 10 — §10.4 (unpredictable events) through §10.5 (complete; Chapter 10 now fully done)

**Unpredictable events, completed**: trading halts (news-driven vs. order-imbalance-driven; NYSE data from
Corwin & Lipson 2000 found the reopening call-auction price after a halt is "a good predictor of future
prices" — a real, quantified microstructure fact, but about halt-reopening mechanics specifically, not a
generalizable MNQ mechanism, and NYSE-style individual-stock halts have no direct MNQ analogue), price
limits (static/dynamic bands restricting tradeable price ranges — **CME index futures do use analogous
price-limit/circuit-breaker mechanisms, per general market-structure knowledge, though this book doesn't
name MNQ/CME's specific implementation here** — background worth remembering if this project's corpus audit
ever needs to account for circuit-breaker-affected sessions, not a new candidate), volatility auctions
(temporary call-auction periods, found effective at the Spanish exchange per Abad & Pascual 2007), and
corporate announcements (dividend/earnings-announcement liquidity effects — single-stock-specific, no MNQ
analogue since MNQ is an index future with no discrete corporate-announcement calendar of its own).

**§10.5 (Summary)**: recaps the chapter — no new content. **Chapter 10 (Enhancing trading strategies) is now
fully complete.**

---

## Chapter 11 — Infrastructure Requirements (§11.1–11.2, started)

**This chapter is explicitly engineering/plumbing reference material, not market-mechanism content** —
covered so far: OMS vs. EMS platform functionality (Table 11-1), order-entry screen design and validation
("fat-finger" checks), the FIXatdl XML schema for defining algorithm parameter screens, and a detailed
walkthrough of the FIX protocol itself (tag=value message format, FIXML's more readable XML variant, RFQ/RFS
mechanics for quote-driven markets, and FIX's TimeInForce/OrdType tag vocabulary for order types and
conditions). Read in full per the "do not skip chapters" instruction, but — consistent with this reading
phase's own standing discipline of not converting every book concept into present action — **none of this is
treated as a mechanism candidate or an infrastructure decision for this project**, since this project has no
live-trading infrastructure yet (Stage 2/3 of RESEARCH_RULES.md §0.14 remain future work, contingent on a validated
strategy that doesn't yet exist). Recorded as available reference vocabulary (FIX is the de-facto standard
messaging protocol this project would eventually need to understand if it ever reaches live/paper execution)
rather than acted upon now.

## Chapter 11 — §11.2 (rest) through §11.5 (complete; Chapter 11, and all of Part III, now fully done)

Remaining content confirmed the same assessment as the chapter's opening: **pure engineering/infrastructure
material, no market-mechanism content.** Covered: order transmission mechanics (FIX gateway/session
management, sequence numbers, heartbeats); algorithmic-trading-specific infrastructure (speed/latency —
including the same cross-location latency table already seen in Chapter 9's §9.3 for a different purpose;
message-capacity trends, citing real 2009 data of OPRA options-feed rates exceeding 1.2 million messages/
second; reliability/resilience/scalability requirements); a worked object-oriented design for an algorithmic
trading platform (trading-algorithm, market-data, order, and destination classes; event-driven programming
with concrete Java-style code examples for order-fill and market-data event handlers); testing methodology
(unit-testing individual trading rules via historical data replay, back-testing for overall strategy
performance, and the explicit caution that **market impact/signalling risk make backtesting fundamentally
harder to get right than simple close-price replay, since a strategy's own orders change the market it's
being tested against** — directly consistent with, not new beyond, this project's own already-internalized
execution-honesty discipline per RESEARCH_RULES.md §0.4); and finally clearing/settlement and regulatory-compliance
considerations (fat-finger sanity checks on price/size/value, trading-session/halt awareness, audit trails).

**One conceptual point worth flagging as consistent reinforcement, not new information**: the book's own
back-testing caution — that a strategy's own market impact makes naive historical replay potentially
misleading, requiring some form of market-reaction simulation to be trustworthy — is exactly the same
concern this project's own OHLCV-fill-approximation honesty requirement (§0.4) was designed to address for
bar-level backtesting specifically. Useful as an independent confirmation that this project's own standing
concern is a recognized, general problem in the field, not something this project invented or is over-
worrying about.

**§11.5 (Summary)**: recaps the chapter — no new content. **Chapter 11 (Infrastructure requirements) is now
fully complete, which also completes Part III (Implementing trading strategies, Chapters 8–11) in its
entirety.**

---

## Chapter 12 — Portfolios (complete)

**Confirmed, as anticipated, entirely out of scope for this project's MNQ-only, single-instrument research**
(RESEARCH_RULES.md §0.12's accepted limitation) — read in full per the "do not skip chapters" instruction, with the
same treatment already given to Chapter 5's options/multi-leg material. Content: portfolio risk theory
(Markowitz 1952's non-linear portfolio-volatility formula, covariance matrices, diversification, the
Markowitz efficient frontier for risk/return trade-offs), portfolio risk decomposition (systematic/market vs.
non-systematic/specific risk, single- and multi-factor models citing Fama & French 1993, risk measures —
beta, tracking error, marginal contribution to risk/MCR), portfolio-level transaction cost extensions
(additive market impact, portfolio timing risk), additional portfolio trading goals (cash balancing, beta/
market neutrality, sector/country/category neutrality, minimizing tracking error), and portfolio-aware
trading algorithm design (the "one size fits all" problem, extending single-asset algorithms with a shared
portfolio risk model, and the "algorithm of algorithms" approach coordinating individual per-asset algorithms
via MCR-driven participation-rate adjustments). **No mechanism content, no candidates** — every technique in
this chapter is fundamentally about multi-asset covariance/diversification, which has no meaning for a
single-instrument mandate. Recorded as read and deliberately assessed as non-applicable, consistent with how
Chapter 5's out-of-scope material was handled.

## Chapter 13 — Multi-asset Trading (§13.1–13.6, started)

**Confirmed, as anticipated, structurally out of scope for this project's single-instrument MNQ mandate**
(RESEARCH_RULES.md §0.12) — every strategy type in this chapter is defined by simultaneously trading two or more
distinct instruments (a future and its cash index/ETF, a stock and its options, a bond and an interest-rate
future). Covered so far: utility strategies (FX cash trades, short-covering — no MNQ analogue), structured
products (principal-protected notes — no MNQ analogue), hedging strategies (market-risk hedging with index
futures, interest-rate hedging with bond futures/duration/DVO1, and options Greeks hedging — delta/gamma —
all requiring a second instrument alongside MNQ), and arbitrage strategies (ADR/cross-listing arbitrage,
basis trading, index arbitrage with a detailed CME S&P 500 worked example, ETF index arbitrage, and options
put-call-parity arbitrage) through the start of "reversal" strategies.

**One section worth recording as valuable background context, explicitly not a mechanism candidate**: the
**basis trading / index arbitrage** section explains, in precise quantitative terms (the cost-of-carry model,
`F = S + C`, converging to zero at expiration — Figure 13-3), exactly *why* an index future like MNQ/NQ
cannot drift far from its underlying cash index: professional arbitrageurs continuously monitor the basis
(futures price minus fair value derived from the cash index, funding rate, and expected dividends) and trade
cash-and-carry or reverse-cash-and-carry positions whenever it deviates, keeping mispricing small and
short-lived. Sofianos (1990, NYSE) found over 70% of such arbitrage positions are closed within days of the
original mispricing appearing, not held to expiration. **This directly reinforces, with a specific
quantitative mechanism now named, the "professionally arbitraged, thin-margin, fast" pattern this reading has
already encountered repeatedly** (witching days, closing-auction imbalances, order-book-imbalance price
prediction) — MNQ's own price is not free-floating relative to the Nasdaq-100; it is continuously held in
line by well-capitalized, fast arbitrage capital executing exactly this basis trade. **Not a candidate itself**
(it requires trading the cash index/ETF alongside MNQ, structurally out of this project's single-instrument
scope), but useful, concrete confirmation of *why* simple MNQ-vs-index mispricing patterns are unlikely to be
discoverable or exploitable at this project's scale — the arbitrage capital enforcing convergence is exactly
the kind of fast, well-resourced participant this project's own v14.0 cycle already found structurally
difficult to compete against. Also noted, as a minor institutional-detail fact: CME index futures settle
against a **Special Opening Quotation (SOQ)**, not the raw index open, specifically to give arbitrageurs a
coordinated liquidation point — worth remembering as a fact to verify if this project's own roll/expiration
handling for MNQ/NQ is ever scrutinized at the settlement-mechanism level, not something acted on now.

## Chapter 13 — §13.6 (rest) through §13.8 (complete; Chapter 13 now fully done)

Remaining content (reversal option-arbitrage strategies, Put-Call-Futures/P-C-F parity arbitrage, dividend
arbitrage, and §13.7's "adapting algorithms for multi-asset trading" — liquidity/latency/transparency/
consistency/dependency considerations) confirmed the same out-of-scope assessment throughout — every
technique still requires trading two or more instruments simultaneously.

**One fact worth a brief note, not elevated further**: §13.7's "Dependency" subsection states plainly that
microstructure research has studied "whether the futures markets lead or lag the markets for their underlying
assets," calling inter-market lead-lag relationships "an important source of information for short-term
predictions." This is a well-known literature (index futures are generally found to lead the cash index,
since futures are cheaper/faster to trade) that would, in principle, mean MNQ's own price moves carry
information about the impending direction of the actual Nasdaq-100 cash market. **Still not a candidate for
this project** — exploiting a lead-lag relationship requires trading both legs (MNQ and the cash index/ETF),
structurally outside the single-instrument scope — but worth remembering as a reason MNQ's own price action
might be seen as "informationally leading" rather than purely reactive, a framing this project hasn't
explicitly used elsewhere. **§13.8 (Summary)**: recaps the chapter — no new content. **Chapter 13 (Multi-asset
trading) is now fully complete.**

---

## Chapter 14 — News (§14.1–14.3, started)

**A structurally different chapter from 12–13: news/information content applies to single-instrument trading
too, so this one needs to be read for genuine mechanism potential, not assumed out of scope in advance.**

**§14.1 (Introduction)**: frames news-driven trading as a hard computational problem (unstructured text,
requiring NLP/AI to interpret reliably) but a potentially significant edge source. No mechanism content yet.

**§14.2 (Types of news)**: a three-way taxonomy — global/regional (hardest to interpret systematically),
macroeconomic (detailed table of major scheduled U.S. announcements: GDP, employment/NFP, CPI/PPI, FOMC rate
decisions, retail sales, housing data, etc., each with known release frequency and time), and corporate
(company reports plus unscheduled events — M&A, bankruptcies, management changes, analyst actions).
**Directly relevant background for this project's own MNQ research**: macroeconomic announcements are
**regularly scheduled, publicly known in advance** (release calendars are public), and Table 14-2 gives the
exact release times for major U.S. indicators (most at 8:30 or 10:00 ET) — this is a real, checkable, single-
instrument-compatible source of *scheduled* volatility/volume events, structurally different from the
multi-instrument arbitrage strategies just covered in Chapter 13. **Not yet a candidate** — the book hasn't
yet described *how* markets react to these announcements in a way this project could operationalize, and
this project's own Phase 5 program has not, to this point, explicitly tested scheduled-macro-announcement
volatility windows as a distinct mechanism class (as opposed to generic time-of-day controls). Flagged for
continued attention as this chapter progresses, not converted into a hypothesis yet.

**§14.3 (The changing face of news)**: covers the digitization of news delivery (screen-scraping →
categorized headlines → fully elementized XML feeds — e.g., Dow Jones Elementized News Feed publishing
earnings figures as structured data, not prose) and corporate reporting (XBRL, RIXML), plus the rise of
alternative/social-media news sources. This is infrastructure/data-availability context (relevant only if
this project ever pursues automated news-reaction research, which would require a news-data subscription —
explicitly out of scope for now per RESEARCH_RULES.md §0.3's "no new data subscriptions without justification"). Not
a mechanism candidate itself, but relevant background on *how* a future automated-news-reaction hypothesis, if
one were ever pursued, would actually be fed data.

**§14.3 (rest) — "Potential benefits" and "A note of caution"**: real-world examples of alternative-source
news leads (a blog correctly predicting Google's Q4 2005 earnings miss two weeks early; NCI trial-results
postings preceding Genentech's own press release by ~4 hours) balanced against a detailed fraud case (the
2000 Lucent Technologies fake-earnings-warning message-board scam that caused a real, if temporary, price
drop). Context for a data-source/credibility question relevant only if this project ever pursued automated
news-reaction research — not itself a mechanism candidate.

## Chapter 14 — §14.4–14.5 (started)

**§14.4 (Computerised news handling techniques)**: filtering/clustering (deduplicating and categorizing news
flow), **news association/dependency modeling** (mapping supply-chain and competitor relationships so a
company-specific event's spillover to related names can be anticipated — illustrated by Cohen & Frazzini's
2008 Callaway Golf/Coastcast Corp. study, where a major customer's earnings collapse took over a month to be
reflected in its supplier's stock price, yielding a documented, testable momentum-based strategy with ~18.6%
annualized returns), sentiment analysis (bigram-based and NLP-based classification of news tone, commercial
tools reported at ~75% accuracy for simple text), news interpretation (translating sentiment into quantified
price-target adjustments), and news mining (combining historical price/news archives with pattern-recognition/
AI to learn market-impact relationships, including a documented under-reaction case — EntreMed Inc.'s 330%
single-day price spike on a *second* telling of an already-published cancer-research story, versus a milder
28% reaction to the *original* November 1997 telling, attributed to front-page vs. page-28 placement).
**All of this is single-instrument-compatible in principle**, unlike Chapters 12–13, but every specific
example given is a single-stock/company-specific mechanism (supply-chain spillover, company-specific
sentiment) with no direct MNQ analogue — MNQ has no single "customer" or "supplier" relationship, and no
single news story moves a diversified 100-stock index the way a front-page NYT article moves one small biotech
stock. Recorded as read and understood, not converted into a candidate, since the specific mechanisms shown
require single-company narrative structure MNQ doesn't have.

**§14.5 (Market reactions to news) — the most mechanism-relevant material in this chapter so far, since it
covers scheduled macroeconomic announcements' effect on futures and rates markets directly, not just
equities.** A large, well-established empirical literature (Balduzzi/Elton/Green 1997; Fleming/Remolona
1997/1998/1999/2005; Chaboud et al. 2004 for FX; Andersen et al. 2003; Albuquerque/Vega 2007 for the DJIA;
**Clare & Courtenay 2001, directly relevant since it studies FTSE-100 stock-index futures, Short Sterling, and
Long Gilt futures reactions to U.K. macro announcements**) documents, with real quantified data:
- Price reactions to scheduled macro surprises (Non-Farm Payrolls, CPI, PPI, GDP, FOMC rate decisions, etc.)
  are **immediate** (materializing within minutes) and **roughly symmetric** between positive and negative
  surprises.
- Volume and volatility spike sharply around the scheduled release times (8:30am/10:00am ET for most U.S.
  data) and decay back to normal within **~45 minutes to ~2 hours**, with Fleming & Piazzesi (2005) even
  noting a volume *dip* in the hour just before release ("the calm before the storm").
- The magnitude and which specific announcements matter most varies by asset class and instrument (Non-Farm
  Payrolls dominates for U.S. Treasuries; interest-rate decisions dominate for FTSE-100 futures specifically,
  more than general U.K. macro data).

**Explicitly weighed against RESEARCH_RULES.md §0.7's Staleness Gate, and found wanting as a standalone candidate,
not run through the full 8-question framework since the disqualifying reason is immediate and structural**:
this is arguably the single most well-known, most-published, most-professionally-anticipated regularity in
all of trading — every institutional participant already knows NFP/CPI/FOMC days are high-volatility events
and positions accordingly (the "calm before the storm" volume dip is itself evidence of sophisticated
anticipatory behavior, not naivety). A finding that "volatility is higher during scheduled macro
announcements" is not an exploitable edge by itself — it is public information, already reflected in implied
volatility, options pricing, and every professional risk system. **The one place this literature *could*
still contain something worth testing is if there is a genuine, still-unexplained post-announcement *drift*
or directional bias beyond the immediate reaction that isn't already arbitraged** — the book has not yet
described this (only the immediate reaction and its decay), so this remains an open question rather than a
closed one; if the chapter's remaining content (or Chapter 15's data-mining discussion) describes a specific,
less-obvious post-announcement pattern, that would warrant fresh evaluation rather than the blanket dismissal
appropriate for "volatility spikes around known news events." Recorded as: real, well-documented,
single-instrument-compatible in principle, but almost certainly stale as a standalone candidate absent a
sharper, less-obvious hook.

## Chapter 14 — §14.5 (rest) through §14.7 (complete; Chapter 14 now fully done)

**§14.5 (rest) — corporate news reactions and the "sharper hook" question left open last session**: this
section finally supplies the genuine multi-day post-announcement *drift* that the macro-announcement
literature (immediate reaction, decaying within ~2 hours) did not show. **Tetlock, Saar-Tsechansky &
Macskassy (2008)**, tracking ~350,000 S&P 500 news stories 1980–2004, found abnormal returns **persisting for
over ten days** after a news story, with evidence the market takes time to fully incorporate the information
(a genuine drift, not just noise). **Chan (2002)** similarly found stocks with news-associated negative
returns continued to under-perform, while matched stocks with the *same* negative returns but *no* public
news reverted within a month — i.e., the drift is specifically tied to the presence of public news, not just
to the return itself. Wael (2008) found similar overnight-earnings-announcement drift effects lasting well
over an hour, mostly concentrated on the announcement day itself.

**This is exactly Post-Earnings-Announcement Drift (PEAD) — already evaluated by this project, not new
territory.** This project's own `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md` (from the broader cross-market
exploratory phase this session) already swept PEAD as one of six candidates and reached a documented verdict
on it. This section is therefore recorded as a citation trail reinforcing evidence already reviewed, not a
reason to reopen or re-evaluate — consistent with this project's own standing discipline of checking prior
work before treating a re-encountered mechanism as new. Also worth noting: every one of these drift studies is
a **single-stock** effect (individual company news stories), with no aggregate-index equivalent shown here —
reinforcing, again, why this class of finding doesn't transfer cleanly to MNQ even setting the PEAD
cross-reference aside.

**One aggregate-level (not single-stock) finding, still not a candidate but worth recording distinctly**: Das
& Chen (2007) aggregated sentiment from ~150,000 bulletin-board messages across the 25 stocks in the Morgan
Stanley High Tech (MSH) Index and found the **aggregated sentiment index appears to lead, not follow, the
MSH35 index level** (regression evidence of one-directional causality from sentiment to the index, not the
reverse). This is the one finding in this chapter operating at an index level rather than single-stock level
— structurally closer to something that could in principle apply to a broad index future like MNQ. **Still
not actionable**: it requires a bulletin-board/social-media sentiment data feed this project does not have and
has no stated justification to acquire (RESEARCH_RULES.md §0.3's "no new data subscriptions without justification"),
and the correlation reported was itself modest (0.48). Filed as a fact worth remembering if a genuinely
justified reason to acquire sentiment data ever arises, not pursued now.

**Volume, liquidity, and volatility effects of corporate news, plus the "other factors" subsections (surprise
magnitude, timeliness, market conditions, business cycle)**: extensive further empirical detail, all
single-stock or mixed-evidence (liquidity effects around corporate news were found to go in *both* directions
across different studies/markets — a genuinely unresolved empirical question, not a clean regularity).
**One item worth a brief note for methodological reasons**: Veredas (2006) found that the price impact of
macro surprises on the **U.S. 10-year Treasury note future** varies systematically with the business cycle
(measured via the ISM index) — news has more impact in down/contracting cycles than up cycles, and
against-the-trend surprises have outsized effect. This is a regime-conditioning finding on a *futures*
instrument, methodologically consistent with (not new evidence for) this project's own standing regime-aware
reporting discipline (RESEARCH_RULES.md §0.8) — recorded as another cross-reference confirming professional practice
already conditions news-impact analysis on regime, the same way this project conditions its own results.

**§14.6 (Incorporating news into trading strategies) and §14.7 (Summary)**: covers how execution (not
investment) algorithms could incorporate news — news-flow indicators (story-count spikes as a volatility
proxy), sentiment tracking, surprise quantification (normalizing actual-vs-consensus by historical standard
deviation), and a taxonomy of news-adaptive (price-adaptive algorithms informed by news) vs. news-driven
(conditional-order-like, triggered by specific news outcomes) algorithm designs. This is execution
methodology, not a mechanism candidate — explicitly framed by the book itself as being about execution
enhancement, not signal generation. **Chapter 14 (News) is now fully complete.**

---

## Chapter 15 — Data Mining and Artificial Intelligence (§15.1–15.2, started)

**This is the book's final chapter.** §15.1 (Introduction) frames data mining/AI as tools for prediction,
association-finding, and trading-strategy generation, explicitly noting that much of the market-microstructure
analysis already covered in Chapters 8 and 10 (order-book-imbalance prediction, volatility/volume forecasting)
is itself a form of data mining — a useful, unifying retrospective frame rather than new content. §15.2 (Data
mining) has begun: classification/clustering analysis (grouping assets by shared properties — country,
sector, financial ratios — to make comparative predictions; k-nearest-neighbor, probabilistic neural networks,
support vector machines as classification tools) and time-series mining (regression/ARMA-style forecasting,
already covered in Chapter 10, now explicitly named as a data-mining technique; curve-fitting via Fourier
transforms/wavelets; turning-point detection) — both purely methodological, no new mechanism content, largely
recapping techniques already introduced. Association rule mining has just begun (the classic "shopping
basket" framing).

## Chapter 15 — §15.2 (rest) and §15.3 (started)

**§15.2 (rest) — "Finding patterns/associations," intra-/inter-market/cross-asset-class relationships,
crises and contagion, and data-mining precautions.** A large survey of academic lead/lag literature:
intra-market sector co-movement (Kallberg & Pasquariello 2008 — much of it non-fundamental, i.e. not
explained by standard risk factors), industry lead/lag effects (large firms leading small ones; supply-chain
momentum), inter-market spillovers (European/Asian/Latin American equity markets' differing sensitivity to
U.S. vs. regional moves), and — **most relevant to MNQ, extending the Chapter 13 "Dependency" note with much
more citation weight** — **cross-asset-class lead/lag between cash indices and their derivatives**: Fleming,
Ostdiek & Whaley (1996) and Kang, Lee & Lee (2004, Korean KOSPI 200) both found **index futures/options lead
the cash index by up to ten minutes**, consistent with relative trading-cost differences (derivatives are
cheaper/faster to trade, so new information is reflected there first); similar futures-lead-cash findings for
FX (though here Hutcheson 2003 found the *opposite* — spot led CME FX futures by ~5 minutes) and commodities
(futures led spot for heating oil, with longer-dated contracts leading shorter-dated ones). **Still not a
candidate for this project**: every one of these findings requires trading both the futures and the cash
instrument to exploit (this project's own single-instrument constraint, RESEARCH_RULES.md §0.12), and the effect
sizes (minutes) are consistent with the same fast-arbitrage-capital pattern already established via the basis-
trading discussion in Chapter 13 — professional arbitrageurs are already closing this gap. Recorded as further
confirmation of the same theme, not new evidence.

**Crises and contagion**: correlation between assets/markets rises during downturns/crises (well-established,
e.g. Longin & Solnik 2001's extreme-value-theory finding that correlation shifts specifically for large
*negative* moves, not positive ones) — standard "flight to quality" phenomenon, general market-structure
context, not a mechanism candidate.

**"Important precautions for data mining" — a valuable, explicit reinforcement of this project's own
already-adopted anti-overfitting discipline, not new information but a strong professional-literature
citation for it.** The book gives several deliberately absurd spurious-correlation examples (U.S. lemon
imports vs. pedestrian fatalities, R²=0.93; DJIA vs. traffic fatalities, R²=0.75; Leinweber's own S&P 500 vs.
Bangladeshi butter production, reaching R²=0.99 once "improved" with cheese production and sheep populations)
specifically to demonstrate that **statistical association is trivially easy to manufacture and means nothing
without out-of-sample testing, economic sanity-checking, and adequate sample size** — precisely the discipline
already codified in this project's own RESEARCH_RULES.md §0.5/§0.7 (purged/embargoed CV, the variant-budget tracker,
named-bias checklist). Recorded as independent confirmation that this project's own methodology matches
recognized professional practice, not a new finding.

**§15.3 (Artificial Intelligence, started)**: a technique catalog — conventional AI (rule-based/expert
systems, explicitly noted to be what a trading algorithm already *is*: "a trading algorithm is essentially a
complex collection of rules... is just an instance of an AI expert system," a nice unifying frame) vs.
computational intelligence (k-nearest-neighbor, neural networks — architecture, training via backpropagation,
the "black box" interpretability problem — support vector machines, and evolutionary computation/genetic
algorithms/genetic programming). Then "Predicting asset prices" begins a survey of academic neural-network
price-prediction studies across equities, indices, bonds, FX, and futures (White 1988's original EMH test;
Kulkarni 1996 on the S&P 500; Chenoweth/Obradović/Lee 1995; several FX and bond-yield studies). **This survey
is methodologically noteworthy for what it does NOT show, not what it does**: results are consistently mixed
and inconsistent across studies — some report genuine directional-prediction skill (Kulkarni's 65/75 and
43/50 correct-trend calls), others find ANNs beaten by simple ARMA models on point accuracy despite better
directional calls, and at least one study explicitly notes an ANN strategy that beat buy-and-hold before costs
but *underperformed* once transaction costs were included. **This is recorded as confirmatory context for this
project's own already-completed and falsified ML1/ML2 hypotheses and the MBO-native-ML evaluation (found not
justified)** — the academic AI-price-prediction literature itself shows the same pattern this project's own
research has already found: apparent predictive signal that is inconsistent, technique-dependent, and often
erodes or reverses once realistic costs are applied. Not a reason to revisit ML1/ML2 (no new mechanism,
dataset, methodology, or evidence per the Phase 5 reopening criteria), but a useful sanity check that this
project's own ML results are not an anomaly — they match the broader academic record.

## Chapter 15 — §15.3 (rest) through §15.6 (complete; Chapter 15, and the entire core book, now done), plus the Epilogue

**§15.3 (rest) — SVM/volatility/volume prediction surveys**: continues the same pattern already noted for
neural-network price prediction — SVMs applied to indices, currencies, and futures (Tay & Cao 2001 on S&P
500/CAC 40/bond futures found SVMs beat neural nets on directional accuracy), volatility prediction (multiple
studies finding AI methods beat GARCH in some regimes but not others — Tiño/Schittenkopf/Dorffner 2000 notably
found simple binary Markov models outperformed *both* GARCH and neural networks in simulated trading), and
volume prediction (mixed — LeBaron & Weigend 1994 found no improvement over linear models for NYSE volume,
while Kaastra & Boyd 1995 found neural nets did outperform for Winnipeg Commodity Exchange futures volume).
**Confirms, rather than adds to, the already-logged pattern**: consistently inconsistent, technique- and
market-dependent results across the academic AI-forecasting literature, further context (not new evidence)
for this project's own already-falsified ML1/ML2 work.

**§15.4 (Incorporating AI into trading strategies)**: covers applying short-term forecast models to execution
decisions (extending Chapter 11's algorithmic-trading-environment design with dedicated forecast-model
components), ensemble/boosting techniques for combining multiple weak forecasts, and rule/strategy generation
via genetic programming (Allen & Karjalainen 1999's technical-rule evolution for the S&P 500; the EDDIE
system; Tsang, Markose & Er's 2005 evolved rules for **FTSE-100 futures put-call parity arbitrage**,
outperforming naive arbitrage rules — still multi-instrument, out of scope, but another futures-specific data
point). **One genuinely useful methodological tool for this project's own future execution/backtesting work,
flagged the same way as §8.6's survival-analysis limit-order models**: the "Testing with artificial markets"
subsection describes **agent-based market simulation** as an alternative/supplement to naive historical
backtesting — populating a simulated order book with reactive artificial agents (zero-intelligence
budget-constrained traders, Cliff's 1997 "zero-intelligence plus" agents with learning/momentum parameters,
momentum/contrarian/fundamental-view agents) so that a strategy's own test orders provoke realistic
counterparty reactions rather than being naively filled against static historical data. Real platforms cited
(Penn-Lehman Automated Trading Project/PLAT, the Santa Fe and Genoa artificial markets, commercial tools like
Allied Testing's Exchange Simulator) demonstrate this is established, not speculative, methodology. **Directly
relevant to RESEARCH_RULES.md §0.4's execution-honesty requirement** — this is a more sophisticated alternative to
this project's own current OHLCV-fill-approximation approach for modeling market impact/reaction during
backtesting. **Filed as a candidate methodological tool for a future Phase 7 (execution-method research)
session, not an immediate action item**, consistent with every other useful-but-not-yet-actionable finding
this reading has produced.

**§15.5 (The future) and §15.6 (Summary)**: closing reflections, including the book's own honest
acknowledgment that "some of the studies we have seen in this chapter have failed to show AI techniques
performing substantially better than statistical models" — an explicit, author-level admission of the same
mixed-evidence pattern this project's own notes have been tracking throughout this chapter, not a new finding
but a satisfying confirmation that the caution applied here wasn't overcautious. **Chapter 15 (Data mining and
artificial intelligence) is now fully complete — this closes the entire core book (Chapters 1–15).**

**Epilogue**: forward-looking industry commentary (algorithmic trading's resilience through the 2007–09
crisis, continued cross-asset-class adoption growth, the three-generation algorithm-evolution history already
covered in Chapter 5, predictions of continued adaptiveness and cross-asset integration). No new
mechanism-relevant content — a closing summary, not additional evidence.

---

## Appendices (started)

**A new, different kind of content begins here**: per the book's own introduction, the Appendices are a
reference survey of world markets by asset class (Equity, and — based on the book's own earlier cross-
references — likely Fixed Income, FX, and Derivatives among others), covering regional structure, market
share, and regulatory history. **Appendix A (Equity markets), started**: asset-class fundamentals (common vs.
preferred stock, market-cap tiers), global venue-hopping mechanics for a single stock (e.g., a Japanese stock
tradeable across Tokyo/London/U.S. venues throughout a 24-hour cycle via ADRs/GDRs), world equity market
rankings by market cap and turnover (2007–2008 WFE data), and U.S. equity market structure/regulatory history
(NASDAQ's 1963 origin, Regulation NMS, DMA/algorithmic-trading adoption statistics). **This closely parallels
Chapter 3's World Markets content** — background/reference material, not mechanism-bearing, consistent with
Chapter 3's own assessment. Being read in full per the "do not skip chapters" instruction; no candidates
expected but not assumed in advance either.

## Appendices A (rest) and B (complete); Appendix C started

**Appendix A (Equity markets) — completed.** The remainder is an extensive venue-by-venue directory: detailed
U.S. market-structure history (NASDAQ's 1971 origin through Reg NMS 2007; NYSE specialist-to-DMM transition;
the ECN/ATS/"dark pool" consolidation wave — POSIT, Liquidnet, BATS, Direct Edge, and dozens of named
crossing venues with 2009 market-share data), then equivalent (much briefer) surveys for Canada, Latin
America, EMEA (MiFID's 2007 introduction and its fragmentation effects, Euronext/LSE/Deutsche Börse/Nordic
exchange structures, the MTF wave — Chi-X, Turquoise, BATS Europe, etc.), and Asia (Tokyo/Hong Kong/Shanghai/
Shenzhen/Korea/India/Singapore, generally lower DMA/algo adoption than the U.S. or Europe). **Confirmed
throughout: pure venue/regulatory-history reference material, no mechanism content**, consistent with Chapter
3's own assessment of the same kind of material — read in full, no candidates found or expected.

**Appendix B (Fixed income markets) — complete.** Bond fundamentals (coupon/discount structure, YTM, credit
risk, "on-the-run"/"off-the-run" liquidity — already covered in Chapter 10's roll/event-handling discussion),
then a similar venue-by-venue regional survey (U.S. Treasury/agency/municipal/corporate/mortgage-backed debt
markets — dominated by ICAP BrokerTec and BGC eSpeed inter-dealer platforms; European MTS-dominated
government-bond trading; much lower electronic-trading adoption in Asian fixed income). **One fact worth a
brief, non-mechanism note**: the U.S. Treasury inter-dealer market description mentions "a thriving arbitrage
business... between the two systems and the futures market... due to a small number of quantitative trading
firms laying off risk against bond-based futures contracts from the CBOT" — a real-world confirmation that
professional quant/arbitrage capital actively works cash-Treasury-vs-Treasury-futures basis trades, the same
general theme already logged multiple times (Chapter 13's basis trading, Chapter 15's cross-asset lead/lag).
Not new evidence, not a candidate (multi-instrument, out of scope), recorded only because it's a fixed-income-
specific confirmation of an already-established pattern. **No mechanism candidates in this appendix either.**

**Appendix C (Foreign exchange) — complete.** FX market fundamentals (spot/forward/swap structure, the
$3.2-3.5 trillion daily-turnover scale), and the same venue-by-venue reference survey pattern (Reuters
Dealing/EBS dominance in inter-dealer FX, dealer-to-client platforms, FX ECNs, the short-lived FXMarketSpace
exchange). One item worth a brief, non-mechanism note: the book cites Evans & Lyons's (2002) market-
microstructure-based FX pricing model, in which order flow (not just macro fundamentals) directly explains
and forecasts exchange-rate changes — a real academic finding, but describing spot-FX order flow specifically,
a different market structure from MNQ's own centralized, exchange-based limit order book; not a candidate,
recorded as background only. **No mechanism content otherwise — pure reference material, consistent with the
established pattern.**

**Appendix D (Money markets) — complete.** Short-term debt, repos, and securities lending — asset
fundamentals and venue surveys (ICAP BrokerTec/BGC eSpeed for repos, EquiLend/SecFinex for securities
lending). Pure reference material, no mechanism content.

**Appendix E (Derivatives markets), started — the most directly MNQ-relevant appendix so far, since it
covers futures/options market structure globally.** Global derivatives-market sizing (OTC vs. exchange-traded
volume breakdown), then futures and options fundamentals (forward/futures/option contract structure, cash
vs. physical settlement, pricing factors), followed by the by-now-familiar regional venue survey — but this
time **directly covering CME**, MNQ's own exchange. Useful confirmatory context, not new findings: the CME's
history (originating from the Chicago Butter and Egg Board, its 1972 pivot into financial futures, the
Eurodollar as its largest product), and specifically that **"the NASDAQ-100 contract was created in 1996"**
and **"E-mini futures were first introduced in 1997... The most important of which is the E-mini S&P 500 index
future, the 2nd most traded listed derivative in the world"** — confirms this project's own instrument family
(MNQ is the micro version of the E-mini NASDAQ-100/NQ) sits within a well-established, heavily-traded CME
product line, consistent with everything already known, not new.

**One item directly relevant to the standing CME pro-rata-matching question, though not fully resolving it**:
Table E-5 (U.S. Equity Option Marketplace) explicitly lists each options exchange's matching type — ISE, CBOE,
and NASDAQ OMX PHLX use **pro-rata**; NYSE Arca, Boston Options Exchange, and NASDAQ Options Market use
**price/time**. The accompanying text states plainly: "there is now a split in how venues actually match
orders, with the newer venues... offering a price/time based order book, **rather than the pro-rata matching
traditionally offered by the other derivatives exchanges**." **This is a real, concrete confirmation that
pro-rata matching is the traditional/default convention for "derivatives exchanges" as a category** — but it
is specifically about *options* exchanges (ISE, CBOE, PHLX), not CME's own *futures* matching engine (Globex),
so it still does not directly resolve whether MNQ/NQ specifically use price/time or pro-rata on Globex. The
standing verification item (checking CME's own rulebook for MNQ/NQ) remains open, now with one more piece of
adjacent, reinforcing-but-not-conclusive evidence — five separate citations across this reading, none of them
CME-futures-specific enough to close the question.

**Appendix E (rest) — Swaps and Credit Derivative markets, complete.** Interest rate swap (IRS)/currency swap/
CDS fundamentals, and the now-familiar venue survey (ICAP's i-Swap, the CME's Swapstream acquisition, credit
default swap indices — iTraxx Europe, Dow Jones CDX — and their electronic trading platforms). One item
worth a brief note: **CME entered the swaps/CDS clearing and trading business directly** (buying Swapstream
in 2006; launching Clearing360 for centrally-cleared swaps; a joint venture for a CDS platform called CDMX) —
confirms CME's own institutional scope extends well beyond listed futures/options into OTC-derivative
infrastructure, background context for understanding CME as an institution, not a trading mechanism. No
candidates. **Appendix E is now fully complete.**

**Appendix F (Other markets — depositary receipts and ETFs), complete.** Depositary-receipt mechanics (ADR/
GDR levels, pricing/arbitrage relative to the underlying foreign share) and ETF mechanics (NAV, the in-kind
creation/redemption mechanism that keeps ETF price tracking NAV via authorized-participant arbitrage). **One
item consistent with, not adding to, the already-established "professionally arbitraged" pattern**: the ETF
section explicitly states "arbitrage ensures that the market value of the ETF keeps in line with the NAV,
since if the ETF trades at a premium (discount) the dealers will just sell (buy) the ETF and buy (sell) the
underlying assets" — the same continuous-arbitrage-enforced-convergence mechanism already documented multiple
times (MNQ-vs-cash-index basis trading in Ch.13, Treasury-vs-futures arbitrage in Appendix B). Not a new
mechanism, not a candidate (single-instrument scope), recorded only for completeness. **Appendix F is now
fully complete — this is the last of the book's numbered appendices.**

---

## Back matter (Abbreviations & Acronyms, References, Index) — reviewed, confirmed pure reference material

The book concludes with an alphabetized Abbreviations & Acronyms glossary, an extensive academic References/
Bibliography (alphabetized by author, covering every citation used throughout the book — several hundred
entries), and a page-reference Index. **These were reviewed to confirm they contain no additional narrative
content** (no hidden chapter, no concluding remarks beyond the Epilogue already read) **but were not read
line-by-line for mechanism analysis**, since an alphabetized glossary and citation list have no narrative to
analyze — there is nothing here structurally different from what a table of contents or index would offer.
This is a deliberate, honest distinction from every other section of this reading: chapters and appendices
were read for genuine content and mechanism potential; this back matter was confirmed complete and consistent
with the book's own stated structure, not skipped in the sense of missing content, since none exists to miss.

**THE ENTIRE BOOK — "Algorithmic Trading and DMA" by Barry Johnson, all 595 pages (Preface, Chapters 1–15,
Epilogue, Appendices A–F, and back matter) — has now been read in full, cover to cover, no chapters or
appendices skipped, consistent with the owner's explicit instruction throughout this multi-session reading
phase.**

---

## Reading status and honest assessment of progress

**THE BOOK IS NOW 100% COMPLETE.** Preface, Chapters 1–15, the Epilogue, and Appendices A–F (Equity, Fixed
income, Foreign exchange, Money markets, Derivatives, and Other markets/depositary-receipts/ETFs) have all
been read in full, cover to cover, no chapters or sections skipped. The back matter (Abbreviations, References,
Index) was reviewed and confirmed to contain no additional narrative content. This closes out the reading
phase in its entirety, per the owner's own explicit, repeated sequencing instruction ("deep study first,
synthesis only after").

**All 595 pages have been read at the depth and rigor established from the very first session.** The required
4-part deliverable (structured knowledge map, mechanism catalog, research opportunity assessment, ranked
candidate list) is addressed in a separate, dedicated synthesis report, per the owner's own explicit
instruction that this synthesis should not be produced until the reading is genuinely complete. Consistent with the owner's explicit instruction not to treat this as a
quick-summary task, and with this project's own established multi-session precedent for the original
five-book Phase 1 read, this reading continues in subsequent sessions rather than being rushed to a premature
synthesis. No knowledge map, mechanism catalog, or ranked candidate list is produced yet — per the owner's
own explicit sequencing ("after deeply studying the book, produce...").
