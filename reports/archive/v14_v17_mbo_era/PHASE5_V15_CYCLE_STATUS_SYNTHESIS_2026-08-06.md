# Phase 5 (v15.0) Cycle Status Synthesis: Nineteen Hypotheses, Nineteen Falsified — The Honest Bottom Line

**Requested directly by the owner** ("check all... what I need is you to do good things the standout one
which will give us a trustable edge"), after an extended single-day session that tested two further
hypotheses (P, Q), resolved one long-standing data blocker, and confirmed the other remains a genuine
paywall. This is not a new research finding — it is a consolidated, honest synthesis of everything this
project's v15.0 OHLCV-primary cycle has found, written in one place instead of scattered across two dozen
session logs, dated entries, and memory files, in the same spirit as `PHASE4_5_CYCLE_CLOSING_REPORT.md`
closed the prior v14.0 MBO cycle.

## 1. Every hypothesis tested, in one table

| ID | Mechanism | Result | Notable texture |
|---|---|---|---|
| A | Range expansion/contraction breakout precondition | Falsified | Clean negative, both arms |
| B | CUSUM-detected shock, continuation | Falsified | Clean negative |
| C | Opening-range breakout (9:30 ET) | Falsified | Clean negative |
| D | Low-ADX breakout timing | Falsified | Least clean (10d p=0.087) — underpowered, not a near-miss |
| E | Reversed momentum-confirmation (index-crowding fade) | Falsified | Clean negative |
| F | Pre-FOMC announcement drift | Falsified | Directionally suggestive (p=0.121), underpowered (n=31) |
| G | Intraday post-shock liquidity-impact reversion | Falsified | Nominally significant but 2 orders of magnitude below materiality |
| H | Turn-of-month effect | Falsified | Clean, unambiguous |
| I | Rejection-tail-bar majority continuation | Falsified | Borderline on one horizon only (20d p=0.050) |
| J | Entropy-conditioned momentum/reversion | Inconclusive | Methodological flaw, corrected by K |
| K | Entropy-conditioned, corrected | Falsified | Significant WRONG-direction result at 1d |
| L | Intraday VWAP-deviation reversion | Falsified | Directionally consistent, wide CI, not a clean null |
| ML1 | Multivariate regime-conditioning (vol/trend → direction) | Falsified | DSR 0.57–0.60 |
| ML2 | ML1 refinement (measurement quality) | Falsified | DSR 0.61–0.67, point estimate doubled, still failed |
| M | Retail-long capitulation reversion (CFTC COT) | Falsified | Real participant-composition evidence, no price signature |
| N | Long-horizon sign-based momentum (63/126/252d) | Falsified | Nominal pass at L=126 failed cross-trial DSR AND 2024 replication |
| O | Fresh-crossing RSI(80/20) reversal, news-excluded | Falsified | Video-transcript-sourced; news filter miscalibrated (n=73 only) |
| P | Pooled FOMC+CPI+NFP scheduled-announcement drift | Falsified | 4x F's sample SHRANK the estimate 7x — F was a small-sample artifact |
| Q | Overnight-vs-intraday cash-session decomposition | Falsified | Closest thing to a "standout" candidate; still p=0.707 on the decisive test |

**Nineteen hypotheses. Nineteen falsified.** No candidate has ever met this project's joint significance-and-
materiality bar at any point in this cycle.

## 2. The aggregate statistical picture, not just a list of nulls

`PHASE5_AGGREGATE_DSR_ANALYSIS.md`, kept current through today's session: across all 39 genuine logged
trials, the single best-observed result (Hypothesis D, annualized Sharpe 1.028) has a **Deflated Sharpe
Ratio of 0.768** — meaning there is roughly a 23% chance a result this good would appear among 39 independent
chance-driven attempts even if *none* of them had any real edge at all. This is well short of the
conventional 0.95 confidence bar. This is not a subjective read of "a lot of nulls" — it is the specific,
quantitative answer to "is even the best-looking result in this project's entire history distinguishable from
noise," and the answer is no.

## 3. Mechanism discovery was not the bottleneck — it was exhausted too

Separately from hypothesis testing, this project ran **five largely-independent mechanism-discovery passes**
searching for candidates worth testing in the first place: two structured mechanism-landscape sweeps
(`MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V1/V2.md`), a 595-page book (Johnson, *Algorithmic Trading & DMA*), a
complete reading of 88 video transcripts, and — today specifically — two rounds of deep web sweeps covering
academic literature, exchange documentation, institutional research, and regulatory publications (fifteen
additional candidates checked and rejected, full detail in `MNQ_MECHANISM_DISCOVERY_DEEP_WEB_SWEEP_2026-08-
06.md` and its continuation). **All five passes converged on the same conclusion**: interesting mechanisms
exist, but almost none clear this project's own combined bar of a genuine mechanism, a real named loser,
persistence under professional competition, and testability with data this project can actually obtain.

Two real, well-evidenced mechanisms survived every rejection filter but were genuinely data-blocked, not
mechanism-rejected:
- **Pooled scheduled-macro-announcement drift** — unblocked today (a verified third-party mirror of BLS/
  investing.com data, found via GitHub/Kaggle rather than the domain-blocked primary sources), formally
  tested as Hypothesis P, and falsified.
- **Options-dealer gamma/pinning** — checked again today specifically to see if the same "find a free mirror"
  trick would work. It does not: strike-level options open interest is a genuine commercial product (CBOE
  DataShop and similar), not merely hard-to-fetch public data. This remains the **only concrete, actionable,
  unexplored path left** in this project's entire research history — gated behind a real purchase decision
  (Databento sells OPRA data on a usage-based model; no public flat price found without using their
  calculator, which requires selecting the exact symbol/date-range subset needed), not behind more research
  effort.

## 4. The "standout candidate" search, today, specifically

The owner's own prior research (`ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md`) had already identified the single
best-positioned candidate outside pure MNQ-intraday pattern-matching: overnight-vs-intraday return
decomposition — a genuinely different mechanism *type* (risk-bearing compensation, not information/speed
edge), testable immediately with already-owned data, no scope violation. It had only ever received an
informal, non-rigorous check (p=0.807). **Today it got the full, formal treatment** — pre-registered as
Hypothesis Q, tested with proper block-bootstrap methodology, a materiality floor, and a regime breakdown.
It failed (§1, decisive difference p=0.707), though its 2020-COVID-year sub-sample came closer to
significance (p=0.084) than almost anything else in this project's history — a real, disclosed, but
ultimately non-generalizable texture, not a false lead dressed up as a near-win.

**Every other candidate in `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md`** (post-earnings drift, commodity
hedging-pressure roll yield, FX carry, time-series momentum, VIX term-structure roll yield) is real,
economically grounded, and academically well-evidenced — and every one of them requires either a new market
(equities, commodities, FX — outside this project's MNQ-only scope, RESEARCH_RULES.md §0.12) or fails this project's
own risk-suitability screen for a small, undiversified $400 account (carry and VIX-roll-yield both carry
real, documented crash/tail-risk that a small account cannot absorb).

## 5. The honest bottom line, stated in one paragraph

**Within this project's actual, current constraints — MNQ only, $400 starting capital, 1-minute OHLCV as the
primary dataset, no owned options data — no hypothesis tested across nineteen formal trials and five
independent mechanism-discovery passes has produced a statistically significant, economically material,
regime-stable trading edge.** This is not a failure of effort or rigor: every trial was pre-registered before
results were seen, every near-miss was investigated honestly rather than rationalized, every mechanism was
required to name a real loser, and today's session went further than any prior one — resolving a genuine data
blocker and giving the single best remaining candidate its first real, rigorous test. The absence of a
result is itself the result, and per this project's own founding principle (RESEARCH_RULES.md §1: "if research
demonstrates... that no robust strategy exists under the current assumptions... that conclusion must be
accepted and reported plainly"), it is reported here plainly, not softened.

## 6. What would actually change this picture — the real decision points, not more searching

Per RESEARCH_RULES.md §0.21, repeated independent failure is a resource-allocation signal, not proof of
impossibility. Four things would genuinely change the picture, each requiring a decision this document does
not make on its own:

1. **Purchase options data.** The one remaining named, real, untested mechanism (dealer gamma/pinning). A
   bounded, checkable cost — worth getting an actual quote from Databento's pricing calculator if this is a
   direction the owner wants to pursue, before committing.
2. **Revisit the MNQ-only, single-instrument scope (RESEARCH_RULES.md §0.12).** Real, evidenced, currently-rejected-
   only-on-scope-grounds edges exist elsewhere (commodity hedging-pressure, post-earnings drift). This is a
   deliberate framework revision, not a default outcome of any research session — RESEARCH_RULES.md is explicit that
   this needs its own owner-directed decision.
3. **Revisit the $400/tight-stop capital constraint**, if and when the account naturally grows — several
   rejected candidates (time-series momentum's diversification need, FX carry and VIX-roll-yield's tail-risk
   absorption capacity) are capital-scale problems, not mechanism problems; RESEARCH_RULES.md §0.14's own staged
   capital path already anticipates this changing over time.
4. **New external evidence** — a newly-published paper, a corrected implementation, a genuinely new mechanism
   source not yet mined (RESEARCH_RULES.md §0.21's own named reopening conditions).

**What this document does not recommend**: continuing to search MNQ-intraday OHLCV data for a nineteenth-
still-undiscovered pattern using the same methods that have now been applied nineteen times. That specific
door has been knocked on thoroughly enough to trust its own answer.

## 7. Variant budget

No new trial consumed by this synthesis itself (a diagnostic/consolidation document, same treatment as
`PHASE5_AGGREGATE_DSR_ANALYSIS.md`). **Current state: 39/45 genuine trials used, 6 remaining.**
