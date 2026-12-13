# Phase 1 — Detailed Reading Notes: *Advances in Financial Machine Learning* (López de Prado, 2018)

Living document, updated chapter by chapter. Per RESEARCH_RULES.md §2/§0.12: read cover to cover, never skim;
do not copy the author, learn from him, then verify independently; distinguish established methodology
from opinion/practical advice; log disagreements rather than resolving them immediately; record
research opportunities without implementing them (Phase 1 is understanding, not construction).

---

## Chapter 1 — Financial Machine Learning as a Distinct Subject (Preamble)

### Core ideas

1. **The Sisyphus paradigm vs. the meta-strategy paradigm.** Individual researchers working in
   isolation (mirroring how discretionary PMs are organized, in silos, for diversification) fail at
   financial ML because the discipline requires too many distinct specializations — data curation,
   feature analysis, strategy formulation, backtesting, deployment, portfolio oversight — for one
   person to do all of them well. The proposed fix is an assembly-line "research factory": specialized
   roles, each excellent at one station, with a holistic view of the whole process.
2. **Book structure mirrors the production chain**: Data Curators → Feature Analysts (Ch. 2–9, 17–19)
   → Strategists (Ch. 10, 16) → Backtesters (Ch. 11–16) → Deployment Team (Ch. 20–22) → Portfolio
   Oversight, which itself has a five-stage lifecycle: **embargo → paper trading → graduation →
   re-allocation → decommission.**
3. **"Microscopic alpha."** Easy, macroscopic alpha (findable with simple econometrics) is gone;
   remaining alpha requires industrial-scale ML methods — framed via a gold-mining analogy (modern
   miners extract more gold from lower-grade ore using industrial methods than pre-industrial
   prospectors extracted from visible nuggets).
4. **Financial ML is a distinct subject**, not just "ML applied to finance" and not econometrics with
   extra steps — because financial data has specific properties (short series, low signal-to-noise,
   non-IID/overlapping observations, non-stationarity) that break standard ML and econometric
   assumptions.
5. **Table 1.2, the ten pitfalls** — effectively the book's own thesis statement and table of contents,
   each pitfall paired with its proposed solution and chapter: Sisyphus paradigm → meta-strategy (Ch.1);
   research-through-backtesting → feature importance analysis (Ch.8); chronological sampling → volume
   clock (Ch.2); integer differentiation → fractional differentiation (Ch.5); fixed-time-horizon
   labeling → triple-barrier method (Ch.3); learning side+size together → meta-labeling (Ch.3);
   non-IID sample weighting → uniqueness weighting/sequential bootstrap (Ch.4); CV leakage →
   purging/embargo (Ch.7, 9); walk-forward backtesting → combinatorial purged CV (Ch.11, 12); backtest
   overfitting → synthetic-data backtesting + deflated Sharpe (Ch.10–16). **Each of these ten claims is
   a promissory note — stated but not yet substantiated in Chapter 1** — to be verified, not assumed,
   when the corresponding chapter is actually read.
6. **Backtest overfitting is framed as finance's own "P vs. NP"** — the single most important open
   problem in mathematical finance, in the author's stated view.
7. **"A theory must identify the economic mechanism that causes an agent to lose money to us."** Stated
   directly, in almost these exact words, as part of describing the Strategist role. This is a striking,
   independent convergence with RESEARCH_RULES.md §0.6 ("name the loser") — not something RESEARCH_RULES.md borrowed
   from this book (the principle predates this reading, carried from the v14.0 cycle), but a genuine
   cross-validation: a rank-4 source-hierarchy authority (§0.12) independently states the same
   discipline as foundational to how a "strategy" (as opposed to a mere feature or correlation) must be
   built.
8. **"Features may be discovered by a black box, but the strategy is developed in a white box."** A
   crisp formulation of the same idea: ML can find informative signals opaquely, but turning signals
   into a strategy requires an explainable, falsifiable theory — gluing together a pile of correlated
   features is explicitly named as *not* a theory.
9. **Financial ML does not replace theory, it guides it**: find predictive features via ML, then build
   an explanatory theory, then test that theory on independent data — a specific sequencing claim,
   consistent with (and not contradicted by) RESEARCH_RULES.md's own "theory before statistics" (§0.5) though
   the exact ordering (features first vs. theory first) deserves a closer look once Chapters 2–9 are
   read; noted as an open comparison, not resolved here.
10. **Meta-labeling** (detailed in Ch. 3, only named here): a secondary ML layer that decides bet
    size/whether to act on a primary (possibly discretionary) directional call — the mechanism behind
    the "quantamental" (quant + fundamental) approach the author repeatedly references.

### Assumptions behind the ideas

- **Assumes an institutional, multi-person research team** ("the meta-strategy paradigm," the
  production-chain division of labor into 5–6 specialized human roles). This project is a single
  AI-assisted researcher and owner, not a firm. The specific *organizational* prescription (hire
  specialists, keep backtest results from being shared back to strategists to limit overfitting-by-
  iteration) does not map directly onto a solo project — **but the underlying discipline it protects
  (don't let one person freely iterate strategy design against live backtest feedback with no
  friction) maps directly onto mechanisms RESEARCH_RULES.md already has**: pre-registration before looking at
  results, a declared and tracked variant budget, and a one-shot holdout touched exactly once. This is
  a genuine, useful finding, not just a caveat — see Research Opportunities below.
- **Assumes the reader already has a strong, working ML/programming background** (explicit disclaimer:
  "if you are new to ML... this book may not be for you yet"). Implication for this reading process: I
  must not let unfamiliar-to-a-beginner concepts pass without full understanding just because the
  author assumes fluency — RESEARCH_RULES.md §0.12's "verify independently" standard requires understanding,
  not pattern-matching on familiar terms.
- **Assumes quantitative/ML-driven investing is categorically superior to discretionary investing** —
  stated with rhetorical force ("Discretionary PMs are at a disadvantage when betting against an ML
  algorithm") but **not substantiated with data in this chapter** — flagged as the author's professional
  opinion/advocacy in this instance, not yet evidence (see Communication Standards distinction below).
- **Assumes backtest overfitting is a tractable, quantifiable problem** (not just "hard to avoid" but
  "measurable and boundable" via later chapters' techniques) — an empirical claim to be evaluated when
  Chapters 10–16 are actually read, not accepted now.

### Supporting evidence presented in this chapter

Almost none, and this is stated plainly, not as a criticism: Chapter 1 is explicitly a preamble/thesis
statement, not an evidentiary chapter. What's offered is anecdote and analogy (the 1968 NYSE Wednesday
closures; the gold-mining production-scale analogy; the Kepler/circular-orbits analogy for
econometrics' limitations; personal-experience claims — "over the past two decades I have seen many
faces come and go"). This mirrors, structurally, how Harris's Chapter 1 in the v14.0 cycle was pure
scene-setting with the real evidentiary content arriving later — a useful pattern-recognition point for
pacing expectations across this book too.

### Limitations

- The "$500 billion, 17% of hedge fund assets" statistic is attributed to *Institutional Investor*
  without a full citation, and the book is from 2018 — not verified, not load-bearing for this project,
  noted only as an unverified factoid.
- The meta-strategy paradigm's justification is essentially an appeal to the author's own experience
  ("every successful quantitative firm I am aware of applies...") — asserted, not evidenced within this
  chapter.
- Several of the ten Table 1.2 solutions are named but not yet shown to work — genuinely open until
  their chapters are read (this is a limitation of *Chapter 1 alone*, not necessarily of the book).

### How this relates to this project's objectives

- **Directly reinforces and independently corroborates RESEARCH_RULES.md §0.5/§0.6** (name the loser, theory
  before statistics, feature/mechanism explanation required even for ML) — this is now a *verified*
  (I have actually read the source), not merely remembered-from-training, confirmation. Per §0.12, this
  raises confidence in those sections without requiring any change to them.
- **The production-chain/meta-strategy structure closely parallels RESEARCH_RULES.md §4's own Phase 1–12
  pipeline** (independently arrived at, carried forward in spirit from the v14.0 cycle's own phase
  structure) — both insist on sequential, role-disciplined progression rather than jumping straight to
  strategy-building. Worth a explicit side-by-side comparison at the end of Phase 1, once more of the
  book's own stage boundaries are visible (not resolved now).
- **A concrete, high-value forward pointer**: Chapter 2 (next) is explicitly flagged by the author as
  covering effective futures-roll-adjustment methods — directly relevant to RESEARCH_RULES.md §0.3's blocking
  Phase 2 question about whether the OHLCV corpus bundles multiple contract months per file. Prioritized
  accordingly (see `PHASE1_READING_PROGRESS.md`).

### Comparison with previously read chapters

None yet — this is the first chapter read under v15.0. (The two books fully read under v14.0 — Harris;
Lehalle & Laruelle — are available for cross-reference per RESEARCH_RULES.md §2, but no specific comparison is
forced here; Chapter 1 of AFML did not touch on market-microstructure-specific claims that would create
an overlap worth checking yet.)

### Established methodology vs. opinion vs. practical advice — distinguished explicitly

- **Terminology/definitional** (established by the author's own usage, not yet independently verified
  as "correct" since these are just names): meta-labeling, the "quantamental" approach, the ten-pitfall
  framing.
- **Opinion/advocacy** (rhetorically strong, not evidenced in this chapter): ML's categorical
  superiority over discretionary investing; econometrics as "a primary reason economics and finance
  have not experienced meaningful progress."
- **Practical/organizational advice from practitioner experience** (useful context, not a universal
  proof): the meta-strategy team structure, the five-stage deployment lifecycle.
- **Forward-referenced technical claims, not yet established**: fractional differentiation, the
  triple-barrier method, purging/embargo, combinatorial purged CV, the deflated Sharpe ratio,
  synthetic-data backtesting. **Treated as hypotheses to verify when their chapters are read, not as
  accepted fact** — consistent with §0.12 ranking AFML as an authority on methodology, not an
  unquestionable one.

### Open questions requiring future validation

- **Q1.1**: Do the later chapters' proposed solutions to backtest overfitting (deflated Sharpe,
  probability of backtest overfitting via combinatorial purged CV, synthetic-data backtesting)
  constitute a rigorous *solution*, or a partial *mitigation*? Assess when Ch. 11–16 are read.
- **Q1.2**: Does "find features first via ML, then build an explanatory theory" (this chapter's stated
  sequencing) sit comfortably with RESEARCH_RULES.md §0.6's "every candidate rule or feature must be traceable
  to a stated mechanism... before being tested" (theory *before* looking, in the falsification-first
  sense)? These could be complementary (ML surfaces candidates; theory-first *validation* still
  requires a stated mechanism before trusting any of them) or in tension (if "found via ML, theorized
  after" is read as license to mine first and rationalize second). Needs explicit reconciliation once
  Chapters 6–9 (modeling/feature importance) are read — logged as a genuine open question, not resolved
  by assumption.
- **Q1.3**: Is the $500bn/17% factoid still directionally accurate today, or badly dated (book is from
  2018)? Low priority — not load-bearing, noted only for completeness.

### Research opportunities identified (not implemented — Phase 1 is understanding, not construction)

- **A solo-researcher analogue to AFML's strategist/backtester separation.** The book's organizational
  discipline (don't let the person designing a strategy freely see and react to backtest results,
  because that turns backtesting into undisciplined iteration) has no human-team analogue here, but
  RESEARCH_RULES.md already has the *right building blocks* to substitute for it: mandatory pre-registration
  before looking at a result, a declared and tracked variant budget, and a one-shot holdout touched
  exactly once. **Candidate refinement for the end-of-Phase-1 synthesis**: make this connection
  explicit in RESEARCH_RULES.md — frame the existing pre-registration/variant-budget/holdout discipline
  *specifically* as this project's substitute for AFML's organizational separation of duties, not just
  as a generic "don't p-hack" rule. Not implemented now, flagged for the synthesis.
- **A running features log tied to originating mechanism** (already implied by RESEARCH_RULES.md §0.6 and used
  throughout the v14.0 cycle) should be explicitly re-instantiated for v15.0's OHLCV feature work once
  Phase 3 begins — worth confirming this artifact is planned for, not re-derived from scratch, when
  Phase 3 starts.
- When Phase 2 (corpus audit) begins: read AFML Chapter 2's futures-roll material specifically before
  attempting to resolve RESEARCH_RULES.md §0.3's contract-roll/multiple-months-per-file question — the author
  may supply a ready-made, evidence-backed method rather than requiring one to be invented from scratch.

---

## Chapter 2 — Financial Data Structures

### Core ideas

1. **Four essential types of financial data**: Fundamental (low-frequency, lag-reported, often
   backfilled/reinstated — "extremely regularized... unlikely there is much value left to be
   exploited"); Market (all trading activity — the most abundant, ~10TB/day via FIX, and the type this
   project's corpus is); Analytics (processed/derivative data from any source); Alternative (primary
   information not yet reflected elsewhere — expensive, but the most genuinely unique).
2. **Standard bars — four ways to turn a raw tick stream into a regular table.** **Time bars** (fixed
   interval, e.g. 1 minute) are explicitly and specifically criticized: markets don't process
   information at a constant rate (the hour after the open is far busier than midday or the overnight
   session), so time bars oversample quiet periods and undersample active ones, producing serial
   correlation, heteroscedasticity, and non-normal returns (cites Easley/López de Prado/O'Hara 2011,
   2012). **Tick bars** (every N transactions) sample closer to actual information arrival and are
   empirically closer to IID Normal (Mandelbrot & Taylor 1967; Ané & Geman 2000) but are vulnerable to
   order-fragmentation artifacts (one resting order filled by ten small aggressors registers as ten
   ticks, not one) and to auction-trade outliers. **Volume bars** (every N units traded) avoid the
   fragmentation artifact and are shown empirically even better than tick bars (Clark 1973, on cotton
   futures — a genuine futures example, not just equities). **Dollar bars** (every $X exchanged) are the
   author's preferred general default — robust to a security's price level changing over time (splits,
   share issuance, large trend moves) in a way tick/volume bars are not.
3. **Information-driven bars** — Tick/Volume/Dollar Imbalance Bars (TIB/VIB/DIB) and their Runs-Bar
   counterparts (TRB/VRB/DRB): sample *more frequently exactly when signed order flow diverges from an
   adaptively-estimated expectation* — a direct proxy for "informed trading is arriving right now."
   Threshold is exponentially-weighted and self-adjusting, not fixed. These produce event-synchronized
   (not volume- or time-synchronized) bars.
4. **The ETF trick**: converts any multi-instrument, weight-changing series (a spread, a basket, a
   *rolling futures series*) into a single, continuously-positive "$1 invested" series, so downstream
   code only ever has to reason about one non-expiring cash-like instrument. A single futures contract's
   roll is explicitly treated as a 1-legged special case of this general machinery.
5. **Single Future Roll (§2.4.3)** — a simpler, more direct alternative to the full ETF trick when only
   one futures series needs rolling: build a **cumulative roll-gap series** (at each contract switch,
   the gap = new contract's opening price minus old contract's prior closing price), then subtract that
   cumulative gap from the raw Close/VWAP series to get a continuous, roll-adjusted series. Explicit,
   important caveat: **the adjusted/rolled series is for signal generation and PnL simulation only —
   raw prices must still be used for position sizing and capital consumption**, and a naively-rolled
   series can go *negative* (shown for contracts that sell off while in contango, e.g. cotton or
   natural gas) — the fix is to work in *returns* (rolled price change ÷ **previous raw price**) and
   compound those into a non-negative price-relative series, not to subtract gaps directly on price
   level. Concrete, runnable reference code given (`rollGaps`, `getRolledSeries`), vendor-specific
   (Bloomberg HDF5 field names) but the *algorithm* is vendor-agnostic and directly portable.
6. **Event-based sampling (§2.5) and the CUSUM filter** — don't train an ML model on every bar; sample
   only where something significant just happened (a structural break, an extracted signal, a
   microstructural event), because a classifier asked to predict a rare, large move at a random moment
   has low achievable accuracy, but conditioned on a plausible catalyst it has a much better chance. The
   **CUSUM filter** is presented as the reference event-detector: accumulates deviations from an
   expected value with a zero floor/ceiling and fires (resetting) only once a full run of size `h` is
   observed — explicitly contrasted favorably with Bollinger-band-style triggers, which re-fire
   repeatedly while a series merely hovers near a threshold.

### Assumptions behind the ideas — including one load-bearing tension with this project's current scope

- **All of §2.3's bar types (tick, volume, dollar, and every information-driven variant) require the
  underlying trade-by-trade tick stream to construct.** They cannot be built from pre-aggregated
  1-minute OHLCV bars after the fact — the information about *when within the minute* trades occurred,
  and at what size and sign, is exactly what OHLCV aggregation discards. **This is a direct, structural
  tension with RESEARCH_RULES.md §0.3, which designates 1-minute OHLCV — precisely the "time bar" structure this
  chapter singles out and criticizes by name — as this project's default, no-justification-needed
  dataset.** This is not treated here as evidence that §0.3 is wrong (the chapter's evidence is from
  equities and other futures, not yet verified on MNQ specifically, and §0.3's "simplest dataset
  sufficient for the question" standard is itself a sound, independent principle) — but it is a
  concrete, well-evidenced candidate for the kind of "challenge previous decisions when evidence
  justifies" review the owner has asked for, logged for the end-of-Phase-1 synthesis and detailed in
  `PHASE1_KNOWLEDGE_MAP.md`.
- **The single-future-roll algorithm assumes a continuous raw series spanning each roll date, with both
  the expiring and incoming contract's prices visible around the switch** — exactly the kind of series
  RESEARCH_RULES.md §0.3's still-open Phase 2 audit question needs to determine whether the OHLCV corpus already
  provides, or whether it must be constructed. This chapter supplies a ready, evidence-backed algorithm
  rather than requiring one to be invented from scratch once that audit happens.
- **The CUSUM filter's usefulness is not exclusive to an ML pipeline** — it is equally legitimate as a
  candidate rule-based entry trigger. Framing it as an "ML sampling tool" only would understate its
  relevance under RESEARCH_RULES.md §0.4/§0.5's technique-agnostic stance.

### Supporting evidence presented in this chapter

Substantially stronger than Chapter 1: real, specific, checkable citations (Mandelbrot & Taylor 1967;
Clark 1973 on cotton futures; Ané & Geman 2000; Easley/López de Prado/O'Hara 2011 "The Volume Clock" and
2012 "Flow Toxicity and Liquidity in a High Frequency World"). The mechanism claimed (constant-time
sampling mismatches the actual, uneven rate at which markets process information) is well-reasoned and
falsifiable, not merely asserted. **None of this evidence has yet been verified on MNQ specifically** —
per §0.12, AFML's citations raise this from "one author's opinion" to "a documented empirical regularity
elsewhere," but graduate to "established for this project" only once tested on the owned MNQ data.

### Limitations

- The cited empirical support is from equities (most of Mandelbrot/Taylor, Ané/Geman) and one specific
  futures example (cotton, Clark 1973) — not yet shown to hold for MNQ/Nasdaq-100 futures specifically.
- The triple-barrier method, previewed at the very start of Chapter 3, is explicitly self-described by
  the author as *"an alternative labeling method that I have not found in the literature"* — a personal
  methodological contribution, not established consensus. Worth remembering when it's read in full next
  session: treat as a rank-4 (§0.12) proposal to verify, not a settled industry standard.
- The ETF-trick and roll-gap code snippets are written against Bloomberg-specific field names and HDF5
  storage — directly portable in *algorithm*, not in literal code, to a Databento-sourced corpus.

### How this relates to this project's objectives

- **The single most concrete, actionable finding of this chapter**: the `rollGaps`/single-future-roll
  algorithm is a ready-made candidate method for RESEARCH_RULES.md §0.3's still-open Phase 2 question about the
  OHLCV corpus's contract-roll structure. Read again, closely, once Phase 2's data audit actually
  inspects the raw file structure.
- **The most important tension surfaced so far in Phase 1**: this chapter's own central, evidence-backed
  thesis argues against the exact data structure (time bars) this project defaults to. Logged as a
  high-priority item for the end-of-Phase-1 synthesis, not acted on now — see
  `PHASE1_KNOWLEDGE_MAP.md` for the full framing and a proposed, bounded way to test it empirically
  (constructing volume/dollar bars from the MBO corpus for comparison) without abandoning OHLCV as the
  default.
- The CUSUM filter and event-based sampling generally are a plausible, technique-agnostic building block
  for later entry-trigger research (Phase 5–7) — logged as a research opportunity, not implemented.

### Comparison with previously read chapters

Chapter 1 named several of Table 1.2's ten pitfalls without detail; Chapter 2 is the first chapter to
actually deliver on two of them in full (chronological sampling → the volume clock/dollar bars) with
real citations and runnable code, confirming the book does follow through on its own roadmap rather than
just gesturing at it. No contradictions with Chapter 1 — this chapter's rigor is a level up from Chapter
1's motivational framing, consistent with Chapter 1 itself being explicitly scene-setting.

### Established methodology vs. opinion vs. practical advice

- **Established, cited, checkable**: tick/volume/dollar bars' documented statistical properties relative
  to time bars (real literature, not yet independently verified on MNQ); the roll-gap algorithm as a
  procedural/algebraic construction (correctness is verifiable by inspection, not an empirical claim).
- **Opinion/heuristic**: "fundamental data... unlikely there is much value left to be exploited"; "you
  will recognize a dataset is useful if it annoys your data infrastructure team."
- **Author's own, explicitly-labeled original contribution** (previewed here, detailed next session):
  the triple-barrier method.

### Open questions requiring future validation

- **Q2.1**: Does the tick/volume/dollar-bar statistical advantage over time bars actually hold for MNQ
  specifically? Requires tick-level (MBO) data to even test, since OHLCV cannot construct these bar
  types. High priority — deferred to Phase 2/3 empirical work, not resolved by reading alone.
- **Q2.2**: How much of AFML's downstream machinery (labeling, sample weights, cross-validation) is
  bar-type-agnostic versus implicitly assuming non-time bars? Track this explicitly while reading
  Chapters 3–9, rather than assuming either way.
- **Q2.3**: Does the OHLCV corpus (`data/ohlcv-1m`) need roll-adjustment at all, or does Databento's own
  construction already deliver a continuous front-month series? This is RESEARCH_RULES.md §0.3's own flagged
  Phase 2 blocking question, now sharpened with a concrete candidate method to apply if adjustment turns
  out to be necessary.

### Research opportunities identified (not implemented)

- **Phase 2**: apply the single-future-roll / `rollGaps`-style algorithm to resolve the OHLCV
  contract-roll question, once the corpus audit inspects the actual file structure.
- **Phase 2/3, bounded and well-motivated, not a default-changing decision**: construct volume and/or
  dollar bars from the MBO corpus (which has genuine trade-level granularity) for a subset of days, and
  empirically test — on MNQ itself, not assumed from the cited equities/cotton-futures literature —
  whether AFML's claimed statistical advantages (lower serial correlation, more stable variance,
  closer-to-normal returns) actually materialize. This is exactly the kind of test RESEARCH_RULES.md §0.3's own
  "increase complexity only when research demonstrates clear value" standard calls for, run as a genuine
  test of that standard's applicability to this project rather than an assumption in either direction.
- **Phase 3/9**: reuse this chapter's own suggested validation battery (serial correlation across bar
  types, variance-of-variances across monthly subsets, Jarque-Bera normality) as a ready-made,
  literature-sourced template for evaluating whatever bar type(s) this project ultimately settles on.
- **Phase 5–7**: the CUSUM filter as a candidate, technique-agnostic entry-trigger mechanism — to be
  tested like any other hypothesis, not adopted a priori.

---

## Chapter 3 — Labeling (completed)

### Core ideas

1. **The Triple-Barrier Method, in full.** Labels an observation by whichever of three barriers is
   touched *first*, walking the actual price path (path-dependent, not a terminal-return calculation):
   an upper horizontal barrier (profit-taking), a lower horizontal barrier (stop-loss), and a vertical
   barrier (a maximum holding period, in bars elapsed). Both horizontal barrier widths are set as a
   multiple of an estimated, dynamic volatility target (`trgt`) — never a fixed distance. The author
   enumerates all eight possible on/off configurations and explicitly ranks their realism: **[1,1,1]**
   (all three active — "we would like to realize a profit, but we have a maximum tolerance for losses
   and a holding period") is the standard, most realistic setup; [0,1,1] and [1,1,0] are usable
   partial variants; **[0,0,1] is explicitly named as equivalent to the fixed-time-horizon method** —
   the very approach this same chapter opened by criticizing — and downgraded to "less realistic";
   [1,0,1] and [1,0,0] are flagged as unrealistic (ignoring unrealized losses, or "locked on a losing
   position for years"); [0,1,0] and [0,0,0] are "illogical."
2. **Learning side vs. size.** Without an underlying directional model, horizontal barriers must be
   symmetric (profit-taking and stop-loss are indistinguishable without knowing direction), producing a
   3-class label {-1, 0, 1}.
3. **Meta-labeling, in full.** Given a primary model or rule that already sets the *side* (long/short) —
   from *any* source: ML, econometrics, a technical rule, fundamental analysis, or pure human
   discretionary judgment — build a *secondary* model whose only job is deciding whether to act on that
   call and (via probability) how large to size it, producing a binary {0,1} label. Framed via the
   precision/recall/F1 tradeoff: tune the primary model for high recall (catch most real opportunities,
   accepting many false positives), then let the secondary meta-model filter the false positives,
   raising overall F1. **Four stated benefits**: (a) lets an ML layer sit on top of an interpretable
   "white box" primary model without losing that interpretability; (b) **limits overfitting risk
   because the ML component never decides direction, only size/accept-reject**; (c) enables asymmetric
   strategy structures (different models/features for longs vs. shorts); (d) separates "finding
   opportunities" from "sizing them correctly" as two distinct, separately optimizable skills — "high
   accuracy on small bets and low accuracy on large bets will ruin you."
4. **The Quantamental Way.** Meta-labeling is presented as the general mechanism for combining *any*
   primary signal source — including pure discretionary human judgment — with a disciplined ML
   accept/reject/size layer.
5. **Dropping unnecessary labels.** A practical technique for severe class imbalance: recursively drop
   the rarest class until balance improves or only two classes remain.

### Assumptions behind the ideas — including a second load-bearing, project-specific finding

- **Meta-labeling's overfitting-limiting and F1-improving claims are asserted from the author's
  reasoning and experience, not demonstrated with data or cited in this chapter.** Per §0.12, treat as a
  strong, well-reasoned rank-4 proposal, not yet established for this project — it would need this
  project's own empirical validation (purged CV, out-of-sample testing) before being trusted.
- **The triple-barrier method is path-dependent, exactly like Chapter 2's bar types — but this time the
  path-dependency creates a *specific, concrete problem for this project's default OHLCV granularity*
  that Chapter 2's issue did not.** Chapter 2's bar-construction problem required intra-bar *tick* data,
  which OHLCV simply cannot supply at any resolution. The triple-barrier problem is narrower and does
  not block using OHLCV outright: applying it across *many* 1-minute bars is fine (each 1-minute bar is
  itself just a bar in the path). **But within a single bar, only Open/High/Low/Close are known — not
  the actual intra-bar order of events. If both the stop and the target fall inside the same bar's
  High-Low range, OHLCV alone cannot tell us which was struck first.** This is a well-known, general
  backtesting ambiguity, and **RESEARCH_RULES.md §0.4 already anticipates exactly this class of problem in the
  abstract** ("any fill assumption is an approximation... a best-case/worst-case bracket on the fill
  price... not silently assumed away"). This chapter supplies the first concrete, specific instance
  where that general principle must actually be operationalized: **any Phase 7/9 backtest using the
  triple-barrier method on `data/ohlcv-1m` must define and report a same-bar-barrier-collision
  resolution convention (e.g., report both the best-case-first and worst-case-first outcome, per
  §0.4's existing bracket requirement) rather than silently assuming one barrier "obviously" won.**
  Logged as a concrete Phase 7 design requirement, not implemented now.

### Supporting evidence presented in this chapter

Different in character from Chapter 2: the triple-barrier method and meta-labeling are both **explicitly
self-attributed original contributions** ("an alternative labeling method that I have not found in the
literature"; "no book or paper has so far discussed this common problem... I call this problem
meta-labeling"). The surrounding evaluation framework (confusion matrix, precision, recall, F1, ROC) is
standard, established ML methodology, not original — the author is applying well-known evaluation tools
to his own proposed labeling technique, not inventing the evaluation tools themselves.

### Limitations

- No backtest or empirical citation in this chapter substantiates meta-labeling's central claims —
  reasoning-based, not yet evidence-based, within Chapter 3 itself.
- The "quantamental way" section's discussion of monitoring discretionary PMs' sleep, weight, and
  psychological state as meta-labeling features is explicitly self-flagged by the author as speculation
  ("Perhaps none of these factors affect discretionary PMs... my guess is that this is not the case") —
  correctly read as opinion, not evidence, and not relevant to this project (no discretionary PM
  involved), noted only for completeness of the fact/opinion discipline.
- The printed `dropLabels` code snippet uses Python 2 print syntax (`print 'dropped label', ...`) — a
  trivial, mechanical porting note only, relevant if this project ever adapts the snippet directly.

### How this relates to this project's objectives

- **Major, confidence-raising convergence**: the triple-barrier method's realistic [1,1,1] configuration
  — a volatility-scaled profit target, a volatility-scaled stop-loss, and a maximum holding period, with
  the fixed-time-horizon-only configuration explicitly downgraded as "less realistic" — is essentially a
  formalized, ML-labeling-oriented restatement of exactly the exit structure RESEARCH_RULES.md §0.1 ("the market
  determines the stop") and §0.2 ("trade management discovered per mechanism") already require. This is
  an independent, rank-4-authority (§0.12) validation of a principle this project committed to before
  this reading, not something borrowed from it.
- **A strong, concrete candidate architecture for Phase 5–9**: meta-labeling offers a natural way to
  satisfy RESEARCH_RULES.md §0.5's "no default toward or away from ML" stance simultaneously with §0.6's "name
  the loser" — a mechanism-first, explainable primary signal (satisfying §0.6) paired with an ML-based
  secondary accept/size filter (using ML only where it plausibly helps, per §0.5), rather than treating
  "rule-based vs. ML" as a single binary choice for the whole strategy. Logged as a research opportunity,
  not a decision — still subject to full validation (purged CV, deflated Sharpe, this project's own
  empirical test) before adoption.
- **A concrete, actionable Phase 7 requirement**: define the same-bar barrier-collision resolution
  convention (best/worst-case bracket) before any OHLCV-based triple-barrier backtest is trusted.

### Comparison with previously read chapters

Direct, explicit integration with Chapter 2: the CUSUM-filter-sampled timestamps from §2.5.2.1 are the
`tEvents` fed into this chapter's `getEvents`/triple-barrier machinery — confirms the book's own claim
that each chapter builds on the last, and that the two chapters' techniques are designed to compose, not
stand alone.

### Established methodology vs. opinion vs. author's own contribution

- **Established, not original**: the precision/recall/F1/confusion-matrix/ROC evaluation framework.
- **Author's own, explicitly-labeled original contribution** — strong reasoning, not yet
  independently evidenced: the triple-barrier method, meta-labeling.
- **Explicitly self-flagged speculation**: the PM-biometric-monitoring illustration in the quantamental
  section.

### Open questions requiring future validation

- **Q3.1**: Does meta-labeling's claimed overfitting-limiting and F1-improving property actually hold
  when tested on this project's own MNQ research? Not evidenced in this chapter — open until Phase 5+.
- **Q3.2**: How should this project resolve the "both barriers touched within one OHLCV bar" ambiguity —
  best/worst-case bracket, a conservative assume-worst convention, or something else? A concrete Phase 7
  design question the book itself does not address for bar-level (as opposed to tick-level) data.

### Research opportunities identified (not implemented)

- **Phase 5–9**: evaluate meta-labeling (mechanism-first primary signal + ML-based secondary accept/size
  filter) as a candidate strategy architecture — a natural technique-agnostic bridge between RESEARCH_RULES.md
  §0.5 and §0.6, to be tested like any other hypothesis, not adopted by default.
- **Phase 7**: design and document the same-bar barrier-collision resolution convention before any
  triple-barrier backtest on OHLCV data is trusted.
- **Phase 5**: consider the triple-barrier method itself as a candidate default labeling scheme for
  identifying "what a good entry looks like" in historical data during hypothesis testing, independent of
  whether the eventual live strategy uses ML at all — it directly operationalizes RESEARCH_RULES.md's own
  market-determines-the-stop philosophy. Subject to the same validation standard as any other technique.

---

## Chapter 4 — Sample Weights

### Core ideas

1. **The overlapping-outcomes problem.** Path-dependent labels (like the triple-barrier method) routinely
   overlap in time: label `y_i` and `y_j` both depend on a shared return whenever their determination
   windows intersect. This breaks the IID assumption almost all ML theory — and, more broadly, most
   significance-testing theory — relies on. The "spilled blood samples" analogy: patient 10's tube also
   contains blood from patients 1–9, and the contamination pattern is itself unknown and non-deterministic.
2. **Restricting the bet horizon to eliminate overlap is explicitly rejected as "a terrible solution"** —
   it would force feature-sampling frequency down to match the label horizon (e.g., monthly labels would
   need monthly-only sampling), destroying most of the data's value. Overlap must be *corrected for*, not
   engineered away.
3. **Concurrency and average uniqueness.** For each bar `t`, count how many labels are simultaneously "in
   flight" (`c_t`); a label's uniqueness at `t` is `1/c_t`, and its average uniqueness over its own
   lifespan is a score in (0, 1] measuring how exclusive its information really is. **Explicit, important
   leakage argument, stated directly**: computing this requires each label's *eventual* outcome time
   (future information relative to the feature), but the author argues this is not leakage, because
   average uniqueness is used only as a *training-time sample weight*, never as a predictive feature and
   never touching the test set.
4. **Bagging and uniqueness.** Naive bootstrap-with-replacement assumes IID; under heavy overlap (mean
   uniqueness ≪ 1), it massively oversamples redundant information — bagged trees end up as near-copies of
   one overfit tree, *and* out-of-bag accuracy becomes badly inflated (out-of-bag samples end up too similar
   to in-bag ones) — explicitly flagged as feeding directly into Chapter 7's treatment of cross-validation
   under non-IID data.
5. **Three solutions, ranked.** (1) Drop overlapping outcomes before bootstrapping — explicitly **not**
   recommended (extreme information loss from partial overlaps). (2) Cap the bootstrap sample fraction at
   the mean uniqueness (`max_samples` in sklearn's `BaggingClassifier`) — usable, but random forests don't
   expose this parameter. (3) **Sequential bootstrap** (the author's preferred solution): draw with an
   adaptively-updated probability that penalizes further draws overlapping with what's already been drawn.
   Demonstrated with a worked numerical example and a Monte Carlo experiment: median average uniqueness
   rises from ~0.6 (standard bootstrap) to ~0.7 (sequential), an ANOVA-significant difference — a real,
   quantified (if synthetic/simulated) empirical demonstration within the chapter itself, a step up in
   evidentiary standing from Chapter 3's purely reasoning-based claims.
6. **Return attribution.** Weight each observation by the magnitude of the (log) return attributable to
   it, apportioned across however many labels were concurrently "in flight" along its path — larger,
   more-exclusively-attributable moves matter more for training. Neutral/near-zero-return cases don't fit
   this scheme; the chapter again recommends dropping them (consistent with Ch.3's `dropLabels`).
7. **Time decay.** Newer observations should generally matter more ("markets are adaptive systems," citing
   Lo 2017, *Adaptive Markets*) — but decay is applied over **cumulative uniqueness, not raw chronological
   time**, specifically because chronological decay would unfairly punish periods with many redundant,
   closely-overlapping observations. A piecewise-linear decay parameter `c`: `c=1` no decay; `0<c<1` decays
   but always stays positive; `c=0` decays exactly to zero at the oldest point; `c<0` gives the oldest
   fraction of the data *zero* weight (effective exclusion).
8. **Class weights** (distinct from sample weights): correct for label-frequency imbalance so a rare-but-
   important class (the chapter's example: flash-crash-style events) isn't treated as noise by a classifier
   optimizing overall accuracy. `class_weight='balanced'` is the recommended default absent a reason to
   favor one class; `'balanced_subsample'` for bagging specifically.

### Assumptions behind the ideas — and a second, general-purpose (not ML-specific) finding

- Much of this chapter's specific machinery (sklearn's `BaggingClassifier`, `class_weight`) is written for
  an ML-classifier pipeline. **But the underlying statistical problem — overlapping, non-IID observations
  inflating apparent evidence — is not ML-specific at all.** It applies equally to *any* trade-level
  significance claim this project might make (e.g., "mechanism X shows a significant edge, n=200 trades")
  if those trades' outcome windows overlap in time, which they will under path-dependent exits or clustered
  signal firing. **RESEARCH_RULES.md §0.5 already carries language about "effective, not raw, sample size" and
  autocorrelated trades overstating evidence** — this chapter is where that requirement is actually
  grounded, with concrete, implementable machinery (the concurrency count and average-uniqueness
  calculation) that generalizes well beyond ML sample-weighting to *any* significance test this project
  runs, regardless of whether the eventual strategy is ML-based, statistical, or purely rule-based. This is
  logged as a high-value, technique-agnostic finding, not just an ML footnote.
- **The "future information as a training weight is not leakage" argument is a subtle claim worth
  independent scrutiny**, not passive acceptance. Per §0.12 (sound statistical reasoning outranks a
  specific AFML recipe if they'd ever conflict): the *reasoning* — using information about how a label
  formed to *weight* its importance during training, versus using it to *predict* the label, are different
  things — appears sound on its face, but should be re-derived and checked carefully by this project itself
  before being relied on in Phase 5+, not simply trusted because a rank-4 source asserts it.

### Supporting evidence presented in this chapter

Stronger than Chapter 3: real citations (Rao et al. 1997 on sequential resampling, which the author notes
does *not* directly apply to the financial case and had to be adapted; King & Zeng 2001 on rare-events
logistic regression; Lo 2017's *Adaptive Markets* for the market-adaptivity motivation behind time decay).
The sequential-bootstrap method itself is presented with the author's own quantified Monte Carlo validation
(median uniqueness 0.6 → 0.7, ANOVA-significant) — evidence generated and shown within the book, not merely
asserted, though it is a synthetic simulation, not a test on real financial (or MNQ) data.

### Limitations

- The Monte Carlo demonstration validates the sequential-bootstrap *algorithm* in the abstract (random
  synthetic label spans), not on any real financial dataset — it shows the method does what it claims to do
  mathematically, not that it improves any actual trading-model outcome.
- Sklearn-specific implementation details (`BaggingClassifier`'s `max_samples`, `class_weight` bugs) are
  version/library-specific asides, not evergreen facts — noted, not load-bearing.

### How this relates to this project's objectives

- **The chapter's most important contribution to this project is general, not ML-specific**: a concrete,
  implementable way to compute an *effective sample size* for overlapping, path-dependent trade outcomes —
  directly operationalizing RESEARCH_RULES.md §0.5's existing "effective, not raw, sample size" and "autocorrelated
  trades overstate evidence" language, which was previously a principle without a concrete method attached.
  Logged as a research opportunity for Phase 5's statistical-testing design, independent of modeling
  technique.
- The "decay by cumulative uniqueness, not chronological time" insight is directly relevant to any future
  walk-forward or recency-weighting design (Phase 8/10), even outside a formal ML pipeline.
- The class-weight concern (don't let rare, critical events be treated as noise) is ML-specific machinery
  but a general risk-management point worth carrying into Phase 6 (regime discovery) and Phase 9
  (backtesting): tail/rare events must be examined explicitly, not averaged away.

### Comparison with previously read chapters

Direct continuity: builds on Chapter 3's `events['t1']` object; explicitly forward-references Chapter 6
(bagging/random forests) and Chapter 7 (cross-validation under non-IID data) for the two problems (bagging
inefficiency, inflated out-of-bag accuracy) this chapter's uniqueness machinery is designed to feed into —
confirms, again, the book's cumulative, sequential structure.

### Established methodology vs. opinion vs. author's own contribution

- **Established, general statistics**: bootstrap theory, the general risk of bagging under non-IID
  observations.
- **Author's own construction, with an in-chapter quantified demonstration** (stronger standing than a bare
  assertion, still not validated on real MNQ data): the specific average-uniqueness formulation and the
  financial sequential-bootstrap algorithm.
- **Practical/heuristic defaults**: dropping neutral labels; `class_weight='balanced'`.

### Open questions requiring future validation

- **Q4.1**: Is the "future information as a training-time sample weight is not leakage" argument fully
  sound for this project's eventual use? Re-derive and verify independently before relying on it in Phase
  5+, per §0.12's statistical-reasoning-outranks-a-specific-recipe rule.
- **Q4.2**: How exactly should concurrency/average-uniqueness-style effective-sample-size correction be
  applied to this project's own Phase 5 significance testing, independent of modeling technique? Concrete,
  open design question — not resolved by reading alone.

### Research opportunities identified (not implemented)

- **Phase 5**: adapt the concurrency-count / average-uniqueness machinery as a general effective-sample-size
  correction for *any* trade-level or signal-level significance test this project runs — not an ML-only
  tool. Directly operationalizes RESEARCH_RULES.md §0.5's existing principle with concrete, implementable code.
- **Phase 8/10**: consider decaying historical weight by cumulative uniqueness rather than raw chronological
  time in any walk-forward or recency-weighting design.
- **Phase 6/9**: explicitly examine rare/tail scenarios rather than averaging them away, in the spirit of
  this chapter's class-weight concern, even if the eventual approach is not ML-based.

---

## Chapter 5 — Fractionally Differentiated Features

### Core ideas

1. **The stationarity-vs-memory dilemma.** Standard integer differencing (e.g., log-returns, `d=1`) makes
   a price series stationary but destroys long-range "memory" — the dependence of a value on its distant
   history — that carries predictive information. Raw prices (`d=0`) keep full memory but are
   non-stationary, violating standard inferential assumptions. Neither extreme is necessarily correct; the
   right amount of differencing may be some **fractional** `d` strictly between 0 and 1.
2. **Fractional differentiation, formally.** Generalizes the integer difference operator `(1-B)^d` to real
   `d` via the binomial series. For integer `d`, the weight sequence cuts off exactly at lag `d` (memory is
   cancelled beyond that point — this is why returns have a hard memory cutoff at 1 lag). For non-integer
   `d`, weights decay toward zero **without ever fully vanishing** — long memory is preserved, just
   attenuated, rather than abruptly erased.
3. **Two implementations.** "Expanding window" fracdiff uses all available history but produces a
   documented **negative-drift artifact** because the window keeps growing. **Fixed-Width Window Fracdiff
   (FFD)** — again explicitly the author's own named, novel contribution — truncates the weight series once
   its magnitude falls below a threshold `τ`, giving a **constant-width** window and avoiding the drift
   artifact, producing "a driftless blend of level plus noise... stationary."
4. **Empirical validation — the strongest evidentiary standing of any chapter read so far.** On E-mini S&P
   500 futures log-prices (rolled via Chapter 2's ETF trick): the raw series has an ADF statistic of −0.34
   (non-stationary; the 95%-confidence critical value is −2.86); standard returns (`d=1`) have an ADF of
   −46.9 (extremely stationary) but only **0.03 correlation with the original series** — virtually all
   memory destroyed. **At `d≈0.35`, the ADF statistic crosses the stationarity threshold while correlation
   with the original series remains 0.995** — stationarity achieved while preserving nearly all memory.
   **Extended to 87 of the most liquid global futures contracts** (Table 5.1: currencies, commodities,
   rates, equity indices): every one achieves stationarity at `d<0.6`, and most at `d<0.3` — meaning
   standard return-based (`d=1`) analysis over-differences essentially every liquid futures market tested.
   This is real, broad, multi-market empirical evidence, not reasoning alone.
5. **A concrete, practical recipe** is given: (1) cumsum the series (guarantees some differencing is
   needed), (2) compute FFD(d) across `d∈[0,1]`, (3) find the minimum `d` whose ADF p-value falls below 5%,
   (4) use that FFD(d) series as the feature.

### Assumptions behind the ideas

- This technique is specifically for **series with memory that need detrending for stationarity** — most
  naturally price levels (or other price-derived series), not already-stationary quantities like volume or
  order-flow imbalance ratios. Scope this correctly when applied in Phase 3: it's a tool for *some* features
  (price-level-derived ones), not a blanket transformation for every feature.
- The 87-instrument validation table does not include MNQ, NQ, or even ES's *current* data vintage — it is
  broad and diverse evidence that the phenomenon is common across liquid futures generally, which raises
  reasonable prior confidence, but per §0.12 this remains "documented elsewhere" until independently checked
  on this project's own MNQ series.
- "Minimum `d` that passes a stationarity test" is a reasonable default criterion, not a proven-optimal one
  for predictive power specifically — it targets passing an ADF test, not maximizing downstream forecast
  quality. Worth treating as a starting point to test against alternatives (e.g., choosing `d` to maximize a
  validated model's out-of-sample performance instead), not copied uncritically.

### Supporting evidence presented in this chapter

The strongest of any chapter so far: a specific, well-documented empirical result on real E-mini S&P 500
futures data (ADF statistics and correlation, both reported with concrete numbers), extended to a
robustness table across 87 diverse, liquid global futures contracts. The underlying mathematical theory
(Hosking 1981) is a real, independent academic citation predating and unconnected to the author, and the
author explicitly notes the follow-on literature is thin (eight papers, nine authors, before this book) —
an honest, checkable claim about the state of the field, not an overstatement of consensus.

### Limitations

- Not yet verified on MNQ specifically, nor on the current 2020–2025 data vintage this project actually
  owns — the 87-instrument table's data vintage is unstated precisely but predates the book's 2018
  publication.
- The FFD implementation as printed truncates the weight series by a fixed magnitude threshold `τ`, which
  interacts with how much history is "used" per point — practical window-length implications for 1-minute
  OHLCV bars (as opposed to the book's own dollar-bar or daily examples) are not addressed and would need
  Phase 3 verification.

### How this relates to this project's objectives

- **A strong, well-evidenced, concrete candidate feature-engineering technique for Phase 3**, applicable
  regardless of which downstream modeling technique (ML, statistical, or rule-based-with-statistical-
  backing) Phase 5+ ultimately uses — fractional differentiation offers a validated way to gain stationarity
  without the severe memory loss plain returns cause.
- **Confirms, for a third time, that the book follows through on its own Chapter 1 roadmap** — Table 1.2's
  pitfall #4 (integer differentiation → fractional differentiation, Ch.5) is now fully substantiated with
  real evidence, not just named.
- **A cheap, well-defined, high-value early empirical test for Phase 2/3**: does MNQ's own price series show
  the same "stationarity achieved at `d`≈0.3–0.6 with memory almost fully preserved" property found broadly
  across the 87-future sample? This is inexpensive to run and would either strengthen or specifically qualify
  this chapter's applicability to this project's own instrument.

### Comparison with previously read chapters

Direct, explicit integration: the chapter's own worked example reuses Chapter 2's ETF-trick roll-adjustment
on the E-mini S&P 500 series. **Exercise 5.6 explicitly chains together CUSUM-filter sampling (Ch.2) →
triple-barrier labeling (Ch.3) → sequential-bootstrap/uniqueness-weighted sampling (Ch.4) → fractionally-
differentiated features (Ch.5) into one combined pipeline** — the clearest confirmation yet that Part 1's
four chapters are designed as one composable feature/label-construction pipeline, not four independent
techniques. This is a useful reference pipeline shape for Phase 3 design, adapted for OHLCV-bar granularity
where the tick-level pieces (CUSUM on ticks, dollar bars) would need bar-level analogues per the Tension #1
discussion already logged.

### Established methodology vs. opinion vs. author's own contribution

- **Established, independently sourced**: the mathematical foundation of fractional differencing (Hosking
  1981), predating and independent of the author.
- **Author's own contribution, here backed by strong in-book empirical evidence** (a step up from Chapters
  3–4's reasoning-only or synthetic-Monte-Carlo standing): the Fixed-Width Window (FFD) implementation and
  the 87-instrument over-differentiation finding.
- **Reasonable default, not proven optimal**: the "minimum d passing a 5% ADF test" selection recipe.

### Open questions requiring future validation

- **Q5.1**: Does MNQ's own price series exhibit the same stationarity-with-memory-preservation property at
  `d`≈0.3–0.6 found broadly across the 87-future sample? High-value, cheap, concrete test for Phase 2/3.
- **Q5.2**: Is "minimum d passing a stationarity test" the right selection criterion, or would optimizing
  `d` directly for downstream predictive/validated performance do better once a specific hypothesis exists?
  Open design question for Phase 3/5.

### Research opportunities identified (not implemented)

- **Phase 2/3**: run the FFD(d)/ADF-test procedure on MNQ's own OHLCV close-price series as an early, cheap
  validation of whether this chapter's broad empirical finding transfers to this project's instrument.
- **Phase 3**: prefer the fixed-width window (FFD) implementation over the expanding-window version if
  fractional differentiation is used, given the latter's documented negative-drift artifact.
- **Phase 3**: evaluate Exercise 5.6's chained pipeline (event sampling → path-dependent labeling →
  uniqueness-weighted sampling → fractionally-differentiated features) as a candidate end-to-end template,
  adapted for OHLCV-bar granularity.

---

## Part 1 ("Data Analysis," Chapters 2–5) — interim synthesis

Part 1 is now complete. Two threads run through all four chapters and are worth holding together rather
than only as separate chapter notes:

1. **A real, load-bearing tension for this project (Tension #1, `PHASE1_KNOWLEDGE_MAP.md`)**: nearly all of
   Part 1's most evidence-backed techniques (dollar/volume/information-driven bars in Ch.2; fractional
   differentiation's own validation set in Ch.5) were developed and tested on tick-level or otherwise finer-
   than-OHLCV data. This project's default dataset is 1-minute time bars — the specific structure Ch.2
   argues against. This does not invalidate RESEARCH_RULES.md §0.3's OHLCV-default choice, but it does mean several
   of Part 1's specific techniques (bar construction especially) cannot be applied as described without
   either adaptation to bar-level data or a deliberate, bounded excursion into the MBO corpus.
2. **A consistent pattern of convergence with RESEARCH_RULES.md's existing principles**, found independently and
   repeatedly: "name the loser" (Ch.1), the triple-barrier method's realistic exit structure (Ch.3, matches
   §0.1/§0.2), and the effective-sample-size machinery (Ch.4, sharpens §0.5). None of these required a
   framework change; all raised confidence in decisions already made under v14.0/v15.0 for independent
   reasons — plus **a composable pipeline shape**, made explicit by Ch.5's Exercise 5.6: event-based sampling
   → path-dependent labeling → non-IID-aware sample weighting → stationarity-preserving feature
   transformation. This is a legitimate candidate template for Phase 3's OHLCV research-engine design, not a
   decision made here — subject to the same validation standard as everything else once Phase 3 begins.

No RESEARCH_RULES.md changes have been made based on Part 1's findings — per the owner's explicit instruction, the
candidate-refinement list in `PHASE1_KNOWLEDGE_MAP.md` is evaluated cumulatively across the whole corpus at
the end of Phase 1, not chapter by chapter or part by part.

---

## Chapter 6 — Ensemble Methods (Part 2, "Modelling," opens here)

### Core ideas

1. **The bias-variance-noise decomposition** is the chapter's organizing frame: MSE = bias² + variance +
   irreducible noise (σ²ε). Ensemble methods exist to reduce bias and/or variance; they cannot reduce the
   noise floor. This gives a precise vocabulary for "underfit" (high bias) vs. "overfit" (high variance).
2. **Bagging (bootstrap aggregation)**: draw N training sets by sampling with replacement, fit N estimators
   independently (parallelizable), average (or majority-vote) the forecasts. The derived variance formula,
   V = σ̄²(ρ̄ + (1−ρ̄)/N), is the chapter's single most important result: bagged variance floors at σ̄²ρ̄ as
   N→∞ — **bagging only helps to the extent the base estimators' forecasts are decorrelated (ρ̄ < 1).**
   This is precisely why Chapter 4's sequential bootstrap exists: it is not a separate technique bolted on
   for its own sake, it is the mechanism that keeps ρ̄ down when observations are non-IID.
3. **Bagging improves accuracy too, not just variance**, via a majority-vote binomial argument: if the
   individual classifier's accuracy p exceeds 1/k (k = number of classes), majority voting over N such
   classifiers exceeds p, and the improvement compounds with N. But — critically — **bagging cannot rescue
   a classifier with p ≤ 1/k**; poor learners stay poor, just with lower variance. This sets up the chapter's
   central financial-application caveat below.
4. **Random Forest** = bagging over decision trees + a second randomization layer (random feature subsampling
   per node split), specifically to further decorrelate trees (push ρ̄ down further than bagging alone).
   Same variance-only benefit and same failure mode as bagging: redundant (non-IID, low-uniqueness)
   observations drive ρ̄→1 and RF overfits just like an un-bagged tree would. Five concrete sklearn-level
   mitigations are given, of which the two that matter for this project are: (a) set `max_samples` to the
   average uniqueness (avgU) computed via Chapter 4's machinery, and (b) replace standard bootstrap with the
   sequential bootstrap of Chapter 4 directly. **This is Chapter 4's output being consumed as Chapter 6's
   input** — the clearest concrete evidence yet that Part 1's techniques are prerequisites for Part 2's,
   not independent options.
5. **Out-of-bag (OOB) accuracy is unreliable in financial applications** and is flagged explicitly, twice
   (§6.3.3, §6.4): redundant/overlapping observations make bagged samples "virtually identical" to their
   out-of-bag counterparts, inflating OOB accuracy relative to genuine out-of-sample performance. The
   remedy given is procedural, not just cautionary: use `StratifiedKFold(shuffle=False)` (no shuffling
   before partitioning) and ignore OOB accuracy entirely — shuffling before a k-fold split on overlapping
   financial observations reintroduces the same leakage OOB already suffers from.
6. **Boosting (AdaBoost sketch)**: sequential fitting, weight observations up when misclassified, weighted
   average of learners by their accuracy. Reduces *both* bias and variance (unlike bagging, which only
   reduces variance) — but at the cost of higher overfitting risk, and it cannot be parallelized.
7. **The chapter's direct, stated preference: bagging over boosting for financial applications** —
   reasoned, not just asserted: overfitting is the dominant risk in finance because of low signal-to-noise
   ratio, bagging targets exactly that risk, boosting targets underfitting (a comparatively minor concern
   here) while actively raising overfitting risk. This is presented as an argued position, not a proof.
8. **Bagging for scalability**: a secondary, purely engineering use — wrap a base estimator that doesn't
   scale well (e.g., SVM) with tight early-stopping (`max_iter`, `tol`), then bag many of them in parallel.
   Framed as a practical technique, not a statistical result.

### Assumptions

- The bias-variance-noise decomposition assumes a fixed true function f[x] + i.i.d.-mean-zero noise —
  standard statistical learning theory, not finance-specific, and not defended further (correctly treated
  as background knowledge the reader already has, consistent with the chapter's opening line: "the
  assumption is that you have already used these approaches").
- The majority-vote accuracy argument assumes the N base classifiers are independent — the same
  independence assumption bagging's variance reduction needs, and the same one financial data violates by
  default. The chapter is explicit that this is the load-bearing assumption throughout, not hidden.
- The "bagging > boosting for finance" recommendation assumes overfitting dominates underfitting as the
  practical risk — reasonable given the low-signal-to-noise framing established since Chapter 1, but stated
  as the author's judgment ("it could be argued that...") rather than derived or empirically demonstrated
  in this chapter specifically.

### Supporting evidence

- The variance-reduction formula (§6.3.1) is derived algebraically from first principles within the
  chapter — this is proof, not citation.
- The majority-vote accuracy claim (§6.3.2) is likewise derived (a binomial-tail argument) and illustrated
  with a concrete numeric example and a runnable code snippet (Snippet 6.1).
- The OOB-inflation claim (§6.3.3) is reasoned from the mechanics of sampling-with-replacement under
  redundant observations — a direct, logical extension of Chapter 4's own concurrency/uniqueness argument,
  not a new independent empirical study. No new financial dataset is used in this chapter; unlike Chapter 5
  (87-future validation) or Chapter 3/4 (worked E-mini examples), Chapter 6 is purely conceptual/derivational,
  with sklearn-level implementation guidance rather than an applied empirical result.
- The bagging-vs-boosting preference is not empirically tested in this chapter at all — it is argued from
  the general properties established earlier in the same chapter (variance vs. bias reduction) plus the
  low-signal-to-noise premise carried over from Chapter 1. This should be flagged as reasoned opinion, not
  an empirically demonstrated result specific to this project's instrument or dataset.

### Limitations

- No financial worked example accompanies this chapter (contrast with Ch.2-5, each of which had at least
  one). The RF/bagging-overfitting discussion is illustrated with sklearn parameter names, not with data.
- The chapter's claims are about bagging/RF/boosting *in general*; nothing here is MNQ-specific,
  OHLCV-specific, or validated against this project's own data. Per RESEARCH_RULES.md's authority hierarchy
  (§0.12, rank 4: "established financial ML methodology," deferring to ranks 1-3), this chapter's content
  is background methodology to be drawn on if and when a specific hypothesis calls for an ML model — not
  itself a claim requiring independent verification the way an empirical finding (e.g., Ch.5's FFD result)
  would.
- The chapter does not address what happens when p ≈ 1/k *and* the true edge is genuinely weak but real
  (the likely financial regime under this project's own low-signal-to-noise premise) — it only addresses
  the two clean cases (p > 1/k: bagging helps; p ≤ 1/k: bagging can't rescue it). The boundary case (a weak,
  near-1/k classifier that bagging modestly, not dramatically, improves) is left unaddressed, and is exactly
  the case this project would likely be operating in if a classification-style ML approach were ever used.

### How this relates to project objectives

- **Directly operationalizes RESEARCH_RULES.md §0.5** ("Modeling Technique — Rules, Statistics, or ML, Determined
  by Research... López de Prado's Standards Apply Regardless"). If and when a hypothesis in this project
  ever calls for a classifier (e.g., predicting continuation/reversal direction as a meta-label on top of
  a rule-based signal, per AFML's own meta-labeling framing from Ch.3), this chapter supplies the concrete,
  literature-grounded reasoning for *why* bagging/RF would be preferred over boosting in a low-signal-to-
  noise financial context, and *how* to avoid the specific overfitting trap (OOB inflation, ρ̄→1 from
  redundant labels) that this project's own data (overlapping-outcome bars, per Chapter 4's concurrency
  concept) would otherwise walk straight into.
- **Directly connects to RESEARCH_RULES.md §0.5's "effective, not raw, sample size" principle and Chapter 4's
  Convergence #2**: the `max_samples=avgU` and sequential-bootstrap RF fixes are the first *concrete,
  actionable* consumption of Chapter 4's uniqueness/concurrency machinery seen so far — not just a
  diagnostic for significance testing, but a parameter that would need to be set correctly if this
  project's research ever produces a tree-ensemble model trained on labeled OHLCV bars.
- **Reinforces, rather than resolves, Q1.2** (does "features first, theory after" sit comfortably with
  RESEARCH_RULES.md's theory-before-testing discipline?). This chapter is pure technique — it says nothing about
  *which* features or *why* a given mechanism should predict the label, and explicitly assumes that
  question is already settled elsewhere. It neither supports nor undermines Q1.2; it simply confirms
  Part 2 is about model-fitting mechanics conditional on already having a theory-grounded feature/label
  set, which is consistent with (not contrary to) RESEARCH_RULES.md's own ordering (features derived from
  mechanisms first, per §0.6 "name the loser," modeling technique chosen after).

### Comparison with previously read chapters

- **Direct technical dependency on Chapter 4**: the `avgU`/sequential-bootstrap RF fixes are not a new
  idea — they are Chapter 4's concurrency/uniqueness output plugged directly into Chapter 6's bagging
  variance formula. This is the first chapter in Part 2 and it already reaches back into Part 1's
  machinery, reinforcing the "Part 1 is a prerequisite toolkit, not an independent set of techniques"
  reading from the Part 1 interim synthesis above.
- **Contrast in evidentiary style with Chapters 2-5**: Chapters 2, 3, and 5 each grounded their central
  claims in either a worked financial example or (Ch.5) a broad multi-instrument empirical study. Chapter
  6 is the first chapter so far that is purely derivational/expository, with no financial data of its own.
  This doesn't weaken the chapter's claims (bias-variance decomposition and the bagging variance formula
  are standard, provable statistical results, not claims needing empirical financial validation) but it
  does mean this chapter contributes *general-purpose modeling knowledge* to the corpus rather than a
  finding specific to MNQ or to this project's OHLCV corpus — an important distinction to keep for the
  end-of-Phase-1 synthesis, since not every chapter's content is the same *kind* of claim.
- **Consistent with the "name the loser" / theory-first discipline** established in Ch.1 and reinforced by
  every chapter since: this chapter is explicit that ensemble methods are a way to combine already-
  identified weak learners, not a way to discover what to learn from in the first place. No tension with
  RESEARCH_RULES.md logged here.

### Established methodology vs. opinion vs. author's own contribution

- **Established, independent of the author**: the bias-variance-noise decomposition (standard statistical
  learning theory), bagging (Breiman 1996, not this author's invention), Random Forest (Breiman 2001),
  boosting/AdaBoost (Kearns & Valiant 1989, Schapire 1990, Freund & Schapire), Condorcet's Jury Theorem
  reference. The chapter is explicit and properly attributed throughout — this is a synthesis/pedagogical
  chapter, not a claim of original technique.
- **Author's own contribution**: connecting Chapter 4's uniqueness/concurrency machinery specifically to
  RF's `max_samples` and bootstrap-replacement parameters as an overfitting fix for financial data — this
  is the chapter's one genuinely novel-to-this-book synthesis, bridging general ML theory and this book's
  own non-IID sampling framework.
- **Opinion / practitioner judgment, explicitly hedged by the author's own language** ("it could be
  argued that..."): the bagging-over-boosting preference for financial applications. Per RESEARCH_RULES.md's
  authority hierarchy, this is rank-4 (established FML methodology) content that itself reads as
  reasoned opinion rather than proven result — worth remembering as an input to weigh, not a rule to
  adopt, if/when this project ever needs to choose between bagging- and boosting-style models.

### Open questions requiring future validation

- **Q6.1**: If this project ever uses a tree-ensemble classifier (e.g., a meta-labeling model per Ch.3's
  framing), does setting `max_samples` to the OHLCV-bar-level average uniqueness (adapted from Ch.4's
  concurrency machinery) measurably reduce the OOB-vs.-true-out-of-sample accuracy gap on this project's
  own data, relative to standard bootstrap? A concrete, testable Phase 3/5 question once any ML modeling
  begins — currently hypothetical since no ML model has been proposed yet.
- **Q6.2**: Is the bagging-over-boosting preference actually correct for MNQ 1-minute OHLCV data
  specifically, or is boosting's bias-reduction more valuable than its overfitting risk in this particular
  low-frequency, comparatively low-noise (relative to tick data) setting? The author's reasoning is
  general: this project's own corpus wasn't the basis for it.

### Research opportunities identified (not implemented)

- **Phase 3/5 (conditional on ML ever being used)**: if a classifier-style hypothesis test is ever run
  (e.g., meta-labeling a rule-based signal's direction), use bagging/RF as the default starting point per
  this chapter's reasoning, with `max_samples` set via the OHLCV-bar analogue of Chapter 4's average
  uniqueness, and validate OOB accuracy against a proper non-shuffled stratified k-fold before trusting it.
- **Phase 5 (conditional)**: if boosting is ever tried as an alternative, explicitly test Q6.2 — compare
  bagging vs. boosting empirically on this project's own data rather than defaulting to the book's general
  preference, consistent with RESEARCH_RULES.md's authority hierarchy (this project's own empirical evidence
  outranks established FML methodology when the two are in tension or, as here, simply untested on this
  project's specific instrument).

---

## Chapter 7 — Cross-Validation in Finance

### Core ideas

1. **Two independent reasons standard k-fold CV fails in finance**, explicitly distinguished by the author:
   (a) observations are not IID (this chapter's focus), and (b) the testing set gets reused across many
   model-development iterations, producing multiple-testing/selection bias (deferred explicitly to Ch.11-13).
   Treating these as two separate failure modes, not one, matters — a fix for one does not fix the other.
2. **The leakage mechanism, stated precisely**: if a serially correlated feature X and overlapping-window
   labels Y put (X_t, Y_t) in training and (X_t+1, Y_t+1) in testing, the classifier can score well on the
   test fold purely from redundancy — even if X is an irrelevant feature. The chapter is explicit this is
   worse than it sounds: leakage in the presence of a genuinely irrelevant feature produces false
   discoveries, not just inflated accuracy on a real signal.
3. **Purging**: remove from the training set any observation whose label's information window Φ_i overlaps
   the information window Φ_j of any testing-set label — operationalized via three explicit overlap
   conditions on [t_i,0, t_i,1] vs. [t_j,0, t_j,1] (this is a direct reuse of Chapter 4's concurrency
   definition, applied here to train/test splitting rather than sample weighting). `getTrainTimes` (Snippet
   7.1) implements it.
4. **Embargo**: purging alone doesn't catch leakage running the other direction — serial correlation in
   *features* (not just labels) can let training observations immediately after a test fold still encode
   test-set information (e.g., via an ARMA-like feature). The embargo drops a further small window (h ≈
   0.01T often sufficient) of training observations immediately following each test fold. Purging protects
   against overlap before/during the test set; embargo protects against contamination immediately after.
5. **A stated empirical diagnostic for whether purging/embargo actually worked**: performance should stop
   improving as k → T once leakage is eliminated. If performance keeps climbing as folds get finer, that is
   itself evidence of residual leakage — a falsifiable, checkable criterion, not just a hygiene step taken on
   faith.
6. **`PurgedKFold`** (Snippet 7.3): a concrete `sklearn`-compatible class implementing purge + embargo
   together, assuming the test set is contiguous and unshuffled.
7. **Two documented sklearn bugs** (classes_ not passed to scoring functions; sample weights not passed to
   log_loss in `cross_val_score`) — practical, version-specific implementation warnings, not conceptual
   content. Flagged as such and not weighted further.
8. **Exercise 7.5 previews selection bias / the train-validation-test three-way split** and asks the reader
   to identify when a validation-then-test procedure still fails — directly foreshadows the deflated-Sharpe/
   PBO material RESEARCH_RULES.md's §0.5 already cites, not yet detailed in the book itself at this point.

### Assumptions

- The purging/embargo framework assumes label information windows [t_i,0, t_i,1] are known and computable
  for every observation — true by construction for triple-barrier-style labels (Ch.3), but this would need
  to be re-derived for any other labeling scheme this project might use.
- The embargo's stated default (h ≈ 0.01T) is offered as a practical rule of thumb ("often suffices"), not
  derived or proven optimal — explicitly checked empirically via the k→T diagnostic (item 5 above), not
  assumed correct by default.
- `PurgedKFold` assumes a contiguous, unshuffled test fold per split — a real constraint on how this
  project's own CV must be structured if this exact class (or its logic) is reused.

### Supporting evidence

- The leakage mechanism (item 2) is derived logically, not empirically demonstrated with a dataset in this
  chapter — but it follows directly and soundly from Chapter 4's already-established concurrency concept, so
  it inherits that chapter's reasoning rather than introducing an unverified new claim.
- No new financial dataset or backtest result appears in this chapter — like Chapter 6, this is a
  methodological/derivational chapter. The "did leakage actually go away" diagnostic (item 5) is the
  chapter's closest approach to an empirical check, and it's a *procedure* the reader must run on their own
  data, not a result the author reports here.
- This chapter directly explains the *mechanism* behind RESEARCH_RULES.md §0.5's existing purged/embargoed-CV
  requirement, which had been stated as a rule without this project having yet read the source reasoning.
  Reading it confirms the existing RESEARCH_RULES.md language is faithful to the source: it correctly names both
  "purged" and "embargoed" CV as the standard, and correctly frames it as protection against leakage from
  overlapping-window labels — no gap or misstatement found.

### Limitations

- The chapter addresses only the non-IID/leakage failure mode of k-fold CV; the second failure mode
  (multiple testing / selection bias from reusing the test set across iterations) is explicitly deferred to
  Ch.11-13, not resolved here. RESEARCH_RULES.md's own "variant budget" discipline is this project's current answer
  to that second failure mode, adopted independently before this chapter was read — worth explicitly
  cross-checking once Ch.11-13 are read, to confirm the variant-budget approach is compatible with
  (or improved by) whatever the book proposes there.
- No guidance is given here on how purging/embargo would need to be adapted for the walk-forward,
  multi-year OHLCV corpus split this project has already provisionally designed (2020-23 dev / 2024
  validation / 2025 holdout, per RESEARCH_RULES.md §0.8) — this chapter's examples are k-fold-shaped, not
  walk-forward-shaped. An open design question for Phase 2/3, not answered by this chapter directly.

### How this relates to project objectives

- **Directly substantiates and sharpens RESEARCH_RULES.md §0.5's existing purged/embargoed-CV requirement.** Before
  this chapter, that requirement was carried into RESEARCH_RULES.md from general knowledge of AFML's reputation, not
  from this project having actually read the source; it is now confirmed faithful, with the added precision
  of exactly how "overlap" is defined (the three explicit interval conditions) and a genuinely useful,
  previously-missing operational check (the k→T performance-plateau diagnostic) that could be added to
  Phase 5's methodology as a concrete verification step.
- **Reuses, rather than merely parallels, Chapter 4's concurrency machinery** — the third instance now (after
  Ch.5's Exercise 5.6 and Ch.6's `max_samples=avgU`) of a Part-1 tool being consumed directly by later
  material. This continues to strengthen the "Part 1 is a prerequisite toolkit" reading from the interim
  synthesis.
- **Relevant to the same-bar barrier-collision / effective-sample-size open items** already logged (Q3.2,
  Q4.2): purging/embargo is the train/test-split-level analogue of the same overlapping-labels problem
  Chapter 4 addressed at the sample-weighting level — both need the same information-window bookkeeping,
  reinforcing that this bookkeeping (label start/end times) is a foundational piece of infrastructure this
  project will need regardless of which modeling technique is eventually used, even for pure statistical
  significance testing without any ML model at all (a purged/embargoed split matters for *any* CV-style
  validation, not just ML hyperparameter tuning).

### Comparison with previously read chapters

- **Direct technical reuse of Chapter 4**: the overlap conditions defining "informational leakage" between
  observations i and j are precisely Chapter 4's concurrency definition, re-applied to train/test splitting.
  This is the clearest, most literal case of cross-chapter reuse seen so far — not just a shared principle,
  but the identical formal object (concurrent label information windows).
  Chapter 6 also referenced Chapter 4's machinery, but as an optional overfitting fix; here it's the
  structural basis of the entire chapter.
- **Consistent methodological register with Chapter 6**: no new financial dataset, purely derivational/
  procedural content, in contrast with the applied-example chapters of Part 1 (2, 3, 5). This continues to
  support treating Part 2 chapters generally as reusable *methodology* to draw on when appropriate, rather
  than as MNQ-specific findings requiring independent empirical verification the way Chapter 5's FFD result
  did.
- **No tension found with RESEARCH_RULES.md** in this chapter — this is the fourth consecutive instance (after the
  three Part 1 convergences and Chapter 6's Convergence #3) of AFML material reinforcing an existing
  RESEARCH_RULES.md principle rather than contradicting it. Tension #1 (Ch.2, bar construction) remains the sole
  outstanding tension found so far in the whole book.

### Established methodology vs. opinion vs. author's own contribution

- **Author's own contribution, original to this book**: the specific "purging" and "embargo" procedures and
  the `PurgedKFold` implementation are presented as the author's own proposed solution to a problem he
  diagnoses (not attributed to prior literature the way bagging/RF/boosting were in Ch.6) — this is one of
  AFML's genuinely original methodological contributions, not a synthesis of existing techniques.
  Cross-referenced in RESEARCH_RULES.md's authority hierarchy as rank-4 (López de Prado/AFML-specific methodology).
- **Established, cited elsewhere**: the general critique that k-fold CV assumes IID data and fails when that
  assumption is violated draws on the broader statistics/ML literature (Bharat Rao et al. 2008; Kohavi 1995,
  cited in the bibliography), though the specific purge/embargo fix is the author's own.
- **Practical/practitioner-level, not a methodological claim**: the two sklearn bug reports and the h ≈
  0.01T embargo-size rule of thumb — both flagged as practical advice to be checked against the diagnostic
  in item 5, not treated as proven-optimal parameters.

### Open questions requiring future validation

- **Q7.1**: How should purging and embargo be adapted for this project's walk-forward, multi-year corpus
  split (2020-23 dev / 2024 validation / 2025 holdout) rather than the k-fold structure this chapter's
  examples assume? Open Phase 2/3 design question.
- **Q7.2**: Does RESEARCH_RULES.md's existing variant-budget discipline (this project's current answer to the
  *second* CV failure mode — multiple testing/selection bias — which this chapter explicitly defers to
  Ch.11-13) hold up once those later chapters are actually read, or does the book propose something the
  variant budget should incorporate? Open, pending Ch.11-13.

### Research opportunities identified (not implemented)

- **Phase 3/5**: implement purging and embargo (or this project's own OHLCV-bar-adapted equivalent) as a
  standard step in any train/test split this project ever performs for significance testing or model
  validation — not gated on using ML, since the underlying leakage problem is present for any CV-style
  validation of overlapping-label data.
- **Phase 5**: adopt the "does performance stop improving as k→T" diagnostic (item 5 above) as a concrete,
  checkable verification that a given purge/embargo implementation actually eliminated leakage, rather than
  trusting the implementation by construction.
- **Phase 2/3**: design how purge/embargo logic maps onto this project's already-provisional walk-forward
  corpus split (Q7.1) before Phase 5 hypothesis testing begins in earnest.

---

## Chapter 8 — Feature Importance

### Core ideas

1. **The chapter's organizing maxim, stated as a direct quote and flagged by the author himself as one of
   the book's most critical lessons**: "Backtesting is not a research tool. Feature importance is." The
   argument: repeatedly backtesting variations of a strategy until one looks good is methodologically
   indistinguishable from p-hacking (the American Statistical Association's own ethical guidelines call this
   scientific fraud), and it "typically takes about 20 such iterations to discover a (false) investment
   strategy" at the standard 5% significance level — a striking, concrete number directly relevant to
   RESEARCH_RULES.md's own variant-budget discipline (which sets a numeric ceiling for exactly this reason).
2. **Three feature-importance families, distinguished along two axes** (substitution-effect-prone vs. not;
   in-sample/explanatory vs. out-of-sample/predictive):
   - **MDI (Mean Decrease Impurity)** — fast, in-sample, tree-specific. Susceptible to substitution effects
     (correlated/redundant features dilute each other's measured importance) and to a documented literature
     bias toward certain predictor types (Strobl et al. 2007). Every feature always gets *some* importance,
     even pure noise — an IS method cannot conclude "nothing matters."
   - **MDA (Mean Decrease Accuracy / permutation importance)** — slow, out-of-sample, works with any
     classifier, any scoring metric. Also substitution-effect-prone, but in the opposite direction from MDI:
     two identical features can *both* appear worthless under MDA, versus MDI's dilution. Crucially, MDA
     **can** conclude all features are unimportant (because it's OOS) — a real signal MDI structurally
     cannot give. **Requires purged, embargoed CV** (explicit, direct callback to Chapter 7 — feature
     importance itself is not exempt from the leakage problem CV-in-finance faces generally).
   - **SFI (Single Feature Importance)** — OOS, evaluates each feature completely alone, so it has zero
     substitution-effect distortion, but it cannot see joint/hierarchical effects (a feature useful only in
     combination with another will look worthless under SFI even if it's essential). Explicitly positioned
     as a complement to MDI/MDA, not a replacement — "both types of analyses are affected by different kinds
     of problems."
3. **Orthogonal features (PCA) as a partial fix for substitution effects**, with a genuinely clever
   validation idea: PCA ranks features by variance/eigenvalue *without ever seeing the labels*
   (unsupervised). If a supervised importance method (MDI/MDA/SFI) independently ranks the same features as
   important, using label information PCA never saw, **the correlation between the two rankings is
   confirmatory evidence the supervised method found real structure, not overfitting noise** — worked
   example gives Pearson correlation 0.8491 (p<1E-150) and weighted Kendall's tau 0.8206 between MDI and
   inverse-PCA-rank on a synthetic dataset. This is a genuinely reusable *falsification test for a feature's
   legitimacy*, distinct from and complementary to RESEARCH_RULES.md §0.6's "name the loser" mechanism requirement —
   one is a statistical check (does an unsupervised ranking agree with a supervised one?), the other is a
   qualitative check (is there a plausible losing counterparty?). Both should be satisfied, not either/or.
4. **Parallelized vs. stacked feature importance across an investment universe.** Parallelized: compute
   importance separately per instrument, then average — fast, parallelizable, but substitution effects can
   swap feature ranks across instruments, adding noise (mitigated by averaging over enough instruments).
   Stacked: pool all instruments' (standardized) data into one combined dataset and compute importance once
   — larger effective sample, no cross-instrument weighting needed, less overfitting-prone, but memory/
   compute-heavy. The author states an explicit preference for stacking generally (not just for feature
   importance). **Not directly applicable to this single-instrument (MNQ-only) project** — flagged as
   relevant only if/when this project ever expands beyond MNQ, not before.
5. **The synthetic-data validation experiment (§8.6)**: a dataset with known-informative, known-redundant,
   and known-noise features is generated, and each method is checked against ground truth it *couldn't* see
   in a real financial application. MDI and MDA both correctly rank nearly all informative/redundant features
   above the noise threshold (with a few near-miss exceptions attributed to substitution effects); SFI
   performs worse specifically on features with joint effects, exactly as its own stated limitation predicts.
   This is the chapter's only genuine empirical evidence — but it's synthetic, not financial, data;
   its purpose is method validation (do these tools work as claimed?), not a financial finding.

### Assumptions

- MDI's underlying assumption is that impurity-decrease-per-split is a valid proxy for "how much this
  feature matters" — reasonable for tree ensembles specifically, and explicitly stated not to generalize to
  non-tree classifiers.
- MDA and SFI both assume the chosen OOS scoring metric (accuracy, negative log-loss, or — noted specifically
  as often preferable for meta-labeling — F1) is the right one for the actual decision being evaluated; the
  chapter flags this as a modeling choice, not a fixed rule.
- The PCA-ranking cross-check assumes linear relationships dominate the substitution structure (PCA only
  removes *linear* substitution effects, stated explicitly) — a real limitation for any genuinely nonlinear
  feature relationships this project's OHLCV features might have.

### Supporting evidence

- The MDI/MDA/SFI synthetic-data experiment (§8.6, Snippets 8.7-8.10) is a controlled, ground-truth-labeled
  test — the strongest form of evidence a methodology chapter can offer, since the "correct answer" is known
  by construction. This is a step above Chapter 6's and Chapter 7's purely derivational content.
  The PCA-correlation validation (item 3 above) is likewise a concrete, numerically reported result, not just
  an assertion.
- The "20 iterations to a false discovery at 5% significance" claim is stated without an in-chapter
  derivation here, but is a standard multiple-testing result (consistent with general statistical reasoning
  — 1-(0.95)^20 ≈ 64% chance of at least one false positive — so it checks out under independent verification,
  per RESEARCH_RULES.md §0.12 rank-2 sound statistical reasoning).

### Limitations

- The synthetic-data validation, while genuinely informative about method behavior, says nothing about
  whether MDI/MDA/SFI would surface a real, financially meaningful feature on this project's own MNQ OHLCV
  data — that would require this project's own empirical test once real features and labels exist (Phase 5+).
- The parallelized-vs-stacked discussion (item 4) is explicitly not applicable to a single-instrument
  project at this stage — noted, not treated as an open research gap needing action now.
- No discussion in this chapter of how feature importance interacts with the overlapping-label/uniqueness
  problem from Chapter 4, beyond MDA's stated CV requirement — an open question worth holding (does sample
  weighting by uniqueness need to also enter the importance calculation itself, not just the CV split?).

### How this relates to project objectives

- **Directly operationalizes RESEARCH_RULES.md §0.5's "feature importance (MDI/MDA per López de Prado) must be
  reported and interpreted, not just computed" requirement** — that clause was written into RESEARCH_RULES.md
  before this project had read the chapter it cites; it is now confirmed both methods exist as described,
  with MDA correctly identified as requiring purged/embargoed CV (a detail RESEARCH_RULES.md's existing text did not
  spell out and could be sharpened with, per the candidate-refinement log).
- **Directly reinforces RESEARCH_RULES.md §0.6 "name the loser" and §0.7's curve-fitting bias check**, and gives a
  genuinely new, complementary *statistical* tool for the same underlying concern: the PCA-ranking
  cross-check is a quantitative way to ask "did this feature-importance result likely capture real structure
  or overfitting noise?" — distinct from, and usable alongside, the existing qualitative "is there a named
  losing counterparty" check. Worth logging as a candidate addition to the Phase 5 methodology, not a
  replacement for name-the-loser.
- **The "20 iterations → false discovery" framing is a direct, concrete argument *for* RESEARCH_RULES.md's existing
  variant-budget discipline** — this chapter supplies the quantitative intuition for why a hard cap on the
  number of variants tried is not just good practice but close to load-bearing at any realistic project
  scale, reinforcing (not just paralleling) a decision already made independently.

### Comparison with previously read chapters

- **Explicit, direct reuse of Chapter 7's `PurgedKFold`**: MDA's implementation (Snippet 8.3) uses it by
  name, and the chapter states outright that MDA's CV "must be purged and embargoed, for the reasons
  explained in Chapter 7" — a fourth consecutive instance of later material consuming earlier Part 1/
  early-Part-2 machinery directly, not just conceptually.
- **First chapter with a controlled, ground-truth synthetic experiment** — different evidentiary character
  from Chapter 5's real-market 87-instrument study, and different again from Chapters 6-7's pure derivation.
  Worth tracking as a third *kind* of evidence in this corpus (real-market empirical / derivational-
  theoretical / synthetic-controlled), each earning a different degree of direct transferability to this
  project's own MNQ research.
- **No tension found with RESEARCH_RULES.md.** This is the fifth consecutive chapter (after three Part 1
  convergences, Ch.6's Convergence #3, Ch.7's Convergence #4) that substantiates rather than conflicts with
  an existing principle. Tension #1 (Ch.2) remains the sole outstanding tension in the book.

### Established methodology vs. opinion vs. author's own contribution

- **Established, cited to prior literature**: MDI's mechanics trace to standard RF theory (Louppe et al.
  2013 cited directly); the MDI bias critique cites Strobl et al. 2007 and White & Liu 1994 independently of
  the author.
- **Author's own contribution / synthesis**: SFI as a named, formalized method and its explicit positioning
  as a substitution-effect-free complement to MDI/MDA; the PCA-ranking cross-validation trick (Pearson/
  weighted-Kendall's-tau agreement as confirmatory evidence against overfitting) — presented as the author's
  own practice ("I find it useful to..."), not attributed elsewhere; the stacked-vs-parallelized framing and
  the author's explicit stated preference for stacking ("I usually prefer features stacking...").
- **Opinion / practitioner preference, explicitly self-flagged**: the stacking preference itself, and the
  suggestion to use F1 over accuracy for meta-labeling contexts (deferred to Ch.14 for justification, not
  argued here) — both reasonable defaults, not proven-optimal choices, and not yet applicable to this
  single-instrument project regardless.

### Open questions requiring future validation

- **Q8.1**: Does the MDI/MDA vs. PCA-ranking agreement check (Pearson/weighted Kendall's tau) actually
  distinguish real MNQ signal from overfitting noise on this project's own eventual feature set, the way it
  did on the chapter's synthetic data? Open, concrete Phase 5 methodology question once real features exist.
- **Q8.2**: Should sample weighting by Chapter 4's uniqueness enter the feature-importance calculation
  itself (not just the CV split), given that MDA/SFI already require purged/embargoed CV? Not addressed
  explicitly in this chapter — worth checking against later chapters or deriving independently before
  relying on any of these three methods in Phase 5+.

### Research opportunities identified (not implemented)

- **Phase 5 methodology**: adopt MDI + MDA + SFI as a complementary triad (not a single choice) whenever
  this project evaluates a feature set's importance, per the chapter's own explicit rationale that each
  method fails in a different way and their disagreement is itself informative.
- **Phase 5 methodology**: adopt the PCA-ranking cross-check (unsupervised ranking vs. supervised
  importance ranking agreement) as a quantitative complement to RESEARCH_RULES.md's existing qualitative
  "name the loser" / curve-fitting checks — a concrete, numerically reportable overfitting-plausibility test.
- **Not currently applicable**: the parallelized-vs-stacked multi-instrument framing — logged for future
  reference only, should this project ever extend beyond MNQ.

---

## Chapter 9 — Hyper-Parameter Tuning with Cross-Validation

### Core ideas

1. **Hyper-parameter search must use `PurgedKFold` (Chapter 7), not standard CV** — grid search
   (`GridSearchCV`) and randomized search (`RandomizedSearchCV`) are both shown wrapped around
   `PurgedKFold` (Snippets 9.1, 9.3), explicitly to prevent the same leakage Chapter 7 diagnosed from
   silently inflating the apparent quality of a tuned hyperparameter combination. This is presented as a
   direct, non-optional consequence of Chapter 7, not a new independent claim.
2. **Randomized search over grid search when the parameter space is large**: sampling each parameter from a
   distribution decouples search cost from problem dimensionality (a fixed "computational budget" of
   iterations, `n_iter`), and doesn't waste search time on parameters that turn out to matter little —
   contrasted directly with grid search's combinatorial blow-up.
3. **The log-uniform distribution**, presented as the author's own original definition ("since I could not
   find it in the literature, I must define it properly") — for parameters like SVM's C or gamma where a
   linear range poorly reflects how the parameter actually affects the model (equal-sized steps at the low
   end matter far more than the same step size at the high end). CDF/PDF derived explicitly, with a
   base-invariance proof and a `scipy.stats`-compatible implementation (`logUniform_gen`).
4. **Scoring choice for hyperparameter tuning: `neg_log_loss` over `accuracy`, argued from first principles
   specific to trading, not asserted as a general ML best practice.** The argument: accuracy treats a
   high-confidence wrong prediction the same as a low-confidence wrong prediction, but in a sized
   position, the high-confidence miss loses far more money — log loss, because it uses the predicted
   *probability*, penalizes confident wrong calls much more heavily, and therefore scores in terms that are
   actually proportional to what a properly bet-sized strategy would gain or lose. A concrete illustration is
   given (two predictions, both giving 50% raw accuracy, but very different log loss depending on the
   underlying predicted probabilities).
5. **A second, independent argument for `neg_log_loss` tied directly to Chapter 4's sample weights**: since
   CV scoring already applies Chapter 4's return-magnitude-based sample weights (via `cvScore`, Ch.7 §7.5),
   a *sample-weighted* log loss estimate combines exactly the three ingredients of a real PnL calculation —
   correct label (side), predicted probability (position-sizing confidence), and sample weight (the
   observation's actual return magnitude) — making it, in the author's words, "the right ML performance
   metric for hyper-parameter tuning of financial applications, not accuracy." This is the third instance
   (after Ch.6's `max_samples=avgU` and Ch.7's train/test overlap definition) of Chapter 4's specific
   machinery being consumed as a load-bearing input elsewhere, not just conceptually related.
6. **`scoring='f1'` specifically for meta-labeling applications**, for a different, precise reason: in a
   dataset with heavily imbalanced classes (many more "0" / no-trade labels than "1" / trade labels, typical
   of a selective meta-labeling filter), a trivial always-predict-0 classifier scores well on accuracy or
   log loss despite having zero recall — F1 (precision/recall-based) corrects for this specific failure mode.
   This directly parallels — and gives the precise mechanism behind — RESEARCH_RULES.md §0.7's existing "selectivity
   is the real comparative advantage" framing: a highly selective strategy is exactly the class-imbalance
   case F1 exists to score correctly.

### Assumptions

- The `neg_log_loss`-over-`accuracy` argument assumes the eventual strategy sizes bets as a function of the
  model's predicted confidence (probability) — true for a probability-scaled bet-sizing scheme, but not
  necessarily true for every possible strategy design (Exercise 9.6 explicitly asks the reader to consider
  the case of equal-sized bets regardless of confidence, where the tradeoff may differ — the author poses
  this as an open exercise rather than asserting a universal answer, a notably self-aware limitation).
- The log-uniform distribution's usefulness assumes the hyperparameter's effect on model behavior is
  genuinely nonlinear/multiplicative in scale (true for C, gamma in SVMs per the cited sklearn documentation)
  — not universally true for every hyperparameter this project might ever tune.

### Supporting evidence

- The log loss vs. accuracy argument is illustrated with a concrete, plotted numeric example (Figure 9.2:
  two predictions both at 50% raw accuracy, but log loss diverging sharply as predicted probability moves
  toward the wrong-but-confident end) — a clear, checkable illustration, not just verbal reasoning.
- The log-uniform distribution's derivation (CDF, PDF, base-invariance) is a direct mathematical proof
  within the chapter, plus an empirical Kolmogorov-Smirnov test shown in Snippet 9.4's code — a rare case of
  the author providing his own statistical validation of a claimed distributional property in-line.
- No financial-market dataset is used in this chapter (synthetic-data exercises only, reusing Ch.8's
  `getTestData`) — consistent with the now-established pattern that Part 2 chapters are methodological/
  derivational, not empirical findings requiring independent verification against MNQ data the way Ch.5's
  FFD study did.

### Limitations

- The chapter's central `neg_log_loss` recommendation is reasoned, not empirically tested within the
  chapter on any financial dataset (real or synthetic) — Exercises 9.3/9.4 explicitly ask the *reader* to
  test log-loss-tuned vs. accuracy-tuned hyperparameters' resulting in-sample Sharpe ratios, meaning the
  author poses this as something to verify, not a result he reports having verified himself in the text.
  This is unusual and worth flagging: normally the author reports his own findings; here the verification is
  left as homework, which is a meaningfully weaker evidentiary basis than, say, Chapter 5's own reported
  87-instrument test.
- Nothing in this chapter addresses whether hyperparameter tuning interacts with the overlapping-label
  effective-sample-size problem beyond using `PurgedKFold` for the split itself — consistent with Q8.2's
  still-open question about whether uniqueness weighting needs to enter calculations beyond just the CV
  split and the loss function's sample weights.

### How this relates to project objectives

- **Closes the loop on RESEARCH_RULES.md §0.5's purged/embargoed CV requirement**: this chapter confirms the
  requirement extends to *any* CV usage in an ML pipeline, not just performance evaluation — hyperparameter
  search itself must use `PurgedKFold`, or the "optimal" hyperparameters found are themselves a product of
  leaked information. This is a concrete, previously-unstated specificity RESEARCH_RULES.md's existing language
  could adopt (a candidate refinement, not yet applied).
- **Gives a precise, mechanism-level justification for scoring-function choice that is directly relevant
  to RESEARCH_RULES.md §0.1's risk-sizing workflow**: since this project's risk sizing is explicitly confidence/
  structure-dependent (position taken only if the market-determined stop clears the 3% affordability test,
  not sized uniformly), the `neg_log_loss`-over-`accuracy` argument would apply directly *if* this project
  ever fits a probability-outputting classifier whose confidence feeds into a sizing decision — a concrete,
  actionable methodological choice for a hypothetical future Phase 5+ ML component, not a decision needed
  now.
- **The F1-for-meta-labeling argument directly operationalizes RESEARCH_RULES.md §0.7's "selectivity is the real
  comparative advantage" principle** with a precise statistical mechanism (why accuracy/log-loss fail under
  class imbalance, why F1 doesn't) — this is the clearest connection yet between the book's ML-scoring
  machinery and one of RESEARCH_RULES.md's own named research-discipline gates.

### Comparison with previously read chapters

- **Chapter 4's sample weights are now a load-bearing input to a third downstream chapter** (after Ch.6's
  bagging fix and Ch.7's train/test-overlap definition): here, the sample-weighted log-loss argument
  directly combines Ch.4's return-based weights with the probability output of a fitted classifier to
  approximate a real PnL-consistent scoring function. This further strengthens the "Part 1 is a
  prerequisite toolkit for everything downstream" reading established since Chapter 6.
- **Direct, explicit technical dependency on Chapter 7**: both `clfHyperFit` implementations (grid and
  randomized) use `PurgedKFold` by name and by import — the fifth consecutive chapter reusing earlier
  machinery verbatim rather than merely echoing a principle (after Ch.6→Ch.4, Ch.7→Ch.4, Ch.8→Ch.7's
  `PurgedKFold` for MDA, Ch.9→Ch.7's `PurgedKFold` again here).
- **Consistent evidentiary register with Chapters 6-8**: synthetic-data exercises, no real financial
  dataset, methodological/derivational content — this closes out Part 2's four-chapter "Modelling" block
  (Ch.6-9) as a coherent unit: ensemble methods → cross-validation → feature importance → hyperparameter
  tuning, each chapter consuming the previous chapters' tools in a clear, demonstrated dependency chain.
- **No tension found with RESEARCH_RULES.md.** Sixth consecutive chapter reinforcing rather than conflicting with
  an existing principle. Tension #1 (Ch.2, bar construction) remains the sole outstanding tension in the
  book after 9 of 22 chapters.

### Established methodology vs. opinion vs. author's own contribution

- **Established, cited to prior literature**: randomized search's statistical properties (Bergstra, Bardenet,
  Bengio & Kegl 2011; Bergstra & Bengio 2012, both cited directly) — not the author's invention.
- **Author's own contribution, explicitly self-identified**: the log-uniform distribution's formal
  definition ("I could not find it in the literature, I must define it properly") — a genuinely original,
  clearly-flagged contribution, not attributed elsewhere; the `neg_log_loss`-over-`accuracy` argument
  and its sample-weighted-PnL-proxy framing, presented as the author's own reasoning ("let me explain my
  reasoning"), not cited to prior work.
- **Practitioner recommendation, explicitly hedged and left partly to reader verification**: the
  `neg_log_loss` recommendation's practical consequences are pushed to the reader via exercises (9.3, 9.4)
  rather than reported as the author's own tested result — a rare moment of the book being more tentative
  than its usual confident tone, worth noting for the end-of-Phase-1 synthesis on how confidently AFML's
  claims should be weighted in different chapters.

### Open questions requiring future validation

- **Q9.1**: Does `neg_log_loss`-tuned hyperparameter selection actually produce a higher realized (not just
  in-sample) Sharpe ratio than `accuracy`-tuned selection on this project's own eventual MNQ classifier, if
  one is ever built? The author himself defers this exact verification to the reader (Exercises 9.3-9.4) —
  open, hypothetical pending any ML model proposal.
- **Q9.2**: For a strategy that does NOT scale position size by model confidence (Exercise 9.6's posed
  case) — plausible for this project given RESEARCH_RULES.md's stop-distance-driven, not confidence-driven, sizing
  workflow (§0.1) — is `accuracy` actually the more appropriate hyperparameter-tuning score instead of
  `neg_log_loss`? A genuinely open question this project would need to resolve for itself before naively
  adopting the chapter's general recommendation, since RESEARCH_RULES.md's own risk-sizing logic is structure-driven,
  not probability-driven, unless a future ML component's confidence is explicitly wired into position sizing.

### Research opportunities identified (not implemented)

- **Phase 5 methodology (conditional on ML ever being used)**: if any classifier's hyperparameters are ever
  tuned, use `PurgedKFold` for the search itself (not just for final performance evaluation), per this
  chapter's explicit requirement.
- **Phase 5 methodology (conditional)**: before defaulting to `neg_log_loss` as the tuning objective,
  resolve Q9.2 first — check whether this project's actual sizing design (structure-driven per §0.1, not
  necessarily confidence-driven) matches the assumption the chapter's argument depends on; use `accuracy`
  or another metric if it does not.
- **Phase 5 methodology (conditional)**: adopt `f1` scoring specifically for any meta-labeling-style
  classifier, per the class-imbalance argument, directly operationalizing RESEARCH_RULES.md §0.7's selectivity
  principle in a concrete scoring choice.
- **Candidate RESEARCH_RULES.md refinement**: make explicit that RESEARCH_RULES.md §0.5's purged/embargoed CV requirement
  applies to hyperparameter search, not only final performance evaluation — currently implicit, could be
  stated directly given this chapter's explicit treatment.

---

## Part 2 ("Modelling," Chapters 6–9) — interim synthesis

Part 2 is now complete. Unlike Part 1, no chapter in Part 2 used a real financial dataset — all four
(Ensemble Methods, Cross-Validation in Finance, Feature Importance, Hyper-Parameter Tuning) are
methodological/derivational, validated (where validated at all) on synthetic data with known ground truth.
This is a genuine, noteworthy shift in evidentiary character from Part 1 (which had a real worked E-mini
example in nearly every chapter) — worth carrying into the end-of-Phase-1 synthesis as a distinction
between *kinds* of AFML claims: real-market empirical findings (Ch.2, Ch.5) earn a higher prior for
transferring to MNQ directly; synthetic-validated or purely derivational methodology (all of Part 2) is
correctly-proven-as-methodology but says nothing yet about whether it surfaces anything on this project's
own data — that remains entirely open until Phase 5+.

**The dominant pattern across all four Part 2 chapters is dependency on Chapter 4's machinery**, not just
family resemblance: Ch.6 reuses `avgU`/sequential bootstrap for RF overfitting control; Ch.7 reuses Ch.4's
concurrency definition verbatim for train/test-split leakage; Ch.8's MDA requires Ch.7's `PurgedKFold`; Ch.9
requires `PurgedKFold` for hyperparameter search and combines Ch.4's sample weights with log loss for a
PnL-consistent scoring function. Read together, Part 1 (Ch.2-5) supplies the non-IID-aware data/sampling
primitives, and Part 2 (Ch.6-9) is essentially "how to fit and validate a model correctly *given* those
primitives" — reinforcing, with four consecutive concrete instances now, the "composable pipeline" /
"prerequisite toolkit" reading first noted in the Part 1 interim synthesis.

**Six consecutive convergences, zero new tensions.** Every Part 2 chapter (Convergences #3 through #6)
substantiated an existing RESEARCH_RULES.md principle rather than contradicting one — purged/embargoed CV, feature
importance requirements, and the selectivity gate all now have concrete, source-verified mechanisms behind
language that was previously carried on trust. Tension #1 (Ch.2's time-bar critique) remains the sole
unresolved tension in the book after 9 of 22 chapters — worth noting explicitly that Part 2's content,
being methodology rather than a data-structure claim, had no particular reason to bear on Tension #1 either
way, so its continued isolation as the only tension is not itself evidence the concern has faded.

**Two genuinely new tools acquired, not just confirmations**: the PCA-ranking cross-check (Ch.8, a
statistical complement to "name the loser") and the k→T leakage-plateau diagnostic (Ch.7) are both
concrete, previously-missing methodological additions worth carrying into Phase 5 design, not merely
confidence-raising echoes of what RESEARCH_RULES.md already said.

No RESEARCH_RULES.md changes have been made based on Part 2's findings — consistent with Part 1's discipline, the
candidate-refinement list continues to be evaluated cumulatively at the end of Phase 1, not chapter by
chapter or part by part.

---

## Chapter 10 — Bet Sizing (Part 3, "Backtesting," opens here)

### Core ideas

1. **The opening framing is itself a finding worth logging directly**: "Your ML algorithm can achieve high
   accuracy, but if you do not size your bets properly, your investment strategy will inevitably lose
   money." Illustrated concretely: two strategies both forecast correctly (price rises 25% end to end), yet
   one profits (+0.5) and the other loses (−0.125) purely because of how each handled sizing while the price
   moved against the initial position before recovering. This is a clean, self-contained demonstration that
   sizing is not a secondary concern layered on top of a correct signal — it can flip a correct forecast into
   a losing trade.
2. **Three "strategy-independent" bet-sizing approaches**, all keyed to bet *concurrency* (directly reusing
   Chapter 4's concurrency machinery — the same t1-object overlapping-interval bookkeeping, applied here to
   count simultaneously active long/short bets rather than for sample weighting or CV splitting):
   - **Gaussian-mixture-on-concurrency**: fit a two-component Gaussian mixture to the net concurrency series
     c_t = c_t,long − c_t,short; size the bet from the fitted CDF, so a stronger (rarer) signal gets a larger
     size, reserving room for the signal to strengthen further before committing fully.
   - **Budgeting approach**: size proportional to current concurrency divided by the historical maximum
     concurrency observed on that side — ensures the maximum position isn't reached before the last
     concurrent signal actually triggers.
   - **Meta-labeling-based sizing**: fit a secondary classifier (Ch.3's meta-labeling) to estimate
     misclassification probability, and size directly from that probability — explicitly named as having two
     advantages: the sizing model is independent of (and can use features specific to) the primary model, and
     the predicted probability translates directly into a bet size without an intermediate concurrency step.
3. **Bet sizing from predicted probabilities, derived formally**: for a binary outcome, test H0: p[x=1]=1/2
   via a z-statistic on the predicted probability, then map through the standard normal CDF to get
   m = 2Z[z]−1 ∈ [−1,1] — i.e., **size is derived from how confidently the model's probability estimate
   rejects the null of "no edge," not from the raw probability itself.** Generalized to multi-class via a
   one-vs-rest construction. This is a statistically principled, falsifiable-hypothesis-test-shaped approach
   to translating a classifier's output into a position size — notably different in character from either
   ad hoc position-sizing heuristics or a fixed-fractional scheme.
4. **Averaging active bets and size discretization**, both explicitly aimed at controlling turnover: instead
   of overriding an old bet with a new signal as soon as it arrives (which the chapter states directly leads
   to excessive turnover), average the sizes of all bets still active at a given time (itself computed via
   the same t1/overlap bookkeeping); then discretize the resulting continuous size to a step size d to avoid
   triggering small trades on signal jitter. Both are presented as practical turnover-control techniques, not
   proven-optimal, but with a clear, stated mechanism for why they help.
5. **Dynamic bet sizing and limit prices**: a sigmoid-shaped position-sizing function m[ω,x] = x/√(ω+x²)
   (x = forecast price minus current market price) that shrinks the target position toward zero as price
   approaches the forecast (realizing gains) and derives a corresponding breakeven limit price, calibrated
   so the strategy "cannot realize losses as p_t → f_i" by construction (the limit price is the inverse of the
   sizing function, integrated over the units being added/removed). An alternative power-function
   parameterization is also given, contrasted on curvature behavior (concave-to-convex vs. convex-to-concave)
   — left as an exercise for the reader to fully derive.

### Assumptions

- The concurrency-based approaches assume bet start/end times (t1-style intervals) are well-defined and
  known — true for triple-barrier-style labels (Ch.3), consistent with the same assumption already needed
  for Ch.4's sample weights, Ch.7's purging, and now bet sizing — a fourth consumer of the same underlying
  bookkeeping.
- The probability-to-bet-size derivation (item 3) assumes the classifier's output probability is a
  meaningful, well-calibrated estimate of p[x=1] — the chapter cross-references external literature (Wu,
  Lin & Weng 2004) on how such probabilities should actually be derived/calibrated for SVM-type classifiers,
  implicitly flagging that a poorly calibrated probability would produce a poorly calibrated bet size. This
  is a real dependency this project would need to satisfy, not something to take for granted, if this
  sizing method is ever used.
- The dynamic-limit-price derivation assumes a single forecast price f_i per bet and a monotonic sizing
  function in market-price-to-forecast divergence — reasonable for the mechanism described, but a
  simplification relative to a market where the forecast itself might need to be updated more fluidly.

### Supporting evidence

- Item 1's opening example is a fully worked, concrete numeric illustration (specific price path, specific
  bet-size sequences, specific resulting P&L) — not just an assertion.
- The probability-to-bet-size formula (item 3) is derived rigorously from a standard hypothesis-testing
  argument (z-statistic, normal CDF) — a genuine mathematical derivation, not an ad hoc heuristic, and this
  project can independently verify the algebra.
- The dynamic bet-sizing/limit-price system (item 5) includes a fully worked numerical example in the text
  (specific calibration target m*=.95 at divergence x=10, resulting target position of 95 out of a max of
  100, resulting limit price ≈112.37) — concrete and independently checkable.
- No real financial dataset is used in this chapter — consistent with the pattern since Chapter 6: this is
  methodology/derivation, not an empirical finding about MNQ or any other specific instrument.

### Limitations

- None of the three "strategy-independent" sizing approaches, nor the probability-derived approach, nor the
  dynamic sizing/limit-price system, are validated in this chapter against real trading outcomes — they are
  presented as internally consistent mathematical constructions, with worked numerical examples confirming
  the arithmetic, not backtested comparisons showing one approach outperforms another. This is consistent
  with Part 2's pattern (derivation over demonstrated financial results) continuing into the start of Part 3.
- The chapter does not address how any of these sizing methods interact with RESEARCH_RULES.md's own §0.1 workflow,
  where position size is not a continuous confidence-scaled quantity but a binary "1 contract or 0 contracts"
  decision gated by whether the market-structure-determined stop clears the 3% affordability test at the
  minimum tradable size. This is a **significant structural mismatch worth flagging explicitly**, not
  glossed over: every sizing method in this chapter assumes a continuous or near-continuous position size
  (m ∈ [−1,1], scaled by a maximum position Q), which does not directly map onto a $400 account where the
  smallest tradable unit (1 MNQ contract) may already represent the entire affordable risk budget, leaving
  no room for graduated sizing on a single trade. These methods would become directly relevant only once
  the account has compounded enough for multi-contract sizing to be meaningful (RESEARCH_RULES.md §0.1's own noted
  easing-with-compounding), or if applied to the frequency/selectivity of *how many* trades are taken rather
  than the size of any single trade.

### How this relates to project objectives

- **The concurrency machinery is now confirmed as a fifth downstream consumer of Chapter 4's t1/overlap
  bookkeeping** (after Ch.6's `max_samples=avgU`, Ch.7's train/test overlap definition, Ch.8's MDA-requires-
  `PurgedKFold`, Ch.9's hyperparameter search) — this is now unambiguously the single most-reused piece of
  infrastructure in the book so far, worth treating as a first-class, early Phase 3 engineering priority if
  this project ever needs any of MDA, purged CV, RF overfitting control, or concurrency-based sizing.
- **Directly relevant to, but not directly applicable to, RESEARCH_RULES.md §0.1.** As flagged in Limitations above,
  this chapter's sizing methods assume continuous position sizing, which doesn't fit this project's current
  $400/1-contract/binary-affordability reality. The one clearly transferable idea, independent of that
  mismatch, is the **general principle that sizing must be treated as seriously as signal generation** (item
  1's opening example) — this doesn't need continuous sizing to be true, and is already implicitly honored
  by RESEARCH_RULES.md's strict reject-if-unaffordable rule (a trade is either taken at full appropriate size or not
  taken at all, never mis-sized to force a fit).
- **The probability-to-bet-size hypothesis-test derivation (item 3) is the most likely of this chapter's
  methods to matter later**, specifically once/if this project's account has compounded enough to size
  multiple contracts, or if a meta-labeling classifier (already a logged candidate architecture, opportunity
  #6) is used to decide *whether* to take a trade at all — the same probability output could, in principle,
  inform a graduated accept/reject or eventual multi-contract sizing decision, rather than a binary
  accept/reject. Logged as a forward-looking design option, not a current recommendation.

### Comparison with previously read chapters

- **Fifth consecutive concrete reuse of Chapter 4's machinery**, and the clearest case yet of a single Part-1
  tool underpinning material across three different subsequent parts (Modelling: Ch.6-9; now Backtesting:
  Ch.10) — strongly reinforcing the "Part 1 is foundational infrastructure, not an independent set of
  options" reading that has held since Chapter 6.
  **Direct reuse of Chapter 3's meta-labeling** as one of the three sizing approaches — the second concrete
  consumption of that concept (after being logged as a candidate Phase 5-9 architecture in Ch.3's own notes),
  now shown to have a specific, additional use (sizing, not just accept/reject filtering) beyond what Ch.3
  itself described.
- **Consistent with Part 2's evidentiary register**: no real financial dataset, worked numerical/synthetic
  examples only — this is the first chapter of Part 3 but continues, rather than breaks, the derivational
  pattern established in Ch.6-9.
- **The first chapter to surface a structural mismatch with RESEARCH_RULES.md's current design, rather than either
  a convergence or an unrelated tension.** This is a new category, distinct from Tension #1 (a genuine
  disagreement about data structure) — here, the book's methods aren't wrong, they are simply built for a
  different capital regime (continuous position sizing) than this project's current one (binary,
  affordability-gated, single-contract). Logged as a scoping note for when (not whether) this material
  becomes directly actionable, not a tension requiring resolution now.

### Established methodology vs. opinion vs. author's own contribution

- **Author's own contribution, cited to his own prior work**: the Gaussian-mixture-on-concurrency method
  cites López de Prado and Foreman (2014) — the author's own earlier paper, not third-party literature.
- **Author's own contribution, original to this book**: the budgeting approach, the probability-to-bet-size
  hypothesis-test derivation, the averaging/discretization turnover-control techniques, and the dynamic
  sizing/limit-price sigmoid system all appear to be presented as the author's own constructions, with the
  probability-calibration references (Wu, Lin & Weng 2004; Hastie & Tibshirani 1998) cited only for the
  underlying probability-estimation technique, not the bet-sizing application itself.
- **Left as an unresolved design choice, explicitly**: sigmoid vs. power function for dynamic sizing — the
  author presents both, states their differing curvature properties, and explicitly leaves the power
  function's full derivation as an exercise, i.e., does not claim one is superior.

### Open questions requiring future validation

- **Q10.1**: Do any of this chapter's continuous position-sizing methods become relevant to this project
  before the account compounds well beyond $400 (i.e., before multi-contract sizing is realistic), or should
  they be treated as entirely deferred until then? Open scoping question, not urgent.
- **Q10.2**: Could the probability-to-bet-size hypothesis-test derivation be repurposed for a *binary*
  accept/reject decision (rather than continuous sizing) at this project's current account size — e.g., only
  taking a trade if the implied z-statistic clears some threshold — as a way to make use of a future
  meta-labeling classifier's output without requiring continuous position sizing? An interesting, currently
  speculative bridge between this chapter's machinery and RESEARCH_RULES.md's actual current capital constraints.

### Research opportunities identified (not implemented)

- **Phase 3 engineering priority (elevated by this chapter)**: build the t1/overlap-interval bookkeeping
  (bet start/end times, concurrency counts) as shared, reusable infrastructure early, given it is now
  confirmed load-bearing for five distinct downstream uses (RF overfitting control, purged CV, MDA, bet
  sizing, and — per Ch.4 itself — sample weighting and sequential bootstrap).
- **Phase 5-9 (conditional, deferred)**: revisit the probability-to-bet-size derivation once/if a
  meta-labeling classifier is built and once/if the account has compounded enough for graduated sizing to be
  meaningful — not before.
- **Phase 8 (conditional, speculative)**: explore Q10.2 — whether a z-statistic-thresholded version of the
  probability-to-bet-size logic could serve as a principled binary accept/reject rule compatible with this
  project's current single-contract capital constraint, as an alternative to a plain probability-threshold
  cutoff.

---

## Chapter 11 — The Dangers of Backtesting

### Core ideas

1. **The chapter's second stated maxim, as central as Ch.8's first**: "Backtesting while researching is like
   drinking and driving. Do not research under the influence of a backtest." The precise claim: **a backtest
   is not an experiment** — it "guarantees nothing," proves nothing, and cannot be repeated under controlled
   conditions the way a physics experiment can, because "the past would not repeat itself." Its legitimate
   role is a narrow one: a sanity check on bet sizing, turnover, cost resilience, and scenario behavior —
   not a tool for discovering or improving a strategy.
2. **The "seven sins" catalogue (Luo et al. 2014, Deutsche Bank)**: survivorship bias, look-ahead bias,
   storytelling (making up an ex-post explanation for a random pattern), data mining/data snooping (training
   on the testing set), transaction-cost mismodeling, outlier-driven strategies, and shorting-cost blindness.
   Presented explicitly as "usual suspects" / beginner-level errors, contrasted directly with the harder
   problem the chapter actually cares about (item 3, below).
3. **The central, load-bearing argument of the chapter: even a flawless backtest is probably wrong.**
   Reasoning given precisely: a backtest free of the seven sins still doesn't protect against selection bias
   across the researcher's own cumulative history of backtests — "only an expert can produce a flawless
   backtest," and becoming an expert means having already run thousands of backtests, so "the better you
   become at it, the more likely false discoveries will pop up." This reframes overfitting as a property of
   the *researcher's process over time*, not just of any single backtest's construction — a genuinely
   different, more corrosive failure mode than the seven sins, which are all fixable by care within one test.
4. **"The purpose of a backtest is to discard bad models, not to improve them."** Directly, explicitly
   connects to Chapter 8's "backtesting is not a research tool" maxim: feature importance is a legitimate
   research tool because it is derived ex-ante (before simulating performance); a backtest is not, because
   adjusting a model based on backtest results is "a waste of time... and it's dangerous" — the correct
   discipline is to fully specify the model using everything covered in Chapters 1-10 *before* ever running
   a backtest, and if it fails, start over rather than iterate on the same backtest.
5. **Six concrete recommendations for reducing (not eliminating) backtest overfitting**: (a) develop models
   for entire asset classes/universes rather than single securities — a strategy profitable on only one
   instrument, however good it looks, is likely a false discovery; (b) apply bagging (Ch.6) as an overfitting
   check — if bagging *hurts* performance, the un-bagged result was likely fit to a small number of
   observations/outliers; (c) do not backtest until all research (Ch.1-10) is complete; (d) log every backtest
   run on a dataset so the deflated Sharpe ratio / probability of backtest overfitting can be computed on the
   final selected result; (e) simulate scenarios, not just history (Ch.12) — history is one realized random
   path among many possible ones, and a strategy should be robust across a wide range of scenarios, not just
   the one that happened; (f) if the backtest fails, start over from scratch rather than reusing/patching the
   failed attempt.
6. **The probability of backtest overfitting (PBO) via combinatorially symmetric cross-validation (CSCV)**
   (Bailey et al. 2017a), given in full derivational detail: split the N-trials × T-observations performance
   matrix M into S equal row-wise submatrices; form all C(S, S/2) combinations of "training" vs. "testing"
   submatrix groups; for each combination, find the in-sample-optimal configuration n*, look up its
   out-of-sample rank among all N configurations, convert that rank to a logit λ_c; PBO is the fraction of
   those logits below zero (i.e., the probability that the IS-optimal choice actually underperforms the OOS
   median). A worked example is shown (Figures 11.1/11.2) with a reported PBO of 0.74 — the IS-optimal
   strategy has a 74% chance of being OOS-median-or-worse, a stark, concrete illustration of exactly the
   corrosive process failure mode item 3 describes.
7. **A precise, load-bearing critique of the walk-forward method's most common defense**, previewing
   Chapter 12: proponents argue historical (forward) order avoids "predicting the past," but the author
   counters that walk-forward and walk-backward backtests are equally overfittable — if the forward-only
   argument were actually sound, walk-backward backtests should systematically underperform walk-forward
   ones, and empirically they don't. This is flagged here but developed fully in Ch.12, not resolved in
   Ch.11 itself.

### Assumptions

- The PBO/CSCV method assumes the chosen performance metric (e.g., Sharpe ratio) can be validly estimated
  on subsamples of the full series — explicitly flagged by the author as an assumption to check (e.g., an
  IID-Normal assumption on Sharpe-ratio slices), not asserted as universally valid.
- The "flawless backtest is probably wrong" argument assumes the researcher has, in fact, run many backtests
  over time (their own or across the field) — a reasonable assumption for an experienced quant but worth
  noting explicitly as the load-bearing premise, since a genuinely first-ever backtest on a dataset would
  not carry the same cumulative selection-bias risk (though RESEARCH_RULES.md's own variant-budget discipline exists
  precisely to prevent this project from ever being in that "many backtests, untracked" position in the
  first place).

### Supporting evidence

- The PBO/CSCV worked example (Figures 11.1, 11.2) reports concrete numbers (PBO = 0.74, an OOS-performance-
  degradation regression with reported R² = 0.17) from what appears to be the same or similar underlying
  study apparatus described formally — a genuine quantitative illustration, not just a verbal argument.
- The "flawless backtest is still probably wrong" claim is reasoned from the same well-established multiple-
  testing logic already encountered in Ch.8 (repeated testing inflates false-discovery risk) — internally
  consistent with material already independently checked in this project's own notes, not a new unverified
  claim.
- The walk-forward-vs-walk-backward critique (item 7) is an empirical claim (walk-backward backtests don't
  systematically underperform walk-forward ones) stated without an in-chapter citation or dataset — flagged
  as an assertion to hold provisionally pending Chapter 12's fuller treatment, per RESEARCH_RULES.md §0.12's own
  discipline of not treating an unsupported claim as settled just because it appears confident in print.

### Limitations

- The five exercises (11.1-11.5) are genuinely instructive but not resolved within the chapter text itself —
  they pose classic spurious-correlation and lookahead scenarios (seasonally-adjusted data misalignment,
  signal-at-close-executed-at-close, arcade revenue vs. CS doctorates, the "sell in September" seasonality,
  a P/E-ratio-quartile long-short backtest) for the reader to diagnose. Useful as a self-test but not
  additional evidence beyond what's already stated in the chapter body.
- The chapter's recommendations (item 5) are presented as harm-reduction, explicitly not a solution: "there
  is no easy way to prevent overfitting, a number of steps can help reduce its presence" — the author is
  careful not to overclaim that following these six steps eliminates the risk, consistent with RESEARCH_RULES.md's
  own "truth over success" principle of not presenting mitigations as guarantees.

### How this relates to project objectives

- **Directly, powerfully validates RESEARCH_RULES.md's variant-budget discipline as necessary, not just prudent.**
  The "flawless backtest is probably wrong because expertise implies many prior backtests" argument is the
  single strongest argument encountered so far in this corpus for why a hard, declared, tracked ceiling on
  the number of variants/backtests attempted (RESEARCH_RULES.md §0.5/§0.7/§0.8) is not a bureaucratic nicety but a
  direct countermeasure to this chapter's central failure mode. The PBO/CSCV formula additionally gives
  RESEARCH_RULES.md's existing "deflated Sharpe ratio and/or PBO" requirement (§0.5) its full, concrete
  implementation — previously named but not derived in this project's own documentation.
- **Directly reinforces RESEARCH_RULES.md's "truth over success" principle (§1) and the discipline of accepting a
  null result**: "if the backtest fails to identify a profitable strategy, start from scratch... resist the
  temptation of reusing those results" is precisely the discipline RESEARCH_RULES.md already commits to (never
  forcing a result, treating a well-supported negative finding as legitimate) — an independent, source-level
  confirmation of a principle this project already holds.
- **The "backtest discards, does not improve" framing is a sharp, actionable operating rule for Phase 9-10**:
  it implies this project's own eventual backtesting phase must not be used iteratively to tune a strategy
  — the strategy's logic must be fully fixed (per the pre-registration/variant-budget discipline already in
  place) before the one-shot 2025 holdout (RESEARCH_RULES.md §0.8) is ever touched, and arguably before the 2024
  validation block is touched more than the declared number of times.
- **The single-instrument-vs-universe recommendation (item 5a) directly bears on this project's single-
  instrument (MNQ-only) scope**: the chapter's own words are that a strategy profitable on only one
  security "is likely a false discovery," and this project is, by design, MNQ-only. This is a real,
  unresolved tension worth surfacing explicitly (see Tension log below) — not a reason to abandon the
  MNQ-only scope, but a genuine question this project needs an explicit, reasoned answer to, not a silent
  pass.

### Comparison with previously read chapters

- **Chapter 8's "backtesting is not a research tool" and Chapter 11's "drinking and driving" maxim are the
  same principle, stated twice from complementary angles**: Ch.8's version is about the *reason* (feature
  importance is ex-ante, backtesting is ex-post/story-prone); Ch.11's version is about the *process discipline*
  (never iterate a model based on a backtest's result). Together they form a single, doubly-reinforced
  argument, not two separate findings.
- **Direct callback to Chapter 6's bagging** (item 5b: bagging as an overfitting diagnostic — if bagging
  hurts performance, the base result was overfit to a small/outlier-driven sample) — a sixth concrete
  instance of earlier machinery being reused for a new purpose, though this one is diagnostic rather than
  a load-bearing computational dependency like Ch.4's concurrency machinery.
- **Direct callback to Chapter 7's purging** (§11.2's brief note, previewing Ch.12, that walk-forward
  backtests commonly leak when a training-set observation's `t1` value falls inside the testing period —
  the same purging discipline, now applied to backtest construction itself, not just CV folds).
- **New category confirmed, not just Ch.10's isolated case**: the single-instrument-vs-universe
  recommendation is a second instance (after Ch.10's continuous-sizing mismatch) of AFML material being
  correct in general but creating a genuine, unresolved scoping question for this specific project's design
  — worth tracking as a recurring pattern, not a one-off.

### Established methodology vs. opinion vs. author's own contribution

- **Established, cited to named external sources**: the "seven sins" catalogue (Luo et al. 2014, Deutsche
  Bank) is explicitly attributed, not the author's own list — correctly treated by the chapter itself as
  the "beginner" layer of the problem, with the author's own contribution being the deeper, harder claim
  (item 3) built on top of it.
- **Author's own contribution, extensively self-cited**: the PBO/CSCV methodology (Bailey, Borwein, López de
  Prado & Zhu 2017a) and the deflated Sharpe ratio (Bailey & López de Prado 2014b) are the author's own
  published research, not third-party findings — this chapter is where RESEARCH_RULES.md's existing "deflated Sharpe
  ratio and/or PBO" citation (§0.5) is fully grounded in its actual source for the first time in this
  project's reading.
- **Opinion/recommendation, explicitly flagged as harm-reduction rather than a solution**: the six numbered
  recommendations (item 5) — the author states directly there is no easy way to prevent overfitting, only
  ways to reduce it, which this project should weight accordingly (useful practice, not a guarantee).

### Open questions requiring future validation

- **Q11.1**: Does this project's MNQ-only scope conflict with the chapter's own stated view that a
  single-security strategy is "likely a false discovery"? This needs an explicit, reasoned position — e.g.,
  whether robustness can instead be demonstrated via the corpus's own cross-regime diversity (2020-2025
  spans COVID crash, 2021 trend, 2022 bear, 2023-24 recovery, per RESEARCH_RULES.md §0.8) as a substitute for
  cross-instrument diversity, or whether this is a genuine, accepted limitation of the project's scope.
  High-priority open question — logged as a genuine tension requiring a stated position before Phase 9-10.
- **Q11.2**: Is the claim that walk-backward and walk-forward backtests are equally overfittable (used here
  to critique WF's main defense) actually well-supported, or is it an assertion awaiting Chapter 12's fuller
  treatment? Open, deferred explicitly to the next chapter by the book's own structure.

### Research opportunities identified (not implemented)

- **Phase 2 (variant-budget design)**: use this chapter's "flawless backtest is probably wrong because of
  cumulative expertise" argument as the explicit, stated justification for why RESEARCH_RULES.md's variant budget
  must be declared and tracked *before* any backtesting begins, not just as a general best practice.
- **Phase 10 (backtesting)**: implement the PBO/CSCV procedure (Bailey et al. 2017a) as this project's
  concrete method for RESEARCH_RULES.md §0.5's existing "probability of backtest overfitting" requirement, now that
  its full mechanics are available from the source rather than only cited by name.
- **Phase 9/10 (must resolve before backtesting begins)**: explicitly resolve Q11.1 — state this project's
  position on single-instrument vs. cross-universe validation, and if the position is "cross-regime
  diversity substitutes for cross-instrument diversity," document the reasoning, not just assume it.
- **Phase 6/9 (bagging-as-diagnostic)**: when/if this project ever tests an ensemble-based strategy
  component, apply the "does bagging hurt performance" check (item 5b) as a concrete overfitting diagnostic,
  not only as a variance-reduction technique per Ch.6's original framing.

---

## Chapter 12 — Backtesting through Cross-Validation

### Core ideas

1. **The walk-forward (WF) method's three specific disadvantages, now fully developed** (previewed in
   Ch.11): (a) a single historical path is tested, which is easy to overfit; (b) WF is not necessarily
   representative of future performance, since it can be biased by the particular sequence of the data — a
   concrete illustration is given (an S&P 500 strategy backtested from 2007 would train "market neutral"
   through the 2007-09 crash, then be swamped by a long rally through 2017, producing very different results
   than the reverse chronological order would); (c) initial decisions are trained on a smaller fraction of
   the data, so a warm-up period causes most decisions to rely on a disproportionately small slice of total
   information (a precise fraction is derived: only (3/4)t0/T-ish of the average dataset is used for the
   first half of decisions). **This resolves Q11.2**: the walk-forward-vs-walk-backward critique from Ch.11
   is not just an assertion — it's grounded in disadvantage (b) here, the sequence-dependence problem, with
   a concrete worked illustration (the 2007-2017 S&P 500 example) rather than a bare claim.
2. **The cross-validation (CV) backtesting method, defined precisely**: rather than a single historical
   simulation, split into training/testing sets not constrained by chronological order (e.g., train on
   2009-2017, test on 2008) — this deliberately sacrifices "historical accuracy" to instead ask "how would a
   classifier ignorant of this specific period perform on it," i.e., stress-testing against a scenario the
   model never saw, regardless of when the scenario actually occurred. Explicit tradeoffs given: CV tests k
   alternative scenarios (only one of which is the literal historical sequence), uses equal-sized decision
   sets (comparable across periods), and achieves the longest possible OOS simulation (no warm-up subset
   needed) — but still produces only one path per observation, has no historical interpretation, and
   requires "extreme care" to avoid leakage since the training set no longer trails the testing set (a direct
   callback to Chapter 7's purging/embargo).
3. **Combinatorial Purged Cross-Validation (CPCV)** — presented as the author's own new method, addressing
   the shared core weakness of both WF and CV: both generate only a single backtest path. CPCV partitions T
   observations into N groups, forms all C(N, N−k) training/testing splits for a k-group testing set, purges
   overlapping labels via Chapter 7's `PurgedKFold` directly, and combines the resulting per-group forecasts
   into φ[N,k] = (k/N)·C(N,N−k) distinct backtest *paths* — from which an entire **empirical distribution**
   of the strategy's Sharpe ratio can be derived, not just a single point estimate. Worked example given
   (N=6, k=2 → 15 splits, φ=5 paths), with the number of paths and the training-set-size fraction θ=1−k/N
   both derived and traded off explicitly (k=2 is recommended as usually sufficient in practice).
4. **The formal argument for why CPCV reduces false discoveries, not just adds more paths**: using the
   expected-maximum-of-IID-Normal-samples approximation (E[max] ≈ √(2·log(I)), cited to Bailey et al. 2014),
   the chapter shows that if I strategies are backtested on an instrument with *true* Sharpe ratio zero
   (a martingale), the expected *maximum* observed Sharpe ratio among them still grows with I purely from
   selection — this is the same "false discoveries compound with more trials" logic from Ch.8/Ch.11, now
   applied specifically to explain *why* WF's single-path, high-variance estimate is so prone to false
   discoveries. CPCV's fix: because it derives the sample **mean** Sharpe ratio across φ correlated paths
   (with average correlation ρ̄ < 1), its variance is provably lower than the single-path variance
   (σ²[μ] = φ⁻¹σ²(1+(φ−1)ρ̄) ≤ σ²), and in the limit φ→∞, CPCV's variance → 0 — meaning CPCV would
   eventually recover the *true* Sharpe ratio and eliminate selection bias entirely (an idealized limit; φ is
   bounded in practice, but the direction of the effect is what matters for finite φ too).
5. **A pointed, concrete illustration of CPCV's practical anti-overfitting power**: a researcher submits an
   overfit WF-backtested strategy to a journal; a referee demands a CPCV re-run with specified N, k; because
   the researcher didn't know in advance which paths would be tested, "his overfitting efforts will be easily
   defeated" — CPCV's combinatorial, pre-specifiable structure makes it resistant to the same post-hoc
   cherry-picking a single WF path is vulnerable to.

### Assumptions

- The CV method's core tradeoff (historical accuracy for scenario generality) is explicitly stated as a
  choice, not a free lunch — the author does not claim CV backtesting tells you what *would have* happened,
  only what *might* happen under a scenario the model never saw.
- The false-discovery/CPCV variance argument assumes strategies' Sharpe ratios are approximately Normally
  distributed with a true mean of zero for the illustrative martingale case — an illustrative simplification
  to make the selection-bias mechanism transparent, not a claim about any specific real strategy's actual
  distribution.
- CPCV's leakage protection assumes `PurgedKFold` (Ch.7) is applied correctly to every training/testing pair
  in every combination — a real implementation burden as N and k grow, not addressed as a computational
  cost concern in this chapter (deferred implicitly to the reader's own engineering).

### Supporting evidence

- The WF sequence-dependence disadvantage is illustrated with a concrete, checkable historical scenario
  (S&P 500 2007-2017), not just asserted.
- The CPCV path-count and variance formulas (φ[N,k], σ²[μ]) are derived mathematically within the chapter,
  with worked numeric examples (N=6,k=2 → 15 splits, 5 paths) — an independently verifiable derivation, not
  merely cited.
- The core "false discoveries scale with number of trials" argument is the same well-established statistical
  logic already independently checked in this project's own notes for Ch.8 and Ch.11 — internally consistent
  with earlier chapters, not a new unverified claim requiring separate validation.
- No real financial dataset is used in this chapter — consistent with the pattern since Chapter 6: pure
  methodology/derivation, illustrated with worked toy examples (N=6 groups) rather than actual MNQ or other
  market data.

### Limitations

- CPCV directly resolves the *single-path* weakness of WF/CV, but does **not** by itself resolve Tension #3
  (single-instrument vs. cross-universe validation) — multiple backtest paths on the same MNQ-only corpus is
  a different kind of robustness (robustness to which *slice of history* was tested) than robustness across
  different *instruments*. This project should not conflate "we now have a CPCV Sharpe-ratio distribution"
  with "we've addressed the single-security concern from Ch.11" — they are separate axes and Tension #3
  remains fully open regardless of which backtesting method is eventually chosen.
- The chapter does not address the computational cost of CPCV at this project's actual data scale (72 months
  of 1-minute bars) — the number of combinations C(N, N−k) can become very large for realistic N, and no
  guidance is given here on choosing N practically for a dataset this size (k=2 is recommended generally,
  but N's relationship to available compute is left unaddressed).

### How this relates to project objectives

- **Resolves Q11.2 and substantially deepens Convergence #7.** The walk-forward critique previewed in
  Chapter 11 is now fully grounded (the 2007-2017 illustration), and CPCV gives RESEARCH_RULES.md's existing
  provisional walk-forward corpus split (§0.8: 2020-23 dev / 2024 validation / 2025 holdout) a genuinely
  superior, source-recommended alternative to consider: rather than a single walk-forward path through the
  2020-23 development block, this project could generate a CPCV-style distribution of Sharpe ratios across
  many purged combinatorial paths within that same block, retaining the untouched 2025 holdout exactly as
  designed. This is a candidate, evidence-backed refinement to Phase 2/10's methodology — not yet adopted,
  since RESEARCH_RULES.md's own discipline requires cumulative Phase 1 evidence and this project's own validation
  before changing an already-designed procedure.
- **Directly strengthens RESEARCH_RULES.md §0.5's existing purged/embargoed CV and deflated-Sharpe/PBO requirements**
  by giving a third concrete method (after PBO/CSCV in Ch.11) for producing a *distribution*, not a point
  estimate, of a strategy's performance — directly useful for eventually computing a deflated Sharpe ratio
  with an honestly estimated variance.
- **A caution worth carrying forward explicitly**: CPCV's benefits are about path diversity within a fixed
  dataset, not about the number of genuinely independent trials attempted (that remains RESEARCH_RULES.md's own
  variant-budget's job) — this project must not mistake "we used CPCV" for "we've addressed multiple-testing
  risk across different hypotheses," since CPCV addresses variance in estimating *one* strategy's
  performance, not selection bias across *many different* candidate strategies (that's PBO's job, per
  Ch.11). These are complementary, not substitutable, tools.

### Comparison with previously read chapters

- **Chapter 7's `PurgedKFold` is explicitly reused as a direct structural component of CPCV** — a seventh
  instance of Part 1/early-Part-2 machinery underpinning later material (after Ch.4's five uses and Ch.7's
  own reuse pattern), reinforcing the by-now well-established "prerequisite toolkit" reading.
  **Chapter 11's PBO/CSCV and Chapter 12's CPCV share the same underlying logic** (multiple correlated
  subsample-based estimates reduce variance / expose overfitting more reliably than a single point estimate)
  but solve different, complementary problems: PBO asks "did we select an overfit strategy among many
  candidates?"; CPCV asks "how uncertain is our performance estimate for *this one* candidate, given only one
  historical path exists?" This distinction (flagged explicitly above under Limitations/How this relates)
  is an important clarification this project's own methodology should preserve, not blur.
- **Consistent evidentiary register with Chapters 6-11**: purely derivational/methodological, illustrated
  with small worked toy examples, no real financial dataset — the seventh consecutive chapter of this kind
  since Part 2 began.
- **No new tension found.** This chapter resolves an existing open question (Q11.2) and reinforces existing
  convergences rather than introducing a new one. Tensions #1 and #3 remain the two outstanding items in the
  book after 12 of 22 chapters, with Tension #3 unaddressed by this chapter's content (see Limitations above)
  despite initially looking like it might bear on it.

### Established methodology vs. opinion vs. author's own contribution

- **Established, standard**: the general logic of expected-maximum-of-IID-Normal-samples (cited to Bailey
  et al. 2014 for the specific approximation formula, itself a well-known order-statistics result).
- **Author's own contribution, explicitly original ("In this section I will present a new method... I call
  it...")**: the Combinatorial Purged Cross-Validation (CPCV) method itself — clearly and directly
  attributed to the author as new, not adapted from elsewhere, distinct from the CV backtesting method
  (which the author frames as a known technique he is formalizing/adapting for backtesting purposes, not
  inventing).
- **No opinion/practitioner-hedge language flagged** in this chapter distinct from what's already logged —
  the recommendation "k=2 is often enough" is presented as practical guidance, mild and appropriately
  qualified ("in practice"), consistent with the book's general register elsewhere.

### Open questions requiring future validation

- **Q12.1**: Is CPCV computationally tractable at this project's actual corpus scale (72 months of 1-minute
  OHLCV bars, i.e., a very large T), and what N/k combination would be practical given available compute?
  Open, concrete Phase 2/3 design question if CPCV is adopted.
- **Q12.2**: Should this project replace or supplement its provisional walk-forward corpus split (RESEARCH_RULES.md
  §0.8) with a CPCV-style path distribution within the 2020-23 development block, retaining the 2025
  one-shot holdout unchanged? Open, high-value candidate methodology refinement for the end-of-Phase-1
  synthesis, not yet adopted.

### Research opportunities identified (not implemented)

- **Phase 2/10 methodology (high-value candidate)**: evaluate replacing or supplementing the single
  walk-forward path through the 2020-23 development block with CPCV, generating an empirical Sharpe-ratio
  distribution rather than a single point estimate, while keeping the 2025 holdout completely untouched
  exactly as already designed.
- **Phase 10 methodology**: explicitly distinguish and use both PBO/CSCV (Ch.11 — selection bias across
  many candidate strategies) and CPCV (Ch.12 — estimation variance for one candidate strategy) as
  complementary, not substitutable, validation tools.
- **Phase 2/3 (conditional on CPCV adoption)**: resolve Q12.1's computational-tractability question before
  committing to CPCV as this project's backtesting method at full corpus scale.

---

## Chapter 13 — Backtesting on Synthetic Data

### Core ideas

1. **The chapter's core move: derive the optimal trading rule (OTR) — the profit-taking/stop-loss pair,
   explicitly identified as the same horizontal barriers as Chapter 3's triple-barrier method — directly
   from the stochastic process assumed to generate returns, rather than from a historical backtest at all.**
   This is presented as a way to sidestep backtest overfitting entirely for this one specific decision (the
   exit-threshold calibration), rather than merely detecting overfitting after the fact (PBO, Ch.11) or
   reducing its variance (CPCV, Ch.12). Explicitly scoped: this addresses *exit corridor* optimization given
   a position already exists, not entry/exit threshold determination for initiating a position (that's left
   to Bertram 2009, cited but not covered here).
2. **A discrete Ornstein-Uhlenbeck (O-U) process** is chosen as the worked example (mean-reverting price
   process, P_t = (1−φ)·target + φ·P_{t-1} + σ·ε_t, IID Normal shocks) — explicitly chosen because it's a
   canonical case where overfitting would be *most* damaging (serial correlation in returns), not because
   O-U is claimed to be the right model for any specific instrument. The author derives the process's full
   Gaussian distribution in closed form (mean and variance as an explicit function of t) and its stationarity
   condition (φ ∈ (−1,1)), and separately derives the process's half-life τ = −log[2]/log[φ] — directly
   reusable for converting between an interpretable "how many bars until mean-reversion is half-complete"
   quantity and the model's own φ parameter.
3. **The five-step numerical algorithm** for finding the OTR for any given process specification (not just
   O-U): (1) estimate {σ,φ} from the linearized O-U equation via OLS; (2) build a mesh/Cartesian product of
   candidate (stop-loss, profit-target) pairs; (3) simulate a large number of synthetic paths (e.g., 100,000)
   under the fitted process, with a maximum holding period imposed as a vertical barrier (explicitly
   identified as the same vertical barrier as the triple-barrier method); (4) for every mesh node, run all
   simulated paths through that node's exit logic and compute the resulting Sharpe ratio; (5) use the
   resulting Sharpe-ratio surface in one of three ways — find the single (stop, target) pair that maximizes
   Sharpe outright, or fix one of the two thresholds externally (e.g., a strategy-specified profit target, or
   a fund-mandated maximum stop-loss) and optimize only the other. This third use case is a genuinely
   valuable design pattern: the OTR machinery gracefully degrades to a *conditional* optimization when one
   side of the exit is fixed by an external constraint.
4. **A full Python implementation is given** (Snippets 13.1–13.2) — this is directly reusable code
   architecture (estimate process parameters → mesh of exit pairs → Monte Carlo simulate paths under the
   fitted process → compute Sharpe per mesh node), not just a description.
5. **Experimental results (heat-maps across 25 parameter combinations of forecast level, half-life, and
   sign) reveal a clear, mechanism-grounded pattern**: with zero long-run equilibrium (market-maker-like,
   no directional edge) and short half-life, the optimal rule is a small profit target with a wide stop-loss
   (hold through drawdowns for a small, likely gain); as half-life grows toward a random walk, the
   Sharpe-ratio surface flattens and eventually shows no consistent pattern at all — the algorithm itself
   "prevents overfitting by recognizing that performance exhibits no consistent pattern, indicating there is
   no optimal trading rule" (a genuinely important, self-aware negative-result capability: the method can
   tell you honestly when no reliable OTR exists, rather than always returning some best-of-mesh answer).
   With positive long-run equilibrium (position-taker/hedge-fund-like, genuine directional edge), optimal
   profit-taking and stop-loss both shift to reflect the edge, and Sharpe ratios are markedly higher —
   diminishing as half-life grows (closer to a random walk) exactly as expected.
6. **A stated, explicitly labeled conjecture, not a proof**: "given a financial instrument's price
   characterized by a discrete O-U process, there is a unique optimal trading rule... that maximizes the
   rule's Sharpe ratio." The author is unusually candid about the epistemic status here: no closed-form proof
   is given, the conjecture is supported only by consistent experimental results, and the author explicitly
   argues that *proving* it is not worth pursuing given how cheaply and reliably it can be verified
   numerically for any specific case — "the probability that this conjecture is false is negligible relative
   to the probability that you will overfit your trading rule by disregarding the conjecture."

### Assumptions

- The entire method assumes the researcher has a *correctly specified* stochastic process for the
  instrument's price/return behavior — the O-U choice here is explicitly a worked example "for educational
  purposes," not a claim that O-U is the right model for any real market, let alone MNQ. **If the assumed
  process is wrong, the "OTR" derived from it is only optimal for the wrong process, not for reality** — this
  is a real, load-bearing assumption the chapter does not attempt to validate, and this project would need
  to independently test whether MNQ's returns are well-described by any mean-reverting process (O-U or
  otherwise) before this method could be applied honestly.
- The half-life/φ-parameter estimation (Step 1, OLS on the linearized O-U equation) assumes the linearization
  itself is a good approximation and that the residuals are genuinely IID Normal — not tested against real
  data in this chapter (the worked examples are all synthetic-parameter sweeps, not fitted to an actual
  instrument).
- The conjecture (item 6) is explicitly scoped to the O-U process specifically — the chapter states "the
  same approach can be applied to processes other than O-U" but does not claim the *conjecture itself*
  (uniqueness of the OTR) necessarily holds for every possible process family.

### Supporting evidence

- The experimental heat-map results (item 5) are the chapter's own reported empirical support — but they are
  synthetic (simulated under known O-U parameters), demonstrating the method's *internal consistency and
  behavior* (does it produce sensible, interpretable results across a range of parameters, including
  correctly reporting "no pattern" when none exists?) rather than validating the method against real market
  outcomes. This is consistent with Part 2/3's established pattern of synthetic validation without a real
  financial dataset — Exercise 13.2-13.4 explicitly assign the reader the task of fitting this to real
  E-mini S&P 500, Treasury, and WTI data, meaning the author has not himself reported that step's results.
- The five-step algorithm and its Python implementation are internally verifiable (this project could
  reproduce Snippets 13.1-13.2 directly), a step above a purely verbal description.
- The half-life formula and the O-U distribution's closed form are both cited to the author's own prior
  published work (Bailey & López de Prado 2013) with a specific proposition reference — traceable, not
  asserted from nothing.

### Limitations

- **This chapter's method has not been validated on MNQ, or on any real instrument, within the chapter
  itself.** The exercises explicitly defer that step to the reader (Exercise 13.2: "fit the time series of
  dollar bars of E-mini S&P 500 futures to an O-U process..."). Before this project could use this method,
  it would need to independently establish (a) whether MNQ's price/return series is plausibly mean-reverting
  at any timeframe relevant to this project's holding periods, and (b) if so, what the fitted {σ,φ}
  parameters actually are — neither of which can be assumed from this chapter alone.
- **Exercise 13.4 itself flags a concrete, load-bearing question this project must not skip**: it asks the
  reader to compare OTRs fitted before vs. after 3/15/2009 (i.e., pre- vs. post-financial-crisis) and asks
  whether they differ significantly — a direct, explicit acknowledgment that O-U parameters (and therefore
  any derived OTR) may be regime-dependent, not stable across a multi-year corpus. This is highly relevant
  to this project's own 2020-2025 corpus, which RESEARCH_RULES.md §0.8 already recognizes spans multiple distinct
  regimes (COVID crash, 2021 trend, 2022 bear, 2023-24 recovery) — this method, if adopted, would need
  either regime-specific recalibration or explicit testing of whether a single fitted OTR is stable across
  those regimes, not a single one-time fit to the whole corpus.
- The method as described optimizes only two exit parameters (horizontal barriers) with a fixed maximum
  holding period; footnote 3 explicitly notes that extending it to also optimize the vertical barrier
  (holding period) itself would only add a third mesh dimension without changing the procedure, but this is
  not actually done or demonstrated in the chapter.

### How this relates to project objectives

- **Directly, concretely relevant to RESEARCH_RULES.md §0.1/§0.2's stop/target determination — but with an important
  caveat that must not be glossed over.** RESEARCH_RULES.md §0.1 requires "the market determines the stop" — a
  stop derived from market structure (a swing point, a level, an invalidation condition), not an arbitrary
  distance. This chapter's method is a *different*, complementary kind of stop/target derivation: rather
  than a structural/geometric level, it derives a *statistically optimal* distance given an assumed
  underlying stochastic process. These are not in conflict — RESEARCH_RULES.md's "market determines the stop"
  principle could, in principle, be satisfied by a mean-reversion-process-derived stop if MNQ's price action
  around a specific mechanism genuinely behaves in a mean-reverting way — but this project must not treat
  this chapter's numerical-OTR machinery as a *replacement* for a structurally-grounded stop; the entry
  mechanism's own invalidation logic must still come first (RESEARCH_RULES.md §0.6 "name the loser"), and this
  method would only be appropriate for a specific mechanism if that mechanism's underlying price behavior is
  actually well-described by a mean-reverting (or other explicitly modeled) process — a hypothesis to test,
  not to assume.
- **Directly reinforces Chapter 11's "avoid overfitting the trading rule at the source, not just detect it
  after the fact" theme** — a third complementary tool now identified in this chapter alongside PBO
  (Ch.11, detects overfitting after the fact) and CPCV (Ch.12, reduces the variance of a performance
  estimate): this chapter's synthetic-data OTR derivation *avoids* one specific source of overfitting
  (fitting exit thresholds to a single historical path) by not using historical simulation for that decision
  at all. Three genuinely different, complementary anti-overfitting tools, not three versions of the same
  idea — worth stating explicitly in the end-of-Phase-1 synthesis.
- **Directly surfaces a concrete instance of the regime-non-stationarity concern already implicit in
  RESEARCH_RULES.md §0.8's corpus design** (Exercise 13.4's pre/post-2009 comparison) — this project's own corpus
  split (2020-23 dev / 2024 validation / 2025 holdout) already anticipates multi-regime data, but this
  chapter's exercise is a pointed, concrete reminder that *any* fitted-parameter method (not just this one)
  needs explicit regime-stability testing before being trusted across the full corpus, not fitted once and
  assumed stable.

### Comparison with previously read chapters

- **Chapter 3's triple-barrier structure is reused a third time** (after Ch.6/Ch.10's concurrency links to
  Ch.4, and Ch.10's direct meta-labeling reuse) — here, both the horizontal barriers (profit/stop) and the
  vertical barrier (max holding period) are explicitly identified as the same construct, with this chapter
  providing a genuinely new way to *calibrate* those barriers (via the underlying stochastic process) rather
  than treating their placement as a free parameter to backtest-optimize.
- **Distinct from, and complementary to, Chapters 11-12's anti-overfitting tools**: as noted above, PBO
  detects overfitting, CPCV reduces the variance of an estimate, and this chapter's method avoids one
  specific source of overfitting altogether by not backtesting the exit-threshold decision at all. This is
  the first chapter in Part 3 that proposes *not doing a historical backtest* for a specific decision, a
  qualitatively different strategy than the other two.
- **The most epistemically candid chapter in the book so far**: explicitly labeling its central claim a
  "conjecture," stating plainly that no proof is given, and explicitly arguing that a proof isn't worth
  pursuing given the cost/benefit of numerical verification. This is a notably different register from
  chapters presenting established results (Ch.4-5) or the author's own already-published, cited methods
  (Ch.10-12) — worth flagging in the end-of-Phase-1 synthesis as an example of the source material itself
  correctly distinguishing "reasonable hypothesis, not yet proven" from "established finding," which
  RESEARCH_RULES.md §6 already requires this project to do for its own claims.
- **No new tension found.** Consistent with the pattern since Ch.9, this chapter neither resolves nor
  contradicts Tensions #1 or #3 — it operates in a different area of the framework (exit-threshold
  calibration methodology) than either open tension concerns.

### Established methodology vs. opinion vs. author's own contribution

- **Author's own contribution, extensively self-cited**: the O-U closed-form distribution and half-life
  formula (Bailey & López de Prado 2013), and the synthetic-data OTR-derivation procedure itself, credited
  in the chapter's own footnote to Professor Peter Carr's contributions — an unusually direct acknowledgment
  of co-development, distinct from most other chapters' pure self-citation.
- **Explicitly and unusually labeled as unproven**: the OTR-uniqueness conjecture (item 6) — the author
  himself flags this as a conjecture supported by experiments, not a theorem, and gives an explicit,
  reasoned argument for why he considers pursuing a formal proof not worthwhile. This is the clearest
  self-labeled "reasonable hypothesis, not established fact" claim encountered in the book so far.
- **Established, general technique**: OLS parameter estimation and Monte Carlo simulation are standard
  statistical/numerical tools, not original to this chapter, correctly used here as building blocks rather
  than presented as novel.

### Open questions requiring future validation

- **Q13.1**: Is MNQ's price/return behavior, at whatever timeframe(s) a future validated entry mechanism
  operates on, plausibly well-described by a mean-reverting (O-U or similar) process — for the specific
  price action following that mechanism's entry signal, not for MNQ prices in general? A necessary
  precondition before this chapter's OTR method could be honestly applied to any specific strategy. Open,
  concrete Phase 5+ test, strictly conditional on first having a validated mechanism to test it against.
- **Q13.2**: If a mean-reverting process does fit some specific mechanism's post-entry price behavior, are
  the fitted {σ,φ} (and therefore the derived OTR) stable across this project's 2020-2025 corpus's distinct
  regimes, or would they require regime-specific recalibration (per Exercise 13.4's own explicit prompt)?
  Open, Phase 5-8 design question, strictly conditional on Q13.1.

### Research opportunities identified (not implemented)

- **Phase 5+ (conditional, strictly gated on having a validated entry mechanism first)**: if a future
  validated mechanism's post-entry price behavior is plausibly mean-reverting, apply this chapter's
  five-step synthetic-data procedure to derive a statistically-optimal exit-threshold pair for that specific
  mechanism, as a complement to (not a replacement for) a structurally-grounded invalidation stop per
  RESEARCH_RULES.md §0.1/§0.6.
- **Phase 5+ (conditional)**: before trusting any such derived OTR across the full 2020-2025 corpus, test
  Q13.2 explicitly — check parameter stability across the corpus's distinct regimes, following Exercise
  13.4's own suggested pre/post-regime-split comparison methodology.
- **End-of-Phase-1 synthesis note**: log this chapter, PBO (Ch.11), and CPCV (Ch.12) explicitly as three
  distinct, complementary anti-overfitting tools (detect / reduce variance of / avoid at the source) rather
  than overlapping alternatives — a clarifying framing worth stating directly in the Phase 1 synthesis
  document.

---

## Chapter 14 — Backtest Statistics

### Core ideas

1. **A comprehensive taxonomy of backtest reporting statistics**, organized into seven categories: general
   characteristics (time range, AUM, capacity, leverage, position sizing, long/short ratio, bet frequency,
   holding period, turnover, correlation to underlying), performance (PnL, annualized return, hit ratio,
   average return from hits/misses), runs/drawdowns, implementation shortfall, efficiency (risk-adjusted
   metrics), classification scores, and attribution. Two precise, non-obvious distinctions are drawn
   explicitly: a "bet" (an uninterrupted sequence of same-side positions, ending only at flattening or
   flipping) is different from and always fewer than a "trade" — using trade count would overstate the
   number of genuinely independent opportunities the strategy found; and "frequency of bets" is related to
   but distinct from "average holding period" (the nonfarm-payrolls example: monthly bet frequency, but each
   bet held only minutes).
2. **Returns concentration via an HHI-inspired metric** (h+ for gains, h− for losses, h[t] for time
   concentration): a rigorously derived index (0 ≤ h ≤ 1, with h=0 meaning perfectly uniform returns and h=1
   meaning all gains/losses concentrated in a single observation) that directly operationalizes RESEARCH_RULES.md
   §0.7's "outlier-driven strategies" concern with a precise, computable number rather than a qualitative
   judgment — a strategy's returns being concentrated in a small number of extreme observations is exactly
   what this metric is built to catch. The chapter states plainly what a strategy should look like on this
   metric: high Sharpe, high bet frequency, high hit ratio, and **low** h+, h−, and h[t] (no fat tails on
   either side, bets not clustered in time).
3. **Drawdown (DD) and time-under-water (TuW)**, formally defined (DD = max loss between consecutive
   high-water marks; TuW = time elapsed between a high-water mark and the point PnL exceeds it again) with a
   direct code implementation — standard risk metrics, but precisely operationalized rather than left
   informal, with the 95th-percentile of each series recommended as the actual reporting statistic (not the
   single worst-case value, which would itself be a single-outlier-driven number contradicting item 2's own
   principle).
4. **The Sharpe ratio's own estimation-error problem, stated plainly before any of its corrections are
   introduced**: SR = μ/σ assumes IID Gaussian excess returns with unknown true μ, σ — "the inevitable
   consequence is that Sharpe ratio calculations may be the subject of substantial estimation errors." This
   framing — that even the *baseline* metric this project's own framework already relies on is only an
   estimate with real, quantifiable error — is stated before, and motivates, everything that follows.
5. **The Probabilistic Sharpe Ratio (PSR)**: adjusts the observed Sharpe ratio for the inflationary effect
   of a short track record and non-Normal (skewed/fat-tailed) returns, giving the probability that the true
   Sharpe ratio exceeds a chosen benchmark SR*. The formula is given in full (a z-statistic involving T,
   skewness, and kurtosis), with the explicit standard reporting threshold: PSR should exceed 0.95 for the
   conventional 5% significance level. **PSR is a genuinely distinct, prerequisite correction from DSR** —
   it addresses non-Normality and short samples; DSR (below) addresses a separate problem (multiple testing)
   on top of PSR's corrections, not instead of them.
6. **The Deflated Sharpe Ratio (DSR), given in full, closing the loop on a citation this project has carried
   since early sessions**: DSR is PSR where the benchmark SR* is no longer arbitrary but is itself derived
   from the *expected maximum* Sharpe ratio one would see purely from selection bias, given N independent
   trials and the variance of those trials' Sharpe ratios — directly reusing the same expected-maximum-of-
   IID-Normal-samples approximation already encountered in Chapter 12's CPCV justification. **This is the
   precise, load-bearing point where "how many variants were tried" becomes a mathematical input to whether
   a result counts as evidence at all**, not just a discipline to track for its own sake — RESEARCH_RULES.md's
   variant-budget/trial-logging requirement is not merely prudent risk management, it is the literal
   necessary input to computing this specific, load-bearing statistic honestly.
7. **A third, explicitly named maxim — the "Third Law of Backtesting"**: "Every backtest result must be
   reported in conjunction with all the trials involved in its production. Absent that information, it is
   impossible to assess the backtest's 'false discovery' probability." This is not a new idea relative to
   Chapters 8/11/12 — it is the same variant-tracking principle, now stated as a formal law and directly tied
   to a specific, computable consequence (DSR cannot be computed at all without knowing N and the trials'
   variance).
8. **Classification scores for meta-labeling** (accuracy, precision, recall, F1, negative log loss) — this
   chapter is where RESEARCH_RULES.md's carried F1-for-meta-labeling language (already independently reasoned about
   in Ch.9's notes) is formally defined with exact formulas, plus a genuinely useful, non-obvious caveat: F1
   can fail in the *opposite* direction too — if positive cases (not negative) dominate after meta-labeling,
   a classifier that predicts everything positive achieves accuracy=precision and recall=1, making F1 look
   fine despite zero discriminative power; the fix given is to swap which class is labeled "positive" so the
   minority class is always what F1 is evaluated against. A full table of four degenerate binary-
   classification cases is given, showing exactly when F1 is undefined vs. misleadingly high.
9. **Attribution** (decomposing PnL by risk class — duration, credit, sector, etc.) is covered but explicitly
   flagged by the chapter itself as not perfectly additive (risk classes overlap, so attributed PnLs won't
   sum exactly to total PnL) — presented as most relevant to multi-factor, multi-instrument portfolios
   (Barra-style), and, like Chapter 10's continuous-sizing and Chapter 11's cross-universe recommendation,
   not directly applicable at this project's current single-instrument scope, though the underlying idea
   (decomposing performance by hypothesized source) is conceptually compatible with RESEARCH_RULES.md §0.6's
   "name the loser" mechanism-attribution discipline even without a multi-factor portfolio context.

### Assumptions

- The Sharpe ratio, PSR, and DSR all assume returns are (or are being corrected toward) IID — PSR explicitly
  addresses deviations from Normality (skew/kurtosis) but does not address non-independence (serial
  correlation/overlapping labels); this project's own effective-sample-size concerns (Ch.4's concurrency
  machinery) are therefore a separate, still-necessary correction layered on top of, not replaced by, PSR/DSR.
- DSR's benchmark SR* calculation assumes the N trials are effectively independent and their Sharpe-ratio
  variance is correctly estimated — a real, nontrivial input this project would need to track accurately
  (not just count trials) for DSR to be computed honestly.
- The classification-score section assumes a meta-labeling architecture is in use — not yet the case for
  this project (still a logged candidate, not adopted), so this material remains conditional/forward-looking
  rather than immediately applicable.

### Supporting evidence

- The HHI-based concentration index (item 2) is derived rigorously within the chapter (bounds proven: 0≤h≤1,
  with exact conditions for both extremes), with a full code implementation (Snippet 14.3) — independently
  verifiable, not just asserted.
- The DD/TuW definitions include a direct code implementation (Snippet 14.4) and a referenced illustrative
  figure — concrete and reproducible.
- The PSR and DSR formulas are both cited to the author's own prior published work (Bailey & López de Prado
  2012, 2014) with the exact equations reproduced — traceable to source, consistent with how Ch.11's PBO and
  Ch.12's CPCV were also self-cited and mathematically reproduced in full.
- No real financial dataset is used within the chapter's own exposition — all worked numbers appear only in
  the exercises (assigned to the reader, e.g., Exercise 14.2's dollar-bar E-mini S&P 500 computation),
  consistent with Part 3's established pattern so far of the author providing methodology and leaving
  application to real data as an exercise rather than a reported result.

### Limitations

- This chapter provides the *statistics* to report, not new guidance on how to build a valid backtest in the
  first place — it assumes the backtesting paradigm (WF, CV, CPCV, or synthetic-data per Chapters 11-13) has
  already been chosen and correctly executed; DSR in particular is only as honest as the trial-count and
  trial-variance inputs fed into it, which this project's own variant-budget tracking (not this chapter) is
  responsible for supplying accurately.
- The attribution section (item 9) is explicitly acknowledged by the chapter itself to not be exact (overlap
  between risk classes means attributed PnLs don't sum to total PnL) — a real, stated limitation of the
  technique itself, not just a scoping note about this project's current applicability.
- The classification-score section's F1 discussion, while thorough, does not address how F1 interacts with
  Chapter 4's uniqueness-weighted samples or Chapter 7's purged CV in combination — consistent with the
  still-open Q8.2 (does uniqueness weighting need to enter importance/scoring calculations beyond just the
  CV split?), which remains unresolved by this chapter too.

### How this relates to project objectives

- **Fully grounds RESEARCH_RULES.md §0.5's "deflated Sharpe ratio" citation in its complete, exact formula for the
  first time** — previously named (and partially contextualized by Ch.11's PBO discussion), now given in
  full alongside its prerequisite (PSR) and the precise mechanism connecting it back to trial-count tracking.
  This is the single clearest, most concrete grounding yet of an existing RESEARCH_RULES.md requirement.
- **The "Third Law of Backtesting" is the most direct, quotable statement yet found of *why* RESEARCH_RULES.md's
  variant-budget/trial-logging discipline is non-negotiable** — not just good practice (Ch.11's framing) but
  a literal mathematical precondition for computing DSR at all. This project's own Phase 2 variant-budget
  declaration and Phase 5+ trial log are not just process hygiene; they are the actual data DSR's formula
  requires as input. Worth stating explicitly, and this connects directly to the already-logged candidate
  refinement (#28, from Ch.11) about grounding the variant budget's justification in concrete mechanism.
- **The HHI concentration metrics (item 2) give RESEARCH_RULES.md §0.7's "outlier-driven strategies" bias-check gate
  a precise, computable implementation** for the first time — previously a qualitative check, now backed by
  a specific reportable number (h+, h−, h[t]) with known bounds and interpretation.
- **The bet-vs-trade distinction (item 1) is a concrete, actionable definitional precision this project
  should adopt directly**: any future reporting of "number of opportunities" or "sample size" for a Phase 5+
  significance test should count bets (uninterrupted same-side sequences), not raw trade events, to avoid
  overstating the number of genuinely independent decisions the strategy made — directly relevant to
  RESEARCH_RULES.md §0.5's "effective, not raw, sample size" principle, adding a second concrete correction (after
  Ch.4's concurrency/uniqueness machinery) for the same broader concern.

### Comparison with previously read chapters

- **DSR directly reuses Chapter 12's expected-maximum-of-IID-Normal-samples approximation** — the same
  formula that explained why CPCV reduces false discoveries is now the literal computational core of DSR's
  benchmark SR* — an eighth instance of a specific piece of earlier machinery being a direct, load-bearing
  input to later material, not just a thematically related idea.
- **The F1 classification-score material fully specifies what Chapter 9 discussed more briefly** (the
  class-imbalance argument for F1 over accuracy in meta-labeling) — Chapter 9 gave the *reason* to prefer
  F1; this chapter gives the *exact formulas* and the previously-unmentioned failure mode in the opposite
  direction (majority-positive-class F1 inflation) — a genuine addition, not mere repetition.
  **Negative log-loss is explicitly cross-referenced back to Chapter 9** ("was introduced in Chapter 9...
  please refer to that section") rather than re-derived — direct textual continuity, not just conceptual
  overlap.
- **The "Third Law of Backtesting" is the third in an explicit, numbered trilogy** — the First Law (Ch.8:
  "backtesting is not a research tool, feature importance is"), the Second Law (Ch.11: "researching under
  the influence of a backtest is like drinking and driving"), and now the Third Law (Ch.14: report all
  trials or DSR can't be computed) — worth noting explicitly in the end-of-Phase-1 synthesis as a coherent,
  escalating three-part argument the author has built deliberately across three separate chapters, not three
  unrelated aphorisms.
- **No new tension found.** This chapter reinforces existing convergences (grounding DSR, sharpening
  effective-sample-size and outlier-detection principles) without introducing new conflicts. Tensions #1 and
  #3 remain the two outstanding items in the book after 14 of 22 chapters.

### Established methodology vs. opinion vs. author's own contribution

- **Established, cited to external standards**: the general categories of backtest statistics and the
  time-weighted rate of return (TWRR) formula are grounded in GIPS (Global Investment Performance
  Standards, CFA Institute 2010) — genuinely external, industry-standard methodology, not the author's own
  invention, a notable departure from most of Part 3's otherwise heavily self-cited content.
- **Author's own contribution, extensively self-cited and now given in full**: PSR and DSR (Bailey & López
  de Prado 2012, 2014) — consistent with Ch.11's PBO and Ch.12's CPCV, this project's now-standard finding
  that the core statistical-validation apparatus in this corpus is uniformly the author's own published
  research, self-consistently cross-referenced across chapters.
- **Established, standard classification metrics**: accuracy/precision/recall/F1 are standard ML evaluation
  metrics, not original to this book — the author's contribution here is specifically the meta-labeling
  framing and the class-imbalance-direction caveat (item 8's "opposite scenario"), not the metrics
  themselves.

### Open questions requiring future validation

- **Q14.1**: When this project eventually computes DSR for any candidate strategy (Phase 10), will the
  variant-budget log (Phase 2 declaration, Phase 5+ tracking) actually supply an accurate trial count *and*
  trial-variance estimate, or does the tracking mechanism need to be designed with DSR's specific input
  requirements in mind from the start? A concrete Phase 2 design question, not yet addressed by RESEARCH_RULES.md's
  current variant-budget language, which names DSR/PBO as an output but doesn't yet specify what tracking
  granularity their formulas actually require as input.
- **Q14.2**: Should this project's Phase 5+ significance testing adopt "bets" (not "trades") as its unit of
  sample-size counting from the outset, to remain consistent with both this chapter's definitional precision
  and RESEARCH_RULES.md §0.5's existing effective-sample-size principle? Open, low-uncertainty, likely a "yes" but
  not yet formally adopted.

### Research opportunities identified (not implemented)

- **Phase 2 (variant-budget design)**: ensure the variant-budget/trial-logging mechanism captures not just a
  count of trials but each trial's estimated Sharpe ratio, so that DSR's benchmark SR* (which requires the
  *variance* across trials' Sharpe ratios, not just their count) can actually be computed at the end of
  Phase 10 — a concrete engineering requirement surfaced by this chapter, resolving Q14.1.
  **Phase 10 methodology**: adopt PSR as a mandatory intermediate step before DSR (both, not DSR alone),
  since PSR corrects for non-Normality/short samples and DSR corrects for multiple testing on top of that —
  reporting DSR without also reporting/understanding PSR would obscure which correction is doing the work.
- **Phase 5+ methodology**: adopt the HHI-based return-concentration metrics (h+, h−, h[t]) as a standard,
  quantitative implementation of RESEARCH_RULES.md §0.7's existing "outlier-driven strategies" bias check, and adopt
  "bets" rather than "trades" as the standard unit for sample-size/frequency reporting (Q14.2).
- **End-of-Phase-1 synthesis note**: log the First/Second/Third Laws of Backtesting (Ch.8, Ch.11, Ch.14) as
  a deliberate, escalating three-part argument, alongside the already-noted three complementary anti-
  overfitting tools (PBO/CPCV/synthetic-data OTR) — two separate but related threads running through Part 3
  worth synthesizing together at the end of Phase 1.

---

## Chapter 15 — Understanding Strategy Risk

### Core ideas

1. **The central, load-bearing distinction of the chapter, stated explicitly**: "Strategy risk should not be
   confused with portfolio risk." Portfolio risk (volatility, VaR, etc.) tells you about the risk of the
   *holdings*; strategy risk is "the risk that the investment strategy will fail to succeed over time" — a
   fundamentally different question, and one most firms conflate or ignore according to the chapter. This
   reframing is the chapter's entire organizing idea: a strategy can hold low-volatility instruments and
   still be existentially risky *as a strategy*, because its edge (precision) is thin and sits close to a
   cliff.
2. **The symmetric-payout binomial model**: n IID bets/year, each ±π with probability p/(1−p). The derived
   annualized Sharpe ratio θ[p,n] = (2p−1)/(2√(p(1−p))) · √n is explicitly identified as "a re-scaled
   t-value" for the null H0: p=1/2 — i.e., **the Sharpe ratio, in this framing, is literally a statistical
   test statistic for whether the strategy has any edge at all**, not just a performance number. Critically,
   the payout size π cancels out entirely under symmetry — only precision (p) and frequency (n) matter. This
   directly and quantitatively explains high-frequency trading's economic logic: p barely above 0.5 can still
   produce a high Sharpe ratio if n is large enough (worked example: p=.55 needs 396 bets/year for θ=2).
3. **The asymmetric-payout generalization** (π+ ≠ |π−|) gives the fully general formula, reduces correctly
   to the symmetric case when π− = −π+ (an internal consistency check, verified symbolically via SymPy in
   the text), and is solved in closed form for the precision p required to hit a target Sharpe ratio given
   {π−, π+, n} — and separately solved for the required *frequency* n given the other parameters. Two fully
   specified, invertible formulas (`binHR` for implied precision, `binFreq` for implied frequency), both
   given as working Python code.
4. **The chapter's own worked numeric example directly demonstrates strategy fragility**: for n=260,
   π−=−.01, π+=.005, moving p from .70 to .72 — a tiny, 2-percentage-point change — moves the Sharpe ratio
   from 1.173 to 2.0. The same sensitivity cuts the other way: the chapter shows that for this same
   parameterization, p must stay above 2/3 merely to keep θ ≥ 0 at all — "a relatively small drop in p...
   will wipe out all the profits. **The strategy is intrinsically risky, even if the holdings are not.**"
5. **The probability of strategy failure, P[p < p_θ*]**: a full five-step bootstrap algorithm to estimate
   the actual *distribution* of p (not just a point estimate) from a historical series of bet outcomes, then
   integrate that distribution below the threshold p_θ* (the minimum precision needed to hit a target Sharpe
   ratio θ*) to get a genuine failure probability. A large-sample Normal approximation is given
   (f[p] ~ N[p̄, p̄(1−p̄)]) alongside the full bootstrap, plus working Python code (`probFailure`,
   `mixGaussians`). **An explicit, stated decision rule is given**: "typically we would disregard strategies
   where P[p < p_θ*] > .05 as too risky, even if they invest in low volatility instruments" — a concrete,
   actionable go/no-go threshold, not just a descriptive statistic.
6. **Explicit comparison to PSR (Ch.14), clarifying they are complementary, not redundant**: PSR asks
   whether the *observed* Sharpe ratio is statistically distinguishable from a benchmark under non-Normal
   returns, without regard to which parameters are or aren't controllable; this chapter's method is
   specifically useful for a portfolio manager who controls {π−, π+, n} (the exit thresholds and betting
   frequency) and wants to know how *fragile* the strategy is with respect to the one parameter she does
   *not* control — p, which is "determined by the market." Exercise 15.5 explicitly asks the reader to think
   through which method is more accurate and how they're complementary, without the chapter itself answering
   definitively — left as a genuinely open question even within the source material.

### Assumptions

- The entire binomial framework assumes bet outcomes are IID — the same non-IID concern already flagged
  repeatedly (Ch.4 concurrency, Ch.7 purging) applies here too, and this chapter does not address how
  overlapping/correlated bet outcomes would bias the precision estimate p or the failure-probability
  calculation; this is a real, unaddressed gap this project would need to close (likely via Chapter 4's
  uniqueness weighting) before applying this method honestly to overlapping-label OHLCV-derived bets.
- The bootstrap algorithm's large-sample Normal approximation for f[p] is stated as valid "for a sufficiently
  large k" (years of history used) — an explicit caveat that the shortcut approximation, not just the full
  bootstrap, has its own validity condition that must be checked, not assumed.
- The framework assumes a strategy is well-described by a two-outcome (or two-outcome-mixture) bet model —
  reasonable for a triple-barrier-style strategy (profit-target/stop-loss/timeout, as already used
  throughout this project's logged candidate architecture), but would need adaptation for any strategy whose
  outcomes aren't naturally binary/binomial in this way.

### Supporting evidence

- Every core formula (symmetric and asymmetric Sharpe ratio, implied precision, implied frequency) is
  derived algebraically within the chapter, with a SymPy symbolic-verification snippet included for the
  variance derivation — independently checkable, not merely asserted.
- The worked numeric examples (p=.55→396 bets/year; p=.70→.72 moving θ from 1.173→2.0) are concrete and
  reproducible via the given code (Snippet 15.1).
- No real financial dataset is used in this chapter — consistent with Part 3's established pattern; the
  worked examples use chosen illustrative parameters, and Exercise 15.6 explicitly asks the reader to
  re-examine Chapter 13's own (synthetic) OTR results through this chapter's lens, rather than the author
  doing that integration himself in the text.

### Limitations

- The failure-probability threshold of 5% (item 5) is presented as a practical, typical rule ("typically we
  would disregard...") — reasonable default, not derived or proven optimal, and explicitly compatible with
  RESEARCH_RULES.md §6's discipline of not treating a practitioner default as an established fact.
- As noted under Assumptions, the IID-bets assumption is not reconciled anywhere in this chapter with the
  non-IID/overlapping-label concerns raised repeatedly elsewhere in the book (Ch.4, Ch.7) — this is a real
  gap this project would need to close itself, not something the source material resolves.
- The chapter does not address what happens when π−, π+ themselves are uncertain (only p's uncertainty is
  modeled) — a simplification, since in practice both the payout sizes and their probabilities are estimated
  quantities, not known constants.

### How this relates to project objectives

- **This is arguably the single most directly actionable chapter for RESEARCH_RULES.md §0.1 found so far in the
  entire book.** RESEARCH_RULES.md's own affordability-ceiling arithmetic ($12 max risk at $400 capital = 24 ticks =
  6.0 points for MNQ) already fixes π− (the stop distance) as a hard external constraint at this account
  size. This chapter's `binHR` function directly answers the natural next question RESEARCH_RULES.md itself doesn't
  yet answer: **given that fixed, affordability-capped stop distance, what precision p would a specific
  entry mechanism need to deliver — at whatever bet frequency n it actually produces — to be viable at all
  (θ>0), or to hit some target Sharpe ratio?** This is a concrete, ready-to-use tool for Phase 4/5's
  screening of candidate mechanisms, directly connecting the account-size constraint already in RESEARCH_RULES.md to
  a specific, computable viability threshold for any candidate entry logic.
- **Directly operationalizes and gives a precise mechanism for RESEARCH_RULES.md §0.7's "right-but-early risk" and
  general capital-preservation caution**: the "strategy risk ≠ portfolio risk" distinction, and the concrete
  demonstration that small precision drops can flip a strategy from profitable to worthless, is exactly the
  quantitative backbone this project's qualitative caution about small-edge fragility has been missing.
- **Directly extends RESEARCH_RULES.md §0.1's existing "worst historical consecutive-loss streak" reporting
  requirement**: P[p < p_θ*] is a forward-looking, model-based generalization of the same underlying
  concern (how likely is this specific edge to actually hold up going forward, not just how bad was the
  worst historical run) — a candidate additional Phase 9 reporting requirement, complementary to (not a
  replacement for) the existing historical-consecutive-loss check.
- **A genuinely important connection to Chapter 13's synthetic-data OTR work, explicitly invited by
  Exercise 15.6**: Chapter 13 derived exit thresholds (π−, π+) to maximize Sharpe ratio under an assumed
  process; this chapter now gives the tool to ask "given those derived thresholds and the resulting bet
  frequency, how fragile is that optimum to a small drop in the market-determined p?" — these two chapters
  are designed by the author to be used together, not read independently, and this project should treat
  them as such if it ever adopts either technique.

### Comparison with previously read chapters

- **Directly extends Chapter 14's PSR/DSR material**, explicitly cross-referenced by the chapter itself as
  a related but distinct approach (item 6) — this is the ninth instance of an explicit, stated connection
  between chapters in Part 2/3, continuing the well-established pattern of this material forming one
  integrated system rather than independent techniques.
- **Directly reuses the Gaussian-mixture-fitting approach from Chapter 10** (the EF3M algorithm, López de
  Prado and Foreman 2014, already encountered as one of Ch.10's three concurrency-based sizing approaches)
  as an alternative way to estimate {π−, π+} — a second concrete reuse of that specific paper's method,
  beyond its original bet-sizing context.
- **Explicitly invites integration with Chapter 13** (Exercise 15.6), the clearest direct cross-chapter
  exercise-level linkage found in Part 3 so far — worth treating these two chapters as a paired unit in the
  end-of-Phase-1 synthesis (OTR-derivation + fragility-analysis-of-that-OTR), alongside the already-noted
  PBO/CPCV/OTR anti-overfitting trio and the three-Laws-of-Backtesting thread.
- **No new tension found.** This chapter is strongly convergent with and additive to RESEARCH_RULES.md's existing
  risk philosophy — no conflict with Tensions #1 or #3, which remain the two outstanding items in the book
  after 15 of 22 chapters.

### Established methodology vs. opinion vs. author's own contribution

- **Author's own contribution, self-cited and internally derived**: the entire binomial strategy-risk
  framework (symmetric and asymmetric payout formulas, implied precision/frequency, the bootstrap
  failure-probability algorithm) appears to be original to this chapter/the author's related work — no
  external citation grounds the core method itself, only the EF3M mixture-fitting alternative (López de
  Prado & Foreman 2014, self-cited) and the PSR cross-reference (Bailey & López de Prado 2012, 2014,
  self-cited).
- **Practitioner default, explicitly flagged as typical rather than derived**: the 5% failure-probability
  disregard threshold — reasonable, actionable, but not proven optimal, consistent with how this project
  should weight it (useful default, not an established fact).
- **Left as an open question by the author himself, not resolved in-chapter**: which of PSR or P[p<p_θ*] is
  "more accurate" and how they're complementary (Exercise 15.5) — the author poses this rather than
  answering it directly in the text, a notable moment of the source material itself modeling appropriate
  epistemic humility about its own tools' relative merits.

### Open questions requiring future validation

- **Q15.1**: How should the IID-bets assumption underlying this chapter's entire framework be reconciled
  with this project's own non-IID/overlapping-label concerns (Ch.4, Ch.7) if this method is ever applied to
  real OHLCV-derived bet sequences? Open, needs resolution before Phase 5+ trusts a computed P[p<p_θ*] at
  face value.
- **Q15.2**: For any future candidate entry mechanism reaching Phase 5+, what precision p does it actually
  need to deliver — given RESEARCH_RULES.md's own affordability-capped stop distance and the mechanism's own
  realized bet frequency — to clear a reasonable target Sharpe ratio? This is now a directly answerable,
  concrete question via `binHR`, not just an abstract concern, once any specific mechanism and its bet
  frequency are known.

### Research opportunities identified (not implemented)

- **Phase 4/5 methodology (high-value, concrete, ready to use)**: apply `binHR` (implied precision) as a
  standard early screening step for any candidate entry mechanism — given RESEARCH_RULES.md's affordability-capped
  stop distance and the mechanism's observed bet frequency, compute the minimum precision needed for
  viability before investing further research effort in that mechanism.
- **Phase 9 reporting**: adopt P[p < p_θ*] (the probability of strategy failure) as a standard reported
  statistic alongside the existing worst-historical-consecutive-loss check (RESEARCH_RULES.md §0.1) — a forward-
  looking, model-based complement to that backward-looking historical check.
- **Phase 5+ (conditional)**: resolve Q15.1 (non-IID bet outcomes) before trusting this method's failure-
  probability estimate at face value — likely via applying Chapter 4's uniqueness weighting to the bootstrap
  resampling step, though this specific adaptation is not addressed anywhere in the source material and
  would need to be independently derived and justified by this project.
- **End-of-Phase-1 synthesis note**: treat Chapter 13 (OTR derivation) and Chapter 15 (fragility analysis of
  a given OTR) as a paired, sequential unit — derive optimal thresholds, then stress-test their fragility to
  the one uncontrollable parameter (precision) — per the author's own explicit invitation (Exercise 15.6).

---

## Chapter 16 — Machine Learning Asset Allocation (closes Part 3)

### Core ideas

1. **Markowitz's curse, precisely stated**: quadratic portfolio optimizers (Markowitz's Critical Line
   Algorithm, CLA) require inverting the covariance matrix, and that inversion becomes numerically unstable
   as the condition number (ratio of largest to smallest eigenvalue) grows — which happens *precisely when
   investments are more correlated*, i.e., exactly when diversification is most needed. "The more correlated
   the investments, the greater the need for diversification, and yet the more likely we will receive
   unstable solutions." A concrete data requirement is given: estimating a non-singular NxN covariance
   matrix needs at least N(N+1)/2 IID observations (e.g., 5 years of daily data just for N=50) — and
   correlation structures are not stable over periods that long, a direct structural bind, not a minor
   caveat.
2. **The root cause identified as a graph-structure problem, not just a numerical one**: a correlation
   matrix is mathematically a complete graph (every asset connected to every other), which allows portfolio
   weights to "rebalance with complete freedom" — small estimation errors anywhere can produce entirely
   different global solutions. A tree structure (N−1 edges instead of N(N−1)/2) constrains rebalancing to
   happen only among hierarchically adjacent peers, which is both more stable and more consistent with how
   allocators actually think (asset class → sector → security).
3. **Hierarchical Risk Parity (HRP)**, a three-stage algorithm: (1) **tree clustering** — build a distance
   matrix from correlations, then a "distance of distances" matrix, and recursively cluster the closest pair
   at each step (standard hierarchical clustering, implementable directly via `scipy.cluster.hierarchy`);
   (2) **quasi-diagonalization** — reorder the covariance matrix using the clustering output so similar
   assets sit adjacent on the diagonal, without any change of basis (unlike PCA); (3) **recursive
   bisection** — allocate weight top-down by repeatedly splitting each cluster into two, weighting each half
   inversely to its aggregated variance, so that at every step allocations use inverse-variance weighting
   (provably optimal for a *diagonal* covariance matrix, which the quasi-diagonalization step has just
   engineered). Crucially, **HRP requires no matrix inversion at all** — it can compute an allocation even
   on a singular or ill-conditioned covariance matrix, which is categorically impossible for CLA.
4. **A concrete numerical example and out-of-sample Monte Carlo comparison, both reported directly (not
   deferred to exercises, unlike most of Part 3)**: on a 10-asset simulated dataset, CLA concentrates 92.66%
   of weight in the top 5 holdings (assigning exactly zero to 3 assets) while HRP spreads to 62.57% — despite
   both having nearly identical in-sample standard deviation. Out-of-sample (10,000-run Monte Carlo,
   realistic monthly rebalancing with random shocks), HRP's variance (0.0671) was substantially lower than
   both CLA's (0.1157, 72% higher) and traditional inverse-variance parity's (0.0928, 38% higher) — despite
   CLA's *explicit optimization objective* being minimum variance. The chapter's own explanation: CLA's
   in-sample-optimal concentration is "deceitfully diversified" and highly exposed to shocks hitting its top
   holdings; naive inverse-variance parity ignores correlation structure entirely and is exposed to
   correlated/systemic shocks; HRP's hierarchical compromise is more resilient to both failure modes.
5. **The chapter's own explicit statement of external validity limits, unusually candid**: "it would be all
   too easy for us to pick a particular historical dataset where HRP outperforms CLA and IVP" — directly
   citing Chapter 11's own selection-bias discussion as the reason the chapter instead reports a 10,000-run
   Monte Carlo rather than a single historical backtest. This is the source material visibly applying its
   own earlier chapters' discipline to itself, a notable example of internal consistency.
6. **Explicit generalization beyond portfolio construction**: the author states HRP's core idea (robust
   allocation without matrix inversion) generalizes to "capital allocation to portfolio managers, allocations
   across algorithmic strategies, bagging and boosting of machine learning signals, forecasts from random
   forests, replacement to unstable econometric models (VAR, VECM)" — HRP is framed as a general robust-
   combination technique, not narrowly a portfolio-construction tool.

### Assumptions

- HRP's advantage is demonstrated specifically for *multi-asset* allocation problems where a covariance
  matrix must be estimated across several correlated series — the entire premise (matrix inversion
  instability, condition number, graph structure) requires N > 1 assets/signals to combine. This is a
  structural precondition, not a minor detail.
- The Monte Carlo comparison assumes Gaussian returns with an artificially imposed shock/correlation
  structure (explicitly flagged by the chapter as a simplification: "real prices exhibit frequent jumps...
  and returns are not cross-sectionally independent, so we must add random shocks") — a controlled,
  synthetic validation, not a claim about real-market performance under this exact simulation design.

### Supporting evidence

- Both the numerical example (Table 16.1, concrete allocation percentages) and the Monte Carlo study
  (10,000 runs, precise variance figures for all three methods) are reported directly within the chapter
  itself — a marked departure from most of Part 3, where empirical verification was left to reader
  exercises. This is one of the strongest pieces of self-contained empirical evidence in the book so far for
  a single chapter's central claim.
- External corroboration is cited: Kolanovic et al. (2017) and Raffinot (2017), both quoted directly,
  independently report HRP outperforming mean-variance and other risk-based approaches — genuine third-party
  validation, not solely the author's own study, a notable evidentiary strengthening relative to most of the
  self-cited material in Chapters 10-15.
- The distance-metric properties (non-negativity, coincidence, symmetry, sub-additivity) are formally proven
  in an appendix, not merely asserted — mathematically verifiable.

### Limitations

- **This chapter has essentially no direct applicability to this project's current scope.** RESEARCH_RULES.md's
  project is explicitly single-instrument (MNQ only) — HRP, CLA, and IVP are all *multi-asset allocation*
  techniques; there is no covariance matrix to stabilize when there is only one instrument. This is the
  clearest, most complete instance yet of the "structural mismatch" category first identified in Chapter 10
  (continuous position sizing) — not a tension (nothing here conflicts with RESEARCH_RULES.md), simply an entire
  chapter's core technique operating one level of abstraction above this project's current scope.
- The chapter's generalization claim (item 6: bagging/boosting, algorithmic-strategy allocation) is the one
  place genuine relevance *could* eventually emerge — but only if this project ever needs to combine
  multiple correlated signals or sub-strategies (e.g., ensembling several validated mechanisms' outputs, or
  combining ML sub-model forecasts) — not applicable to a single validated mechanism operating alone, and
  not an immediate need at this project's current single-mechanism, pre-Phase-5 stage.

### How this relates to project objectives

- **The most direct, if narrow, relevance to this project is conditional and forward-looking**: if this
  project ever reaches a stage where multiple validated, uncorrelated (or partially correlated) trading
  mechanisms exist and need to be combined or capital-allocated between them, HRP would be a well-evidenced,
  directly applicable candidate technique — genuinely more relevant to a *future* multi-strategy portfolio
  stage than to any of the current Phase 1-9 single-mechanism research questions.
- **A secondary, more abstract relevance**: HRP's core lesson — that an exact, mathematically "correct"
  optimization can perform *worse* out-of-sample than an approximate, more robust method, because the exact
  method is more sensitive to estimation error — is a specific, well-evidenced instance of a broader
  principle already present in RESEARCH_RULES.md's philosophy (§0.13 "simplify... add complexity only when a
  specific, measured benefit justifies it"; the general preference for robust, validated simplicity over
  fragile precision). This chapter gives that general philosophy one more concrete, quantified illustration,
  though it does not change any current decision.
- **Does not bear on Tension #3** (MNQ-only scope vs. AFML's single-security skepticism, Ch.11) despite
  initially appearing adjacent — HRP addresses combining *multiple already-existing* assets/strategies
  robustly; Tension #3 is about whether a strategy validated on only *one* instrument's data can be trusted
  at all. These are different questions (portfolio combination vs. single-strategy external validity), and
  this chapter does not resolve or worsen the tension either way. Worth stating explicitly since a
  superficial reading might conflate them.

### Comparison with previously read chapters

- **The most "portfolio management" chapter in AFML so far**, and correspondingly the least directly
  actionable one at this project's current single-instrument stage — an instructive contrast to Chapter 15
  (arguably the most directly actionable chapter yet). This pairing itself is useful for the end-of-Phase-1
  synthesis: it demonstrates AFML's chapters vary widely and legitimately in near-term relevance to this
  specific project, without any of them being wrong or poorly reasoned.
- **Directly cites and self-applies Chapter 11's selection-bias discipline** (item 5) — an explicit,
  visible instance of an earlier chapter's discipline being practiced, not just referenced, by a later one.
- **Directly cites and reuses Chapter 13's synthetic/Monte Carlo backtesting paradigm** (the out-of-sample
  study explicitly follows "the backtesting paradigm explained in Chapter 13") — a ninth instance of earlier
  Part 3 machinery being consumed by later material, this time at the level of overall methodological
  approach (simulate synthetic scenarios rather than rely on one historical dataset) rather than a specific
  formula or class.
- **No new tension found**; the chapter is simply largely inapplicable rather than convergent or
  conflicting. Tensions #1 and #3 remain the two outstanding items in the book after 16 of 22 chapters, with
  Part 3 now fully complete.

### Established methodology vs. opinion vs. author's own contribution

- **Established, foundational, properly attributed**: Markowitz's mean-variance framework and efficient
  frontier (Markowitz 1952) and the Critical Line Algorithm — explicitly credited to Markowitz, not the
  author, with the author's own contribution limited to a cited open-source CLA implementation (Bailey &
  López de Prado 2013).
- **Author's own contribution, the chapter's central content**: the Hierarchical Risk Parity algorithm
  itself (a shorter version previously published by the author in the Journal of Portfolio Management,
  explicitly noted) — original methodology, not a synthesis of prior work, distinguished from the properly-
  attributed CLA/Markowitz material earlier in the same chapter.
- **Established, external validation, genuinely independent of the author**: the Kolanovic et al. (2017) and
  Raffinot (2017) studies — third-party corroboration is explicitly and directly quoted, a notable and
  welcome departure from the mostly self-citation-heavy pattern of Chapters 10-15's validation apparatus.

### Open questions requiring future validation

- **Q16.1**: If this project ever validates multiple distinct trading mechanisms on MNQ (e.g., different
  entry logics active under different regimes, or ensembled ML sub-models), would HRP be an appropriate
  method for allocating capital or combining their signals? Open, entirely conditional on reaching a
  multi-mechanism stage this project has not yet reached and may never reach given its single-instrument,
  currently single-mechanism-at-a-time research design.

### Research opportunities identified (not implemented)

- **Far-future, conditional (Phase 9+ at the earliest, likely later)**: if this project ever needs to
  combine multiple validated mechanisms' signals or allocate risk budget across them, evaluate HRP as a
  candidate combination method, given its well-evidenced robustness advantage over both quadratic
  optimization and naive risk parity — not an active research opportunity at this project's current stage.
- **End-of-Phase-1 synthesis note**: log Chapter 16 explicitly as the clearest example in the corpus of a
  chapter that is correct, well-evidenced, and simply not yet applicable to this project's scope — useful as
  a calibration point alongside Chapter 15 (highly applicable) for how unevenly relevant even a single,
  well-regarded source book can be to one specific project's current stage.

---

## Part 3 ("Backtesting," Chapters 10–16) — interim synthesis

Part 3 is now complete. Three organizing threads run through it, each worth holding at this level:

1. **Three complementary anti-overfitting tools, not overlapping alternatives**: PBO/CSCV (Ch.11) detects
   selection bias across many candidate strategies; CPCV (Ch.12) reduces the variance of a performance
   estimate for one candidate strategy by generating a distribution of paths instead of one; synthetic-data
   OTR derivation (Ch.13) avoids one specific source of overfitting (exit-threshold calibration) at its root
   by never backtesting that decision historically at all. All three ultimately feed into DSR (Ch.14), which
   fully depends on knowing the number and variance of trials — the literal, load-bearing reason RESEARCH_RULES.md's
   variant-budget discipline exists.
2. **Three Laws of Backtesting, a deliberate escalating argument built across three separate chapters**: the
   First Law (Ch.8: "backtesting is not a research tool, feature importance is"), the Second Law (Ch.11:
   "researching under the influence of a backtest is like drinking and driving"), and the Third Law (Ch.14:
   "every backtest result must be reported in conjunction with all the trials involved in its production").
   Together these form a single, coherent case against the most common failure mode in this entire research
   area — one this project's own variant-budget, pre-registration, and one-shot-holdout discipline already
   exists specifically to counter.
3. **Two chapters (13 and 15) are explicitly designed by the author to be used as a pair**: Chapter 13
   derives statistically optimal exit thresholds from an assumed stochastic process; Chapter 15 then
   stress-tests the fragility of any such thresholds (or any exit-threshold choice at all) to the one truly
   uncontrollable parameter, precision. Chapter 15 in particular — via `binHR` — is the single most directly
   actionable tool found in the entire book so far for RESEARCH_RULES.md's own $400/3%-affordability-capped stop
   distance, giving this project a concrete way to screen candidate mechanisms for viability before investing
   further research effort.

**Applicability varies sharply and legitimately across Part 3's chapters** — from Chapter 15 (immediately,
concretely actionable at this project's current stage) to Chapter 16 (correct and well-evidenced, but
addressing a multi-asset portfolio problem this single-instrument project does not yet, and may never,
have). This unevenness is not a flaw in the source material; it is a reminder that "read every chapter
carefully" (per the owner's Phase 1 mandate) is separate from "every chapter is immediately applicable" —
the two should not be conflated when the end-of-Phase-1 synthesis assesses each book's practical yield.

**No new tensions arose during Part 3.** Tensions #1 (Ch.2, bar construction) and #3 (Ch.11, MNQ-only
scope) remain the only two outstanding items in the book, both originating in earlier parts. Part 3 instead
produced five further convergences (#7-#11) and one structural mismatch (Ch.10's continuous-sizing
methods, later echoed by Ch.16's multi-asset framing) — continuing the pattern, established since Part 2,
of AFML material overwhelmingly reinforcing rather than contradicting RESEARCH_RULES.md's existing design, with
occasional genuine scope mismatches rather than disagreements.

---

## Chapter 17 — Structural Breaks (Part 4, "Useful Financial Features," opens here)

### Core ideas

1. **The chapter's opening mechanism, directly grounding RESEARCH_RULES.md §0.6's "name the loser" discipline with
   a named, generic loser applicable to structural breaks specifically**: as a regime transitions (e.g.,
   mean-reversion giving way to momentum), most market participants are caught off guard and "will make
   costly mistakes" — they act irrationally, hold or even add to losing positions in denial, and are
   eventually forced to stop out. "Structural breaks offer some of the best risk/rewards" precisely because
   of this identifiable, mechanism-grounded losing counterparty (the actor slow to recognize the regime has
   changed). This is a clean, explicit instance of exactly the discipline RESEARCH_RULES.md already requires for any
   candidate mechanism.
2. **Two general categories of structural-break test, cleanly distinguished**: CUSUM tests (do cumulative
   forecast errors deviate significantly from white noise?) and explosiveness tests (does the process show
   unsustainable exponential growth/collapse, inconsistent with a random walk or stationary process?) —
   with explosiveness tests further split into right-tail unit-root tests (assume an autoregressive
   specification) and sub/super-martingale tests (allow a variety of functional forms beyond AR).
3. **Two CUSUM tests, in increasing order of practical convenience**: the Brown-Durbin-Evans test
   (recursive least-squares residuals, standardized, cumulated — but with an arbitrary, results-affecting
   starting point, an explicitly flagged caveat) and the Chu-Stinchcombe-White test (works directly on price
   levels rather than requiring a full feature/regression specification, reducing computational burden — but
   with an arbitrary reference level, which the chapter fixes by taking the supremum over all backward-
   shifting reference windows).
4. **The Chow-type Dickey-Fuller test family and its generalization to SADF**: Chow's original test assumes
   a single, known break date separating a random-walk regime from an explosive one; Andrews (1993)
   generalizes by testing all possible break dates and taking the supremum test statistic (SDFC); the
   **Supremum Augmented Dickey-Fuller (SADF) test** generalizes further still by recursively expanding the
   *start* of the estimation window at every endpoint t, without assuming any fixed number of regime
   switches — directly quoting Phillips, Wu & Yu (2011)'s own justification: standard unit-root/cointegration
   tests "cannot effectively distinguish between a stationary process and a periodically collapsing bubble
   model." A real E-mini S&P 500 example (Figure 17.1) shows SADF spiking during bubble-like price behavior
   and falling when the bubble bursts — a genuine, real-market-data illustration (not synthetic), a notable
   departure from most of Parts 2-3.
5. **A precise, derived argument for using log prices rather than raw prices in these tests**: ADF on raw
   price levels implicitly assumes returns' volatility is *not* invariant to price level (since keeping
   price variance constant as prices rise/fall requires volatility to shrink/grow accordingly); ADF on log
   prices instead assumes price level conditions the returns' *mean*, not its volatility — a materially
   different, more standard assumption, and the difference is shown to compound significantly over long
   samples where bubble regimes shift the price level scale (k ≠ 1 across regimes).
6. **A stated, concrete computational-cost warning, not hand-waved**: SADF is O(T²) even for a single
   window's ADF regression cost, and the chapter gives an actual FLOP count for a real dataset — 242
   petaFLOPs for a full SADF series on a 356,631-observation E-mini S&P 500 dollar-bar series — explicitly
   flagging that this requires HPC-level parallelization (deferred to Chapter 20), not something to be
   treated as a casual, cheap feature to compute.
7. **The zero-lag specification's exact conditions for the three regime states, derived in closed form**:
   steady (β<0, converges to a fixed equilibrium with a computable half-life, exactly analogous to Chapter
   13's O-U half-life formula), unit-root (β=0, martingale/non-stationary), and explosive (β>0, diverges to
   ±∞ depending on the initial condition's sign relative to the equilibrium). This gives a mechanistic,
   falsifiable definition of what "explosive" actually means mathematically, not just a qualitative label.
8. **Two refinements addressing SADF's own robustness weakness (its sensitivity to outliers, since it's a
   supremum/extreme-value statistic)**: Quantile ADF (QADF, replacing the supremum with a chosen quantile of
   the ADF-statistic distribution) and Conditional ADF (CADF, a conditional-expectation-based centrality
   measure). Both are shown empirically (via real E-mini S&P 500 data, Figures 17.2-17.3) to reveal that raw
   SADF is biased upward by outliers in the underlying ADF-statistic distribution — the chapter is explicit
   that SADF's own headline statistic has a known, demonstrated weakness, not just theoretically possible.
9. **Sub/super-martingale tests (SMT)**, an alternative to the AR-based ADF family, testing four different
   functional forms (polynomial in levels, polynomial in logs, exponential, power) for an explosive time
   trend, with an explicit correction (φ parameter) for a demonstrated bias toward long-run bubbles (since
   the standard error of β mechanically shrinks with sample length, a long weak bubble can appear more
   significant than a short strong one unless corrected).

### Assumptions

- The CUSUM tests both assume the relevant relationship (feature-outcome, or level-vs-reference) is
  well-specified up to the parameter being tested for constancy — reasonable for the tests' own scope, but
  worth remembering these are conditional tests, not omniscient break detectors.
- The raw-vs-log-price argument (item 5) explicitly notes the distinction "may not matter in practice for
  small samples, where k≈1" — i.e., this is a long-sample, cross-regime concern specifically, directly
  relevant to this project's own 6-year, multi-regime corpus (COVID crash, 2021 trend, 2022 bear, 2023-24
  recovery — RESEARCH_RULES.md §0.8) rather than a universal correction needed for every use case.
- The SMT bias-correction (item 9) assumes the simple-regression variance formula's asymptotic behavior
  generalizes as stated to determine the right φ — presented as a reasoned adjustment, not empirically
  validated within this chapter specifically.

### Supporting evidence

- Unlike most of Parts 2-3, this chapter uses **real market data directly in its own exposition, not just
  in reader exercises**: Figure 17.1 (SADF on real E-mini S&P 500 dollar-bar prices, showing spikes during
  real historical bubble-like periods) and Figures 17.2-17.3 (QADF/CADF robustness diagnostics on the same
  real series) are both reported by the author himself, not deferred to exercises. This is a meaningfully
  stronger evidentiary basis than most of Chapters 6-16.
- The computational-complexity analysis (item 6) is derived precisely (an explicit FLOP-count formula,
  Table 17.1) and applied to a concrete, named real dataset size — independently checkable arithmetic, not
  just an order-of-magnitude claim.
- The half-life/regime-condition derivation (item 7) directly parallels and is checkable against Chapter
  13's already-verified O-U half-life formula — internally consistent with material already independently
  checked in this project's own notes.
- Full Python implementation of the SADF inner loop, dataset preparation, and regression fitting is given
  (Snippets 17.1-17.4) — reproducible, not just described.

### Limitations

- The exercises (17.1-17.5) explicitly defer real-dataset application of the Brown-Durbin-Evans, Chu-
  Stinchcombe-White, SDFC, QADF, and CADF methods to the reader on the same E-mini S&P 500 dollar-bar
  series the author himself used only for SADF/QADF/CADF's illustrative figures — meaning not every method
  in the chapter is actually demonstrated on real data by the author, only a subset.
- The chapter does not address how any of these structural-break tests should be validated for false-
  positive rate under this project's own non-IID, overlapping-observation concerns (Ch.4, Ch.7) — these
  tests are standard econometric constructions with their own null distributions, and this project would
  need to independently verify whether OHLCV-bar-level application introduces any of the same purging/
  embargo-style leakage concerns already flagged for CV and feature importance.
- No discussion is given of how to translate a detected structural break into an actual trading signal or
  feature with a specific, testable predictive claim — the chapter stops at "here is how to detect and
  measure the likelihood of a break," consistent with its own stated scope ("so that informative features
  can be built upon them") but leaving the harder "does this actually predict anything tradeable" question
  entirely to future chapters/this project's own Phase 5 testing.

### How this relates to project objectives

- **Directly, concretely relevant to this project's multi-regime corpus (RESEARCH_RULES.md §0.8)**: the 2020-2025
  corpus explicitly spans several distinct regimes (2020 COVID crash and recovery, 2021 trend, 2022 bear,
  2023-24 recovery, 2025). SADF/QADF/CADF and the CUSUM tests give this project concrete, source-verified
  tools to actually *detect and measure* regime transitions within its own corpus, rather than relying on
  qualitative labels (as RESEARCH_RULES.md's own corpus description currently does) — a candidate Phase 2/3 tool for
  making the "multiple regimes" claim in RESEARCH_RULES.md's own documentation empirically precise rather than
  narrative.
- **Directly relevant to Q13.2 and the broader regime-stability concern already logged** (does a fitted
  process's parameters, e.g., Chapter 13's O-U {σ,φ}, stay stable across this project's corpus's regimes?):
  these structural-break tests are a candidate, concrete method for actually *identifying where* regime
  boundaries fall in the corpus, rather than relying only on externally known dates (like the 2020 COVID
  crash's well-known calendar dates) — potentially revealing regime shifts within a single named period, not
  just between them.
- **Directly reinforces RESEARCH_RULES.md §0.6's "name the loser" mechanism-attribution discipline** with a specific,
  well-articulated candidate loser (the regime-transition-slow trader in denial) — logged as a legitimate
  candidate hypothesis-generating mechanism for Phase 4/5, not yet tested.
- **A concrete computational-cost warning worth carrying forward explicitly**: if this project ever computes
  SADF-style features on the full 72-month, 1-minute-bar OHLCV corpus, the O(T²) cost (demonstrated at 242
  PFLOPs for a smaller real dataset) needs to be budgeted for explicitly in Phase 3's engine design — this is
  not a feature that can be computed casually at this project's data scale without deliberate performance
  planning, directly relevant to RESEARCH_RULES.md §0.11's engineering standards.

### Comparison with previously read chapters

- **Directly reuses Chapter 2's CUSUM filter concept**, explicitly cross-referenced ("In Chapter 2 we
  introduced the CUSUM filter... This concept can be further extended to test for structural breaks") —
  extending an event-sampling tool into a structural-break-detection tool, a new use for already-encountered
  machinery.
- **Directly parallels Chapter 13's O-U half-life derivation** (item 7) — the same mathematical structure
  (mean-reversion speed → half-life) reused in a different context (regime-state classification rather than
  exit-threshold calibration), the tenth instance of a specific piece of earlier machinery recurring in later
  material.
- **A meaningfully different evidentiary register from most of Chapters 6-16**: real market data used
  directly in the author's own exposition (not deferred to exercises), a notable return to Part 1's style
  (Chapters 2, 3, 5 all used real worked examples) after a long stretch (Chapters 6-16, with Chapter 16 as a
  partial exception) of predominantly synthetic/derivational content. Worth flagging explicitly in the
  end-of-Phase-1 synthesis as a chapter-by-chapter evidentiary-strength map, not a uniform corpus.
- **No new tension found.** This chapter is additive and concretely useful without conflicting with any
  existing RESEARCH_RULES.md principle. Tensions #1 and #3 remain the two outstanding items in the book after 17 of
  22 chapters.

### Established methodology vs. opinion vs. author's own contribution

- **Established, extensively and properly cited to external econometrics literature**: Brown-Durbin-Evans
  (1975), Chu-Stinchcombe-White via Homm & Breitung (2012), Chow (1960), Andrews (1993), Phillips/Wu/Yu
  (2011), Phillips & Yu (2011) — this chapter is the most externally-grounded, least self-cited chapter
  encountered since Chapter 6, drawing on a genuine, decades-deep econometric literature on bubble/break
  detection rather than the author's own predominantly self-cited apparatus seen in Chapters 10-16.
- **Author's own contribution**: the specific refinements (QADF, CADF) addressing SADF's outlier-sensitivity,
  and the φ-parameterized bias correction for SMT — original extensions built on top of the established
  literature, not attributed elsewhere.
- **No practitioner-opinion-only content flagged distinct from what's already logged** — this chapter reads
  as more uniformly "established methodology" (rank 2/3 territory per RESEARCH_RULES.md's authority hierarchy) than
  most others, since it's drawing directly on a mature econometric sub-field rather than presenting mostly
  novel-to-the-book constructions.

### Open questions requiring future validation

- **Q17.1**: Can SADF/QADF/CADF or the CUSUM tests be used to empirically map regime boundaries within this
  project's own 2020-2025 OHLCV corpus, potentially revealing finer-grained regime structure than the
  currently-assumed year-level regime labels (2020 COVID crash, 2021 trend, 2022 bear, 2023-24 recovery)?
  Open, concrete Phase 2/3 research opportunity.
- **Q17.2**: Is the computational cost of SADF-style features tractable at this project's actual corpus
  scale (72 months of 1-minute bars) without dedicated HPC/parallelization work, or does this need explicit
  Phase 3 engineering budget? Open, concrete design question if these features are adopted.

### Research opportunities identified (not implemented)

- **Phase 2/3 (high-value, concrete)**: apply CUSUM and/or SADF-family tests to this project's own 2020-2025
  corpus to empirically identify regime-transition points, replacing or supplementing the currently
  narrative/calendar-based regime labeling in RESEARCH_RULES.md §0.8 with an empirically-derived one.
- **Phase 4/5**: treat "regime-transition-slow trader" (item 1) as a candidate named-loser mechanism for
  hypothesis generation — a structural-break-based entry signal, to be tested like any other hypothesis, not
  assumed to work.
- **Phase 3 engineering**: budget explicitly for SADF-style features' O(T²) computational cost if adopted,
  given the demonstrated 242-PFLOP full-series cost on a comparably-sized real dataset (Q17.2).
- **Phase 3 (log-price preference)**: use log prices, not raw prices, for any structural-break or
  stationarity-related test applied to this project's multi-regime corpus, per the chapter's derived
  argument that raw-price tests implicitly (and likely incorrectly) assume level-invariant returns
  volatility across regimes.

---

## Chapter 18 — Entropy Features

### Core ideas

1. **The chapter's motivating mechanism, directly usable as a "name the loser" hypothesis**: in perfect
   markets, prices are unpredictable because every observation transmits all available information; when
   markets are imperfect, prices form on *partial* information, and informed agents exploit the resulting
   asymmetry. The chapter's proposed use: measure a price series' informational content (entropy) as a
   *feature* — e.g., the hypothesis that momentum bets work better when prices carry little information
   (compressed/predictable/inefficient market) and mean-reversion bets work better when prices carry a lot
   of information (decompressed/efficient market, prices already reflect everything, deviations are noise
   that reverts). This is a concrete, falsifiable, mechanism-grounded hypothesis, not just a feature-mining
   exercise.
2. **Shannon's entropy, defined and interpreted precisely**: H[X] = −Σp[x]log₂p[x], bounded in
   [0, log₂‖A‖], measuring the average bits of information per character in a message from a stationary
   source. The key intuitive anchor, stated explicitly: **low-probability outcomes reveal more information
   than high-probability ones — "we learn when something unexpected happens."** Redundancy R[X] = 1 −
   H[X]/log₂‖A‖ is the complementary measure. Mutual information (via Kullback-Leibler divergence) is given
   as a nonlinear-aware association measure — for Normal variables, it reduces to a simple, closed-form
   function of the Pearson correlation (MI = −½log[1−ρ²]), directly connecting information theory to a
   statistic this project already uses.
3. **Two families of entropy *estimators*, each with real practical tradeoffs**: the plug-in (maximum
   likelihood) estimator, which requires the window length w to be large enough for the empirical
   distribution to approximate the truth, and the sample length n to be much larger than w — a real,
   practically binding data-sufficiency requirement; and Lempel-Ziv-based estimators (Kontoyiannis'
   method), which estimate entropy via the length of the longest non-redundant substring match, converging
   to the true Shannon entropy rate as window size grows, with detailed, explicitly stated bias/variance
   tradeoff guidance (e.g., for message length N=28, a balanced window would be n≈198, k≈58) and several
   concrete caveats given directly by the author: entropy-rate estimation is asymptotic with no proven
   monotonicity (repeating a short message may be needed); the symmetric matching window means the message
   length parity matters; and final bits can be effectively dismissed by irregular preceding sequences,
   with a concrete numeric example showing this (a worked example: "10000111" and "10000110" have identical
   estimated entropy rate due to an unmatchable "11"), and a suggested fix (analyze the reversed message
   when the end matters more).
4. **A precise, explicit, and directly transferable caveat about market microstructure encoding
   choices**: binary sign-encoding of returns works naturally for triple-barrier/price-bar-style series
   where |r_t| is roughly constant, but discards information when |r_t| varies widely — as with intraday
   time bars, whose heteroscedasticity (from inhomogeneous tick arrival) the chapter explicitly connects
   back to Tension #1's exact concern (the case for volume/dollar/trade bars over time bars). Quantile
   encoding and sigma encoding are given as richer alternatives, each with a stated, opposite bias (quantile
   encoding tends to *inflate* entropy readings via forced uniformity; sigma encoding tends to *deflate*
   them on average but produces spikes from rare codes) — a genuinely useful, concrete methodological choice
   this project would need to make deliberately, not by default, if entropy features are ever built.
5. **The entropy of an IID Normal process derived in closed form** (H = ½log[2πeσ²]) serves two purposes:
   a benchmark for validating any entropy estimator's accuracy (the chapter's own bootstrap experiment,
   Figure 18.1, shows estimator bias shrinking as alphabet size grows — with too few letters, entropy is
   systematically underestimated, a concrete, quantified pitfall) and a way to back out an "entropy-implied
   volatility" if returns are assumed Normal.
6. **Entropy reframed as a special case of a broader "generalized mean" / diversity-measure family**
   (Hill numbers, parameterized by q): Shannon entropy corresponds to the log of the "effective number of
   items" in a distribution as q→1, connecting it conceptually to portfolio-concentration measures (Meucci
   2009's entropy-inspired portfolio concentration statistic is given directly) — a genuinely elegant
   unifying framework, though (per item 8 below) not directly relevant to this project's single-instrument
   scope in its portfolio-concentration application.
7. **Four financial applications of entropy, of sharply differing relevance to this project**: (a) market
   efficiency — entropy of a price string as a literal, quantifiable proxy for market efficiency at a point
   in time, with the striking, mechanism-grounded claim that "bubbles are formed in compressed (low
   entropy) markets" (a possible connection point to Chapter 17's structural-break/explosiveness material,
   not yet explored by either chapter); (b) maximum entropy generation (Fiedor 2014a-c) — the hypothesis
   that the *most* unpredictable future outcome may be the most profitable specifically because it's least
   anticipated by frequentist models and most likely to trigger stop-loss cascades, a genuinely interesting,
   falsifiable, and explicitly named-mechanism hypothesis (the "black swan scenario" triggering a
   self-reinforcing stop-loss cascade — directly resonant with RESEARCH_RULES.md's own capital-preservation caution
   about right-but-early/stop-loss risk); (c) portfolio concentration — not applicable to this project's
   single-instrument scope, the same structural mismatch pattern as Chapters 10 and 16; (d) market
   microstructure — entropy of quantized order-flow imbalance as a feature for predicting **adverse
   selection risk**, built on the VPIN (volume-synchronized probability of informed trading) framework —
   directly, explicitly relevant to this project's own MBO corpus and its already-logged history of adverse-
   selection concerns from the prior v14.0 research cycle (passive-fill adverse selection was one of that
   cycle's two decisive negative findings, explicitly preserved as prior research per RESEARCH_RULES.md §0).

### Assumptions

- The plug-in estimator's validity requires n ≫ w and a stationary, ergodic source — a real, checkable
  precondition, not automatically satisfied by any arbitrary OHLCV-derived encoding.
- The Lempel-Ziv/Kontoyiannis estimators are derived under stationarity, ergodicity, finitely many values,
  and the Doeblin condition — though the chapter gives a modified estimator (H̃) that avoids needing the
  Doeblin condition specifically, a genuine methodological refinement stated explicitly, not glossed over.
- The market-efficiency and maximum-entropy-generation applications (item 7a, 7b) are both explicitly
  attributed as *hypotheses* from cited papers (Fiedor 2014a-c), not established, independently-verified
  findings — RESEARCH_RULES.md §0.12's authority hierarchy would treat these as hypothesis-generating source
  material (rank 4, AFML-cited literature) requiring this project's own independent testing before being
  trusted, exactly as the book itself frames them (the chapter states Fiedor "argues," not "proves").
- The VPIN/adverse-selection application (item 7d) assumes a volume-clock sampling scheme and a
  tick-classification rule (tick rule or Lee-Ready algorithm) are already in place — infrastructure this
  project's engine already has some of from the v14.0 MBO-microstructure cycle (per RESEARCH_RULES.md §2, the full
  MBO stack remains available, not mandatory), making this one of the more readily actionable applications
  in the chapter if the MBO corpus is ever engaged for a specific research question per RESEARCH_RULES.md §0.3.

### Supporting evidence

- The Normal-process entropy benchmark experiment (Figure 18.1) is a genuine, quantified validation showing
  where a specific estimator (Kontoyiannis') succeeds and fails as a function of alphabet size — a concrete,
  checkable result, though run on synthetic (drawn-from-known-distribution) data, consistent with the
  chapter's overall register (see Limitations).
- The worked "10000111 vs 10000110" example (item 3) is a fully explicit, checkable numeric illustration of
  a real estimator limitation, not just an assertion.
- The VPIN derivation (item 7d) is grounded in a specific, well-established microstructure literature
  (Easley, López de Prado & O'Hara, several papers 1996-2012c) already partially familiar to this project
  from the v14.0 cycle's own microstructure research — this is the chapter's most externally-grounded,
  real-market-motivated application.
- No real financial dataset is used within the chapter's own exposition for the entropy-estimation methods
  themselves — all illustrative examples are either synthetic (Normal-process benchmarking) or purely
  numeric/toy (the binary-string examples); real-data application (E-mini S&P 500 dollar bars) is again
  deferred entirely to the exercises (18.1-18.4), consistent with the predominant Part 2/3 pattern, though
  Chapter 17 had briefly broken from it.

### Limitations

- **This chapter is purely a feature-construction toolkit — it makes no claim that entropy features
  actually predict anything tradeable on any real instrument.** Every one of the four financial applications
  (item 7) is presented as a hypothesis or a definitional framework, not a validated finding — this is
  explicitly consistent with RESEARCH_RULES.md §0.5's "theory before statistics" and §0.6 "name the loser"
  disciplines (a candidate feature must trace to a stated, falsifiable mechanism before being tested), and
  this chapter supplies several such mechanisms without testing any of them itself.
- The encoding-scheme discussion (item 4) surfaces a real, unresolved methodological choice (binary vs.
  quantile vs. sigma encoding) with opposing biases — this project would need to test multiple encodings
  and understand how the choice affects any resulting entropy feature's apparent predictive power, rather
  than picking one arbitrarily, to avoid a subtle form of researcher-degree-of-freedom overfitting (an
  under-examined connection to RESEARCH_RULES.md §0.7's curve-fitting bias check that this chapter itself does not
  explicitly draw).
- The portfolio-concentration application (item 7c) is, like Chapters 10/16, inapplicable to this project's
  single-instrument scope — a third instance of the "structural mismatch" category.

### How this relates to project objectives

- **Directly supplies two new, concrete, falsifiable candidate mechanisms for Phase 4/5 hypothesis
  generation**: (1) momentum-vs-mean-reversion conditioned on price-series entropy (item 1), and (2) the
  maximum-entropy/black-swan/stop-loss-cascade hypothesis (item 7b) — both traceable to a stated mechanism
  per RESEARCH_RULES.md §0.6, neither yet tested, both logged as candidates rather than adopted.
- **Directly relevant to this project's own MBO corpus and its historical adverse-selection findings**: the
  VPIN-based adverse-selection entropy feature (item 7d) is the single most concretely actionable
  application in the chapter, given this project's existing MBO tooling (per RESEARCH_RULES.md §2) and its
  documented v14.0-cycle history of adverse-selection being a decisive negative finding for passive-limit
  execution. If execution-method research (Phase 7) ever revisits passive orders under the new, open
  execution-method regime (RESEARCH_RULES.md §0.4), this entropy-based adverse-selection feature would be a
  natural, source-grounded tool to test — a genuine instance of RESEARCH_RULES.md §5's "permissive re-scoping"
  principle (re-examining v14.0 findings under new tools/assumptions) becoming concretely actionable.
- **A candidate refinement to the encoding-choice discipline**: this project should log and test multiple
  encoding schemes explicitly (per item 4) rather than defaulting to one, treating the encoding choice
  itself as a variant subject to RESEARCH_RULES.md's variant-budget discipline if entropy features are ever
  developed.
- **A speculative, unexplored connection worth flagging for the end-of-Phase-1 synthesis**: the market-
  efficiency application's "bubbles form in compressed (low-entropy) markets" claim (item 7a) is
  conceptually adjacent to Chapter 17's explosiveness/structural-break material (both concern detecting
  bubble-like regimes) but neither chapter explicitly connects the two — a candidate combined feature
  (entropy + SADF/QADF) for Phase 4/5, not yet proposed by the source material itself.

### Comparison with previously read chapters

- **Directly reuses and extends Chapter 4's fractional differentiation**: the chapter explicitly recommends
  encoding fractionally (not integer) differentiated series when possible, "as they still contain some
  memory" — a direct, stated integration point between two previously separate chapters' techniques,
  reinforcing the "Part 1 supplies prerequisite infrastructure" reading one more time, now extended into
  Part 4.
- **Directly reuses Chapter 2's bar-construction discussion**: the heteroscedasticity problem with time
  bars, and volume/dollar bars as a partial fix, is explicitly re-invoked here in the context of encoding
  choice — directly touching Tension #1 again (this is now the third chapter, after Chapters 2 and
  implicitly 5, to independently flag time bars' statistical weaknesses, this time via a completely
  different lens — entropy-encoding efficiency rather than serial correlation/normality).
- **Directly cites and builds on the same Easley/López de Prado/O'Hara microstructure literature already
  encountered in this project's own v14.0-cycle prior research** — a genuine continuity point between the
  new v15.0 corpus and the archived v14.0 body of work, consistent with RESEARCH_RULES.md's explicit instruction to
  treat prior MBO-microstructure research as available, reusable material, not to be silently ignored.
- **A different kind of "structural mismatch" than Chapters 10/16**: unlike those chapters (entirely
  inapplicable multi-asset/continuous-sizing techniques), this chapter is a mixed bag — one clearly
  inapplicable application (portfolio concentration) alongside genuinely actionable ones (momentum/mean-
  reversion conditioning, adverse-selection features) within the same chapter. Worth noting this is finer-
  grained than the chapter-level structural-mismatch pattern seen so far.
- **No new tension found.** Reinforces Tension #1 from a new angle rather than creating a new conflict.
  Tensions #1 and #3 remain the two outstanding items in the book after 18 of 22 chapters.

### Established methodology vs. opinion vs. author's own contribution

- **Established, foundational, properly attributed**: Shannon's entropy (Shannon 1948), Kolmogorov's
  redundancy/complexity connection (Kolmogorov 1965), the Lempel-Ziv algorithm (Ziv & Lempel 1978),
  Kontoyiannis' LZ entropy estimator and its refinement in Gao, Kontoyiannis & Bienenstock (2008), Ornstein
  & Weiss's (1993) convergence theorem — this chapter, like Chapter 17, draws heavily and explicitly on an
  external, decades-deep information-theory literature rather than the author's predominantly self-cited
  apparatus from Chapters 10-16.
- **Explicitly flagged as another researcher's hypothesis, not the author's own established claim**: the
  maximum-entropy-generation trading hypothesis (item 7b) is directly attributed to Fiedor (2014a-c) with
  "he argues" language — RESEARCH_RULES.md §0.12/§6 would correctly classify this as a reasonable hypothesis from a
  cited source, not an established finding, requiring this project's own independent test before being
  trusted.
- **Author's own contribution, self-cited**: the VPIN/PIN microstructure application (Easley, López de
  Prado & O'Hara, several papers) and the portfolio-concentration entropy statistic's connection (citing
  Meucci 2009 for the original statistic, with the author supplying the generalized-mean framing that
  explains *why* it's entropy-like).

### Open questions requiring future validation

- **Q18.1**: Does price-series entropy (via plug-in or Kontoyiannis estimation, under some specific
  encoding) actually distinguish periods where momentum outperforms from periods where mean-reversion
  outperforms, on MNQ specifically? Open, concrete Phase 4/5 hypothesis, not yet tested.
- **Q18.2**: Which encoding scheme (binary, quantile, sigma) produces the most reliable/stable entropy
  estimate for MNQ's own OHLCV-bar return series, and does the choice materially change any downstream
  feature's apparent predictive power? Open, concrete Phase 3 methodology question if entropy features are
  pursued — directly relevant to avoiding a subtle curve-fitting risk in the encoding choice itself.
  **Q18.3**: If Phase 7 ever revisits passive-limit execution under the new, open execution-method regime,
  would a VPIN-style, entropy-based adverse-selection feature (built from the existing MBO corpus) meaningfully
  predict or explain the adverse selection the v14.0 cycle found decisively present? A concrete, source-
  grounded re-scoping opportunity per RESEARCH_RULES.md §5's permissive re-examination principle — not yet pursued,
  and strictly conditional on Phase 7 revisiting execution method at all.

### Research opportunities identified (not implemented)

- **Phase 4/5 (candidate hypothesis)**: test whether price-series entropy conditions the relative
  performance of momentum vs. mean-reversion signals on MNQ — a falsifiable, mechanism-grounded hypothesis
  per RESEARCH_RULES.md §0.6, not yet tested (Q18.1).
- **Phase 4/5 (candidate hypothesis)**: test the maximum-entropy/black-swan/stop-loss-cascade hypothesis
  (Fiedor 2014a-c) — treated as a hypothesis-generating source per the authority hierarchy, requiring this
  project's own independent validation, not adopted on the book's authority alone.
- **Phase 3 methodology**: if entropy features are pursued, explicitly test multiple encoding schemes
  (binary/quantile/sigma) rather than defaulting to one, logging the choice itself under the variant-budget
  discipline (Q18.2).
- **Phase 7 (conditional, high-value if pursued)**: build a VPIN-style, entropy-based adverse-selection
  feature from the existing MBO corpus, as a source-grounded way to re-examine the v14.0 cycle's decisive
  passive-fill adverse-selection finding under the new execution-method-open regime (Q18.3) — strictly
  conditional on Phase 7 actually revisiting execution method.
- **End-of-Phase-1 synthesis note**: flag the unexplored conceptual connection between entropy-based market-
  efficiency measurement (this chapter) and SADF/QADF/CADF explosiveness detection (Chapter 17) as a
  candidate combined-feature idea for Phase 4/5 — both target bubble/regime detection via different
  mathematical lenses, and neither source chapter connects them explicitly.


---

## Chapter 19 — Microstructural Features (closes Part 4)

### Core ideas

1. **A three-generation taxonomy of microstructure theory**, each generation adding a layer of strategic
   structure: first-generation (price-sequence-only models — tick rule, Roll model); second-generation
   (strategic trade models incorporating volume — Kyle's lambda, Amihud's lambda, Hasbrouck's lambda); third-
   generation (sequential trade models with informed/uninformed trader arrival rates — PIN, VPIN). This
   taxonomy is itself a useful organizing structure this project's own microstructure work (from the v14.0
   cycle) can be located within.
2. **First-generation tools directly reusable regardless of dataset**: the tick rule (aggressor-side
   classification from price changes alone) and five specific, concretely named transformations of the
   resulting {b_t} sequence that create informative features — Kalman-filtered forecasts, structural breaks
   on those forecasts (explicit callback to Ch.17), entropy of the sequence (explicit callback to Ch.18),
   Wald-Wolfowitz runs-test t-values, and fractional differentiation of the cumulative sequence (explicit
   callback to Ch.5). **This is the most explicit, direct cross-referencing of prior chapters found anywhere
   in the book** — five distinct techniques from five distinct earlier chapters (5, 17, 18, plus two general
   statistical tools) are named together as an integrated feature-construction menu for one single base
   series, powerfully reinforcing the "composable pipeline" reading established since Chapter 5's own
   Exercise 5.6.
3. **The Roll model**, deriving the effective bid-ask spread purely from the serial covariance of price
   changes (c = sqrt(max{0, -Cov[dp_t, dp_{t-1}]})), explicitly useful for instruments without observable
   multi-level order book data (e.g., illiquid corporate bonds) — a lower-priority tool for MNQ specifically,
   given MNQ's deep, liquid, fully-observable order book, but the underlying logic (serial covariance as a
   liquidity proxy) is conceptually reusable.
4. **High-low volatility estimators (Beckers 1983, Parkinson 1980) and the Corwin-Schultz bid-ask spread
   estimator built on them** — directly, immediately applicable to this project's own primary OHLCV dataset,
   since it requires only High/Low prices, no tick-level data at all. This is one of the few techniques in
   the entire Part 4 that is native to bar-level (not tick-level) data by construction — a notable exception
   to Tension #1's general pattern that Part 1's/Part 4's best-evidenced techniques assume tick data.
5. **Kyle's Lambda, Amihud's Lambda, and Hasbrouck's Lambda** — three increasingly refined price-impact/
   illiquidity estimators, **all three already directly used and extensively tested in this project's own
   archived v14.0 MBO-microstructure research cycle** (per this project's own memory: KyleLambdaEstimator
   was a load-bearing tool across multiple v14.0 trials, including the session-28 fast-window real-time-lag
   test that closed idea #12). This is not new information to this project's own applied experience, but the
   chapter gives the full theoretical derivation (Kyle's equilibrium-model derivation of lambda, mu, alpha,
   beta from first principles) that this project's prior empirical work used without necessarily deriving
   from scratch — a valuable theoretical grounding check for infrastructure already built and tested.
6. **A methodological aside stated as the author's own practitioner observation, not literature-backed**:
   "the t-values associated with these microstructural estimates are more informative than the (mean)
   estimates themselves... t-values are re-scaled by the standard deviation of the estimation error, which
   incorporates another dimension of information absent in mean estimates." Explicitly flagged by the author
   as his own observation ("the literature does not mention this"), not an established finding — a
   genuinely reusable practical tip for this project's own Kyle's-lambda/VPIN feature engineering, evaluated
   per RESEARCH_RULES.md §0.12 as engineering judgment (rank 3), not proven methodology.
7. **PIN and VPIN derived from scratch**, giving this project's already-used VPIN tooling (from v14.0 and
   Ch.18's cross-reference) its full underlying derivation for the first time in this reading — including
   the explicit, important caveat that **VPIN's predictive validity is actually disputed in the literature**:
   Andersen & Bondarenko (2013) found VPIN does *not* predict volatility well via linear regression, while
   multiple other cited studies found it does have predictive power. The chapter's own resolution is
   pointed and directly relevant to RESEARCH_RULES.md's own ML-methodology stance: "linear regression... was already
   known to 18th-century mathematicians... economists should not be surprised when it fails to recognize
   complex non-linear patterns" — i.e., the disagreement may reflect a linear-model limitation, not VPIN's
   actual uselessness, a genuinely important nuance for this project to carry forward if VPIN is used in any
   linear-model context.
8. **Several "theory-agnostic but plausibly informative" features** (§19.6): the distribution of order
   sizes (round-number clustering as a detectable signature of human/"mouse" traders, with striking, precise
   cited frequency ratios — size 100 is 16.8x more frequent than size 99 on E-mini S&P 500 — a concrete,
   checkable, real-market finding); cancellation rates and a taxonomy of four named predatory algorithm
   types (quote stuffers, quote danglers, liquidity squeezers, pack hunters) — each a genuinely distinct,
   mechanism-specific "loser" or "predator" archetype directly relevant to RESEARCH_RULES.md §0.6's discipline;
   TWAP-execution-algorithm detection via intraminute volume-timing patterns; options-market cross-
   information; and serial correlation of signed order flow (splitting vs. herding, empirically
   distinguished by Toth et al. 2011 as predominantly splitting at short timescales).
9. **The chapter's own closing section — a genuinely novel, rigorously derived proposal, explicitly
   presented as addressing "a major flaw in the market microstructure literature"**: a formal, information-
   theoretic *definition* of microstructural information, grounded not in any specific feature but in the
   predictive performance of a market-maker's own decision model. The procedure: fit a classifier predicting
   market-making profit/loss from microstructural features, compute the resulting cross-entropy loss
   out-of-sample, fit a KDE to the distribution of (negative) losses, and define "information" at any point
   in time as the CDF-transformed percentile of that loss (phi_tau in (0,1)) — i.e., **information is
   defined relative to how badly a well-specified market-making model is currently failing to predict**, not
   by any a priori feature. The Flash Crash (May 6, 2010) is given as the motivating real-world case: not
   one bad prediction, but "the accumulation of thousands of prediction errors" that a rising-cross-entropy-
   loss monitor would have flagged in time to widen spreads and avoid the eventual forced stop-out cascade.

### Assumptions

- The Roll model's assumptions (random-walk mid-price, no drift, IID buy/sell probability, no serial
  dependence in trade side) are explicitly acknowledged by the chapter itself as "against all empirical
  observations" in general, but argued to be less unrealistic "with a proper sampling procedure" (a direct
  callback to Chapter 2's bar-construction discussion) — a real, load-bearing caveat on when this specific
  tool's assumptions are even approximately reasonable.
- Kyle's lambda derivation assumes a single informed trader with perfect knowledge of terminal value v, and
  a market maker who cannot distinguish informed from noise order flow — a stylized theoretical
  construction, useful for deriving the *functional form* of price impact, not a literal description of
  MNQ's actual, highly competitive, many-participant market microstructure.
- The novel "microstructural information" definition (item 9) assumes a genuinely well-specified market-
  making decision model exists to measure cross-entropy loss against — this is a real, nontrivial
  prerequisite (a full labeled classifier of market-making profit/loss) this project does not currently
  have, making the proposal conceptually elegant but not immediately implementable without substantial
  supporting infrastructure.

### Supporting evidence

- Kyle's, Amihud's, and Hasbrouck's lambdas are each illustrated with a real-data histogram (Figures 19.1-
  19.3, E-mini S&P 500 futures) — genuine real-market illustration, continuing Chapter 17's return to
  Part-1-style evidentiary standards after the mostly-synthetic Chapters 6-16 stretch.
- The round-trade-size clustering finding (item 8) cites specific, precise empirical ratios from Easley et
  al. (2016) on real E-mini S&P 500 data — a concrete, checkable, real-market finding, not a theoretical
  claim.
- The VPIN predictive-validity dispute (item 7) is presented with citations on both sides (Andersen &
  Bondarenko 2013 against; Abad & Yague 2012, Bethel et al. 2012, Cheung et al. 2015, Kim et al. 2014, Song
  et al. 2014, Van Ness et al. 2017, Wei et al. 2013 for) — an unusually balanced, non-cherry-picked
  presentation of a genuinely contested empirical question, a notable and welcome departure from this
  chapter's (and the book's) more typical presentation of the author's own cited work as settled.
- The novel information-theoretic definition (item 9) is presented as original to this chapter/the author's
  related work (López de Prado 2017 self-cited) with no independent empirical validation shown in this
  chapter itself — a reasoned proposal, not yet an established, tested result, and should be weighted
  accordingly per RESEARCH_RULES.md §6.

### Limitations

- Many of this chapter's most theoretically rich tools (tick rule, Roll model, Kyle/Amihud/Hasbrouck
  lambdas, PIN/VPIN, order-size distributions, cancellation-rate features) all require tick-level or
  order-level data — directly implicated by Tension #1 (this project's OHLCV default cannot support them
  without engaging the MBO corpus per RESEARCH_RULES.md §0.3's "genuine research reason" standard). The Corwin-
  Schultz/high-low volatility estimator is the clear, notable exception, being OHLCV-native.
- The novel microstructural-information definition (item 9), while conceptually elegant, requires
  substantial prerequisite infrastructure (a full market-making profit/loss classifier) this project does
  not have and has not scoped — not immediately actionable, logged as a longer-term, ambitious candidate
  rather than a near-term Phase 3/5 task.
- The VPIN predictive-validity dispute (item 7) is left genuinely unresolved by the chapter itself — this
  project should not treat VPIN's usefulness as either confirmed or refuted by this reading, and should test
  it independently (consistent with RESEARCH_RULES.md §0.12's evidence hierarchy) rather than adopting either side's
  conclusion by citation count.

### How this relates to project objectives

- **This chapter retroactively validates and theoretically grounds core infrastructure this project's
  archived v14.0 cycle already built and extensively used** (Kyle's Lambda, in particular — the
  `KyleLambdaEstimator` was load-bearing across that cycle's own research, including the session-28 fast-
  window real-time-lag test). This is a genuine, concrete instance of RESEARCH_RULES.md §2's promise that "the full
  MBO stack, if and when a specific question calls for it" remains available and reusable — this chapter
  supplies the theoretical derivation this project's own applied tooling can now be explicitly checked
  against.
- **Directly, immediately actionable at this project's current OHLCV-primary stage**: the Corwin-Schultz/
  high-low bid-ask spread and volatility estimator requires only High/Low columns, already present in
  `data/ohlcv-1m` — a rare Part 4 technique with zero dependency on the MBO corpus, a genuine candidate for
  near-term Phase 3 feature construction without needing to invoke RESEARCH_RULES.md §0.3's "genuine research
  reason" justification for MBO use.
- **Directly supplies four new, sharply distinct, named "loser"/"predator" mechanisms for Phase 4/5
  hypothesis generation** (quote stuffers, quote danglers, liquidity squeezers, pack hunters) — each a
  concrete, falsifiable candidate per RESEARCH_RULES.md §0.6, conditional on this project ever re-engaging MBO data
  for a specific, justified research question (per §0.3) to detect these signatures.
- **The novel microstructural-information proposal (item 9) is a genuinely ambitious, longer-horizon
  candidate research direction** — not a near-term Phase 3/5 task, but worth logging explicitly as a
  possible advanced Phase 6+ direction if this project ever builds a market-making-style decision model
  (a significant undertaking, not implied by anything currently planned).
- **The VPIN-predictive-validity dispute directly reinforces RESEARCH_RULES.md's own ML-methodology caution**
  (§0.5's "theory before statistics," and the general skepticism toward any single technique's claimed
  power) — a concrete, real, cited example of a well-known microstructure statistic's usefulness being
  genuinely disputed in the peer-reviewed literature, reinforcing why this project must test VPIN (or any
  borrowed feature) independently rather than trusting citation count or authority.

### Comparison with previously read chapters

- **The most extensively cross-referencing chapter in the entire book**: explicit, direct callbacks to
  Chapter 2 (bar sampling/volume clock), Chapter 3 (labeling), Chapter 5 (fractional differentiation),
  Chapter 9 (cross-entropy loss), Chapter 17 (structural breaks), and Chapter 18 (entropy) — six other
  chapters explicitly named and reused within this single chapter, the clearest, most complete demonstration
  yet of AFML's material forming one deeply integrated system rather than a sequence of independent topics.
- **Directly continues Chapter 18's VPIN thread** (already flagged in Ch.18's own notes as the most
  actionable microstructure application) with the full PIN/VPIN derivation this project's Ch.18 notes had
  only partially covered — Q18.3 (VPIN-based adverse-selection re-scoping of the v14.0 finding) is now
  better-grounded with the complete theoretical apparatus.
- **A genuine, direct connection to this project's own pre-Phase-1 applied history**: Kyle's Lambda is not
  merely a book concept here — it's a tool this project's own archived v14.0 research already built,
  tested, and relied upon (session 22's Q23 test, session 28's real-time-lag test). This is the first
  instance in Phase 1 where a chapter's content directly intersects with this project's own prior empirical
  work, not just its theoretical framework — worth flagging prominently in the end-of-Phase-1 synthesis as a
  concrete point of continuity between the archived v14.0 cycle and the new v15.0 corpus.
- **No new tension found**, though this chapter sharply reinforces Tension #1's practical stakes: most of
  its richest tools need tick/order data, again raising the "genuine research reason" bar RESEARCH_RULES.md §0.3
  sets for engaging the MBO corpus. Tensions #1 and #3 remain the two outstanding items in the book after 19
  of 22 chapters, with Part 4 now complete.

### Established methodology vs. opinion vs. author's own contribution

- **Established, extensively and properly cited to a genuine, decades-deep external literature**: the tick
  rule (Aitken & Frino 1996), Roll's model (Roll 1984), Beckers/Parkinson high-low volatility (1983/1980),
  Corwin-Schultz (2012), Kyle's model (Kyle 1985), Amihud's lambda (Amihud 2002), Hasbrouck's lambda
  (Hasbrouck 2009), PIN (Easley et al. 1996), VPIN (Easley et al. 2008-2013) — this chapter, like Chapter
  17, is heavily grounded in established, external, peer-reviewed microstructure economics, not primarily
  the author's own self-cited apparatus (though the author, López de Prado, is himself a co-author on several
  of the VPIN/flow-toxicity papers cited, being a genuine contributor to this specific literature, not merely
  citing it from outside).
- **Author's own contribution, explicitly self-flagged as original and unproven-by-others**: the t-value-
  over-mean-estimate practitioner observation (item 6, "the literature does not mention this") and the
  novel microstructural-information definition (item 9, explicitly framed as correcting "a major flaw in the
  market microstructure literature") — both clearly original contributions of this specific chapter/author,
  not attributed to or validated by outside sources within the chapter itself.
- **A genuinely balanced presentation of contested findings**, unusual for this book: the VPIN predictive-
  validity dispute (item 7) is presented with citations on both sides rather than resolved in the author's
  own favor — worth noting as a model instance of the intellectual honesty RESEARCH_RULES.md §6 asks this project to
  practice in its own reporting.

### Open questions requiring future validation

- **Q19.1**: Does the Corwin-Schultz high-low bid-ask spread/volatility estimator, applied to MNQ's own
  `data/ohlcv-1m` High/Low columns, produce a plausible, useful liquidity/volatility feature? A concrete,
  low-cost, immediately-testable Phase 2/3 question, since this technique requires no MBO data at all.
- **Q19.2**: Does this project's own archived v14.0 `KyleLambdaEstimator` implementation match the
  theoretical derivation given in this chapter, and does revisiting it under this chapter's full theoretical
  grounding suggest any refinement? A concrete, low-cost verification task connecting archived infrastructure
  to newly-read theory.
- **Q19.3**: Is VPIN actually predictive of anything relevant to this project's own MNQ research (volatility,
  adverse selection, or otherwise), tested independently rather than assumed either way given the genuinely
  disputed literature? Open, directly extends Q18.3.
- **Q19.4**: Would any of the four predatory-algorithm signatures (quote stuffers, danglers, liquidity
  squeezers, pack hunters) be detectable and relevant on MNQ specifically, if the MBO corpus is ever
  re-engaged for a specific, justified research question? Open, conditional on RESEARCH_RULES.md §0.3's "genuine
  research reason" standard being met.

### Research opportunities identified (not implemented)

- **Phase 2/3 (high-value, immediately actionable, no MBO dependency)**: implement and test the Corwin-
  Schultz bid-ask spread/high-low volatility estimator directly on `data/ohlcv-1m`'s existing High/Low
  columns — the single most readily actionable microstructural technique in this entire chapter, given this
  project's OHLCV-primary default.
- **Phase 3 (verification, low-cost)**: cross-check this project's own archived v14.0 `KyleLambdaEstimator`
  implementation against this chapter's full theoretical derivation, as a concrete instance of RESEARCH_RULES.md
  §5's "re-scope prior conclusions" discipline applied to existing infrastructure rather than findings.
  **Phase 4/5 (candidate hypotheses)**: test VPIN's actual predictive power on MNQ independently (Q19.3),
  and treat the four predatory-algorithm archetypes as candidate named-loser mechanisms if/when the MBO
  corpus is re-engaged for a specific, justified question (Q19.4).
- **Phase 6+ (ambitious, long-horizon, not currently planned)**: consider the novel microstructural-
  information definition (cross-entropy-loss-based, item 9) as a possible advanced research direction if
  this project ever builds a market-making-style decision model — logged for completeness, not as a
  near-term task.
- **End-of-Phase-1 synthesis note**: flag this chapter as the clearest point of direct continuity between
  the archived v14.0 MBO-microstructure cycle and the new v15.0 book-reading corpus (via Kyle's Lambda
  specifically) — worth stating explicitly that Phase 1's reading is not happening in a vacuum relative to
  this project's own prior empirical work, but is actively intersecting with and grounding it.

---

## Part 4 ("Useful Financial Features," Chapters 17-19) — interim synthesis

Part 4 is now complete. Three things worth holding at this level:

1. **A partial return to real-market evidentiary standards**, breaking the mostly-synthetic pattern of
   Chapters 6-16: Chapter 17 (SADF/QADF/CADF on real E-mini S&P 500 data), Chapter 19 (Kyle's/Amihud's/
   Hasbrouck's lambdas and order-size distributions on real E-mini S&P 500 data), and Chapter 18 (partially,
   via its Normal-process benchmark) all lean more heavily on real or quasi-real illustration than the
   Part 2/3 stretch did. Combined with heavier reliance on established, external, decades-deep literature
   (econometric bubble-detection in Ch.17; microstructure economics in Ch.19) rather than the author's
   predominantly self-cited apparatus in Chapters 10-16, Part 4 reads as the most externally-grounded part
   of the book so far.
2. **A direct, concrete continuity point with this project's own pre-Phase-1 history**: Chapter 19's
   treatment of Kyle's Lambda and VPIN connects straight back to the archived v14.0 MBO-microstructure
   cycle's own applied tooling and findings (the `KyleLambdaEstimator`, the adverse-selection findings that
   helped close that cycle). This is the first time in Phase 1 that a chapter's content has directly
   intersected with this project's own prior empirical work, not just its abstract framework — a concrete
   reminder that RESEARCH_RULES.md's promise to keep the v14.0 MBO stack "available, not mandatory" is not merely
   theoretical.
3. **Tension #1 (bar construction) is reinforced repeatedly but never contradicted or resolved** across all
   three Part 4 chapters — via encoding efficiency (Ch.18), and via the sheer volume of tick/order-level
   tools in Ch.19 that cannot be applied to OHLCV data without engaging the MBO corpus under RESEARCH_RULES.md
   §0.3's "genuine research reason" standard. The Corwin-Schultz estimator (Ch.19) stands out as a rare,
   notable OHLCV-native exception. No new tensions arose in Part 4; Tensions #1 and #3 remain the book's
   only two outstanding items after 19 of 22 chapters.

Six new candidate mechanisms/hypotheses were logged across Part 4 (momentum/mean-reversion-by-entropy,
maximum-entropy/black-swan, regime-transition-slow-trader, plus four predatory-algorithm archetypes) — the
richest single-part yield of falsifiable, name-the-loser-compliant hypotheses in the book so far, alongside
one immediately actionable, zero-MBO-dependency technique (Corwin-Schultz) ready for near-term Phase 2/3
testing.


---

## Chapter 20 — Multiprocessing and Vectorization (Part 5, "High-Performance Computing Recipes," opens here)

### Core ideas

1. **Vectorization as the simplest form of parallelization**: replacing explicit nested loops with
   matrix/iterator operations, illustrated via a Cartesian-product example. Motivation stated plainly:
   vectorized code scales to arbitrary dimensionality without rewriting, and lets Python delegate to
   compiled C/C++ under the hood.
2. **Why Python achieves parallelism via multiprocessing, not multithreading**: the Global Interpreter Lock
   (GIL) restricts Python to one thread per core at a time, so true parallel speedup requires separate
   processes (which don't share memory, avoiding write conflicts, at the cost of harder inter-process
   object sharing). This is presented as a language-specific constraint, not a general computing principle.
3. **Atoms and molecules**: a naming convention for job decomposition — atoms are indivisible tasks,
   molecules are groups of atoms processed sequentially within one thread, and parallelization happens at
   the molecule level. Two partitioning schemes are given: linear partitions (equal-sized molecules, fine
   for uniform-cost atoms) and two-nested-loop partitions (a closed-form derivation for splitting a
   triangular workload — e.g., a lower/upper-triangular matrix of pairwise operations — into
   equal-total-work molecules despite wildly uneven per-atom cost). The chapter explicitly names two
   concrete examples of tasks needing the triangular scheme: **computing a SADF series (Chapter 17)** and
   evaluating multiple barrier touches (Chapter 3) — directly closing the loop on Q17.2's flagged SADF
   compute-cost concern with a specific, applicable engineering technique, not just a warning.
4. **A full, reusable multiprocessing engine is given end-to-end**: `mpPandasObj` (the function silently
   used throughout the book without being defined until now) — job preparation, atom/molecule partitioning,
   `mpBatches` for load-balancing uneven molecules across more jobs than cores, single-thread execution mode
   for debugging (explicitly justified: multiprocessing bugs are "Heisenbugs" that change behavior under
   scrutiny), asynchronous parallel execution via `multiprocessing.Pool` and `imap_unordered`, a callback-
   unwrapping trick (`expandCall`) that turns a dictionary into a function call (described as "the trick at
   the core of the multiprocessing engine"), a required pickling workaround for bound methods, and an
   on-the-fly output-reduction enhancement (`processJobsRedux`/`mpJobList`) to avoid holding all molecular
   outputs in memory simultaneously when outputs are large.
5. **A concrete example demonstrating that parallelization is sometimes a memory-management necessity, not
   just a speed optimization**: computing principal components on a large `Z'Z` covariance-derived
   projection by processing column-subsets ("sparse" molecules) sequentially per worker and reducing on the
   fly, explicitly framed around datasets "where Z contains billions of datapoints" that "could not be
   solved without parallelization... even if we were willing to wait longer."

### Assumptions

- The chapter's engineering recommendations assume a multi-core single-server or HPC-cluster environment is
  actually available and worth the engineering investment — consistent with RESEARCH_RULES.md §0.11's own explicit
  stance that Python's performance is "unlikely" to be a bottleneck at this project's 1-minute-bar frequency,
  meaning most of this chapter's specific techniques are conditional on a genuine, measured need, not a
  default engineering posture for this project.

### Supporting evidence

- Every technique is accompanied by complete, runnable code (Snippets 20.1-20.14), and the linear vs.
  triangular partition schemes are backed by closed-form derivations (the r_1, r_2, ..., r_m recursion for
  triangular partitioning) — independently verifiable engineering mathematics, not just assertions.
- No financial dataset or empirical performance benchmark is reported in-chapter (e.g., no measured speedup
  numbers on real data) — this is pure infrastructure/engineering content, appropriately evaluated as
  established computer-science methodology (RESEARCH_RULES.md §0.12 rank 2/3 territory) rather than a financial
  claim requiring independent empirical verification.

### Limitations

- This chapter is infrastructure, not a research finding — it makes no claims requiring validation against
  MNQ data or this project's own corpus. Its relevance is entirely conditional on this project actually
  hitting a measured computational bottleneck.
- Consistent with RESEARCH_RULES.md §0.13's "add complexity only when a specific, measured benefit justifies it,"
  none of this chapter's specific engines (`mpPandasObj`, `processJobsRedux`) should be adopted preemptively
  — they are a reference implementation to reach for if and when a specific Phase 3+ computation (most
  plausibly a SADF-style feature, per Chapter 17's Q17.2) is actually shown to need it.

### How this relates to project objectives

- **Directly, concretely answers Q17.2**: if this project ever adopts SADF-style structural-break features
  (Chapter 17) at its full 72-month, 1-minute-bar corpus scale, this chapter's two-nested-loop partitioning
  scheme and `mpPandasObj`/`mpJobList` engine are the source-recommended, ready-to-use engineering pattern
  for making that computation tractable — a direct, actionable link between two chapters' content.
- **Reinforces, rather than overrides, RESEARCH_RULES.md §0.11's existing engineering stance**: Python remains the
  right default, and performance work should be triggered by a specific, measured bottleneck (this chapter
  itself, per its own motivation section, exists because "ML algorithms are computationally intensive," not
  because of a generic best-practice mandate) — this project should treat Chapter 20 as a toolbox to open
  only when Phase 3+ actually measures a bottleneck (e.g., SADF at full corpus scale), not as infrastructure
  to build speculatively now.
- **The atoms/molecules terminology and the debugging-via-single-thread-mode discipline are both directly
  reusable engineering conventions** if/when this project builds any parallelized feature-computation
  pipeline — low-cost to adopt, not requiring the heavier engine components unless the corresponding
  computational need actually arises.

### Comparison with previously read chapters

- **Directly, explicitly resolves Chapter 17's own deferred computational-cost concern**: Chapter 17 stated
  "Chapter 20 will present some parallelization strategies useful in these situations" regarding SADF's
  O(T-squared) cost — this chapter delivers exactly that, closing a cross-chapter loop opened four chapters
  earlier and directly answering this project's own logged Q17.2.
  **Also explicitly reuses Chapter 3's barrier-touch computation and Chapter 8's PCA computation** as
  concrete illustrative examples — continuing the well-established pattern of AFML's material forming one
  integrated system, though here the reuse is illustrative (these are cited as *examples* of triangular/
  large-memory problems) rather than a structural dependency the way Chapter 4's machinery was consumed
  elsewhere.
- **A different register from every other chapter so far**: pure software engineering, not financial
  methodology, statistics, or market microstructure — the first chapter in the book with essentially zero
  financial content of its own. Correctly and explicitly scoped by RESEARCH_RULES.md §0.11 as background
  infrastructure knowledge, not a research finding requiring independent validation.
- **No new tension found, and none of the existing tensions (#1, #3) are touched** — this chapter operates
  in an entirely different domain (computational engineering) than either open tension concerns.

### Established methodology vs. opinion vs. author's own contribution

- **Established, standard computer science**: vectorization, the GIL, multiprocessing vs. multithreading,
  the pickling workaround (cited to Ascher, Ravenscroft & Martelli 2005) — none of this is original to the
  author, all standard Python/CS practice.
- **Author's own contribution**: the specific `mpPandasObj`/`mpJobList` engine design and the closed-form
  triangular-partition derivation — the author's own reusable tooling, used throughout the book's other
  chapters, now finally explained; a practical engineering contribution, not a financial-methodology claim.

### Open questions requiring future validation

- **Q20.1**: If/when this project computes SADF-style features (or any other O(N-squared)-or-worse feature)
  at full corpus scale, does this chapter's triangular-partition + `mpPandasObj` pattern actually deliver
  tractable runtimes on this project's own available hardware? Open, entirely conditional on Q17.2's
  features being adopted in the first place — not an active question now.

### Research opportunities identified (not implemented)

- **Phase 3 (conditional, deferred until a measured bottleneck exists)**: if SADF-style or other
  computationally expensive features are adopted, implement the triangular-partition scheme and
  `mpPandasObj`-style engine from this chapter rather than a naive single-threaded implementation — directly
  resolves Q17.2/Q20.1 when and if that need actually arises. Not a near-term action item, per RESEARCH_RULES.md
  §0.13's discipline against premature complexity.


---

## Chapter 21 — Brute Force and Quantum Computers

### Core ideas

1. **The chapter's central worked example**: a dynamic (multi-horizon) portfolio-trajectory optimization
   problem, deliberately constructed to be non-convex and analytically intractable — returns that are
   time-varying (not identically distributed across horizons), non-continuous transaction cost functions,
   and a non-convex Sharpe-ratio objective. Because none of the three properties standard convex optimizers
   require actually hold, the chapter reformulates the problem as a discrete, combinatorial one (via
   "pigeonhole partitions" — enumerating all integer ways to allocate K units of capital across N assets,
   with signed weight permutations) and solves it by brute-force evaluation of every feasible trading
   trajectory.
2. **The explicit link to computational complexity theory and quantum computing**: this brute-force search
   is structurally similar to the traveling salesman problem (NP-hard), and "digital computers are
   inadequate for this sort of NP-complete or NP-hard problem" at any realistic scale — but quantum
   computers, via qubits' linear superposition property, can in principle evaluate all feasible solutions
   simultaneously rather than sequentially. The chapter is explicit that this is the *foundation*, not the
   full solution: it references Rosenberg et al. (2016) — a paper the author himself co-authored — which
   actually solved this exact optimal-trading-trajectory problem using a real quantum annealer.
3. **A worked numerical comparison, static vs. dynamic optimization**: the chapter provides working code
   for both a conventional "local optima at each horizon" (static) solution and the full globally-optimal
   dynamic trajectory (found by brute force over all feasible trajectories), with an explicit exercise
   (21.5) asking the reader to reason about when these two would coincide, and whether that explains why
   naive/equal-weighted portfolios have been empirically shown to beat Markowitz-style local optimization
   (a direct callback to Chapter 16's own already-cited De Miguel et al. 2009 finding).
4. **A stated, explicit acknowledgment of the approach's own core limitation**: "the price we pay for this
   generality is that calculating the solution is extremely computationally intensive" — this method
   trades analytical tractability for brute-force cost, and is explicitly framed as viable at meaningful
   scale only with quantum (not classical) hardware.

### Assumptions

- The entire chapter's motivating problem assumes a multi-asset (N > 1), multi-horizon (H > 1) portfolio
  allocation setting — the same structural precondition already flagged for Chapter 16's HRP material.
  This project's single-instrument scope means the core worked example has no direct target to apply to.
- Quantum annealing's practical availability and maturity (as of the book's 2018 publication, referencing a
  2016 paper) is a real, time-sensitive constraint — this is emerging-technology content, not a mature or
  broadly accessible tool.

### Supporting evidence

- The chapter includes complete, runnable Python code for the entire pipeline (partition generation,
  trajectory evaluation, both static and dynamic solutions) — reproducible engineering, consistent with the
  book's style throughout Part 5.
- No financial dataset (real or synthetic-and-validated) is used to demonstrate actual investment
  performance improvement from this method within the chapter itself — the numerical example (Section 21.6)
  demonstrates the *mechanics* of the two approaches on randomly generated parameters, not a claim about
  real-market outperformance.
- The quantum-computing application is grounded in a real, peer-reviewed, co-authored publication (Rosenberg
  et al. 2016, IEEE Journal of Selected Topics in Signal Processing) — a genuine, externally verifiable
  claim that this approach was actually implemented on real quantum hardware, not merely theorized.

### Limitations

- **This chapter has no direct applicability to this project's current scope**, for the same structural
  reason as Chapter 16 (HRP): the underlying problem is inherently multi-asset/multi-horizon portfolio
  allocation, and this project is single-instrument. This is a clean instance of the "structural mismatch"
  category (alongside Ch.10 and Ch.16), not a tension or a convergence.
- Quantum computing access itself is a genuine, practical barrier — even if this project ever needed a
  combinatorial optimization of this kind, quantum annealer access is a specialized resource with no
  indication this project has or needs it.
- The chapter does not address whether a similar brute-force/discretization approach could be applied
  usefully to a *single-instrument* problem (e.g., discretizing a single mechanism's parameter space) —
  its own framing and worked example are entirely portfolio-construction-specific.

### How this relates to project objectives

- **No near-term relevance.** This project's single-instrument, pre-Phase-9 scope has no current use for
  multi-asset trajectory optimization, brute-force combinatorial search, or quantum computing. Consistent
  with Chapter 16's own structural mismatch, this is correct, well-evidenced content operating one level of
  abstraction above (and orthogonal to) this project's current research questions.
- **A minor, general-purpose takeaway worth retaining**: the chapter's broader point — that some financial
  problems are legitimately non-convex and analytically intractable, and that discretizing/brute-forcing a
  problem is a valid alternative to (incorrectly) forcing a convex approximation — is a reasonable general
  principle, but this project has not yet encountered (and may never encounter) a decision problem of this
  specific character (the market-determined-stop-and-fixed-affordability workflow in RESEARCH_RULES.md §0.1 is
  already a simple, discrete accept/reject rule, not a combinatorial optimization needing this machinery).

### Comparison with previously read chapters

- **Directly extends Chapter 16's discussion**: both chapters address portfolio-construction problems where
  standard convex optimization fails, but for different underlying reasons (Ch.16: covariance-matrix
  inversion instability; Ch.21: non-convexity/non-continuity/discretization needs) — complementary
  perspectives on the same broad theme (robust alternatives to fragile convex optimization), not competing
  approaches.
  **Directly reuses Chapter 20's multiprocessing/vectorization material**, explicitly invoked in Exercise
  21.4 ("How many could be parallelized, using the techniques from Chapter 20?") — continuing Part 5's
  internal cross-referencing.
- **A second consecutive Part-5 chapter with essentially no direct financial-methodology content of its
  own** relative to this project's current needs — Chapters 20 and 21 together form a coherent
  "infrastructure and intractable-problem-solving" pair, both correctly scoped as conditional/future
  resources rather than near-term research material.
- **No new tension found; this is the third instance of the "structural mismatch" category** (after Ch.10's
  continuous sizing and Ch.16's HRP) — correct, well-evidenced content that is simply not applicable at this
  project's current single-instrument, pre-portfolio-construction stage. Tensions #1 and #3 remain the only
  two genuine tensions in the book after 21 of 22 chapters.

### Established methodology vs. opinion vs. author's own contribution

- **Established, cited to external sources**: NP-hardness and the traveling salesman problem (Woeginger
  2003), quantum computing fundamentals (Williams 2010), the integer-partition combinatorics connection to
  Hardy-Ramanujan-Rademacher (Johansson 2012).
- **Author's own contribution, self-cited**: the specific reformulation of the dynamic trading-trajectory
  problem as a combinatorial/integer-optimization problem amenable to quantum annealing, and its real-world
  implementation (Rosenberg et al. 2016, co-authored by the book's author) — a genuine, verifiable
  applied-research contribution, not merely a theoretical proposal.

### Open questions requiring future validation

- **Q21.1**: Would this project ever have a genuinely non-convex, analytically intractable decision problem
  (as opposed to the current simple, discrete accept/reject risk-sizing rule) that would benefit from a
  brute-force/quantum-computing-style reformulation? Open, currently speculative — no such problem has
  arisen in this project's design so far, and none is anticipated under its current single-instrument scope.

### Research opportunities identified (not implemented)

- **None identified as currently relevant.** This chapter's content is logged for completeness per the
  Phase 1 mandate but is not tied to any near-term or even clearly foreseeable Phase 2-12 task at this
  project's current scope. Should this project ever expand to multi-instrument or multi-strategy portfolio
  construction with genuinely non-convex constraints, this chapter (alongside Chapter 16) would become a
  relevant reference point — logged as a very-long-horizon possibility only.


---

## Chapter 22 — High-Performance Computational Intelligence and Forecasting Technologies (guest chapter, Kesheng Wu and Horst D. Simon, Lawrence Berkeley National Laboratory) — closes AFML

### Core ideas

1. **Institutional motivation and scope**: this chapter introduces the CIFT (Computational Intelligence and
   Forecasting Technologies) project at LBNL, whose original motivation was the ~5-month regulatory delay in
   investigating the May 2010 Flash Crash, publicly attributed to the ~20-terabyte data volume involved. The
   chapter's implicit thesis: this delay was a *tooling* problem, not a fundamentally hard data-volume
   problem, since HPC systems routinely process hundreds of terabytes in minutes.
2. **HPC vs. cloud computing, compared on several axes directly relevant to time-sensitive financial
   analysis**: HPC systems use concentrated (not distributed) storage and avoid the cloud's virtualization
   overhead — the chapter cites a real benchmark (PARATEC) running 53× slower on commercial cloud than on
   HPC hardware, with the gap widening as core count increases (virtualized networking essentially fails to
   scale). HPC is also argued, with citations to multiple independent studies, to be persistently cheaper
   (roughly 2-7×) for sustained, complex analytical workloads, though this is explicitly caveated as
   dependent on the specific workload profile.
3. **Two specific HPC software tools presented as directly relevant to financial time-series work**: HDF5
   (a hierarchical, multi-dimensional array storage format with efficient compression, shown to produce a
   21-fold data-access speedup over ASCII text files on real S&P 500 trading data) and in-situ/in-transit
   processing (ADIOS, discarding irrelevant data before it ever reaches slow disk storage, useful for
   streaming applications).
4. **A directly financially relevant use case: VPIN computed at HPC scale**, explicitly building on the same
   VPIN theory already covered in this project's own Chapter 18/19 notes (Easley, López de Prado & O'Hara
   2011, cited again here). Two concrete, quantified findings: (a) a 720-fold speedup in VPIN computation via
   algorithmic and I/O improvements alone (before any parallelization benefit), applied to 67 months of
   trades across the 100 most frequently traded futures contracts; (b) **a specific, reported parameter set
   that reduced VPIN's false-positive rate across those 100 contracts from 20% to 7%** — median (not
   closing) price for volume bars, 200 buckets/day, 30 bars/bucket, a 1-day support window, 0.1-day event
   duration, bulk volume classification via a Student-t distribution with ν=0.1, and a 0.99 VPIN-CDF
   threshold — explicitly stated as *not* the result of individual per-contract fitting, i.e., a single
   parameter set applied uniformly across a large, heterogeneous universe of futures contracts.
5. **A genuinely useful validation technique demonstrated in the same VPIN work**: checking whether VPIN's
   detected events are "intrinsic" (real) rather than an artifact of an arbitrarily chosen threshold, by
   testing whether the *number* of detected events is roughly threshold-insensitive — if events were random
   noise, tightening the CDF threshold from 0.9 to 0.99 should cut detected events by roughly 10×; the
   chapter reports this did *not* happen, taken as evidence the detected events reflect genuine underlying
   structure, not threshold artifacts. This is a concrete, reusable robustness-check pattern, not specific to
   VPIN.
6. **A directly relevant Flash Crash illustration**: Figure 22.7 plots Apple's May 6, 2010 price alongside
   VPIN and HHI-of-fragmentation values computed every 5 minutes during market hours — a real, applied
   demonstration of exactly the kind of "early warning indicator" this project's own Chapter 18/19 notes
   already flagged as a candidate re-scoping opportunity for the archived v14.0 cycle's adverse-selection
   findings (Q18.3/Q19.3).
7. **A non-uniform Fast Fourier Transform (FFT) application to natural gas futures**, revealing a
   precisely-defined, order-of-magnitude-stronger signal at the once-per-minute frequency, interpreted as
   direct evidence of TWAP-execution-algorithm activity — a real-market confirmation of exactly the TWAP-
   detection concept already covered in this project's own Chapter 19 notes (§19.6.3), now demonstrated with
   an actual signal-processing technique and real data rather than only described conceptually.
8. **Two use cases with no financial relevance** (supernova detection via automated image classification;
   fusion-plasma "blob" tracking at KSTAR) and one only tangentially relevant (intraday peak electricity
   usage prediction, notable mainly for a general methodological point: gradient tree boosting, using lagged
   features, produced compounding prediction errors over a multi-month forecast horizon, motivating a
   simpler "white-box" alternative (LTAP, a piecewise-linear temperature-based model) that avoided this
   failure mode by construction — a concrete, real-world illustration of RESEARCH_RULES.md §0.13's "prefer the
   simpler model unless complexity earns its keep" principle, arising completely outside finance).

### Assumptions

- The chapter's cost/performance comparisons between HPC and cloud computing are workload-dependent and
  explicitly time-bound (circa 2010-2017 benchmarks and cost studies) — this project should not assume these
  specific figures remain accurate for current cloud offerings without independent verification, though the
  general principle (dedicated infrastructure can outperform virtualized cloud infrastructure for
  sustained, latency-sensitive workloads) is a reasonable, general takeaway.
- The VPIN false-positive-rate improvement (20%→7%) is reported as achieved via a single, non-per-contract-
  fit parameter set across 100 futures contracts — a meaningfully strong claim of generalization, though it
  is worth noting this project cannot independently verify these figures without access to the same
  underlying study (Wu et al. 2013, cited but not reproduced in the chapter).

### Supporting evidence

- Every major performance claim in this chapter (21-fold HDF5 speedup, 720-fold VPIN speedup, the 53×
  PARATEC slowdown, the 20%→7% false-positive reduction) is a concrete, quantified, real-data result,
  reported by the chapter's own authors as their own applied research — a genuinely strong evidentiary
  standard for the engineering claims specifically, consistent with this being a guest chapter by working
  computational scientists reporting their own lab's results, not a synthesis of others' work.
- The Flash Crash VPIN/HHI illustration (Figure 22.7) and the natural-gas TWAP/FFT finding are both
  real-market applications, not synthetic demonstrations — continuing Part 4/5's partial return to
  real-data evidentiary standards.

### Limitations

- This chapter is institutional/infrastructure-focused, written by guest authors from a national laboratory,
  not primarily a financial-methodology chapter — most of its content (HPC hardware/software architecture,
  supernova detection, fusion plasma) has no bearing on this project's research questions.
- The VPIN parameter-tuning result, while a genuinely interesting real-world data point, is not something
  this project can independently verify or directly reuse without either the original paper (Wu et al. 2013)
  or its own replication effort — it should be treated as a useful reference point/prior, not an adopted
  default, consistent with RESEARCH_RULES.md §0.12's evidence hierarchy (this project's own testing outranks a cited
  external result).
- No content in this chapter addresses MNQ specifically, or any instrument this project's corpus covers
  directly — the VPIN/futures work described uses "the 100 most frequently traded futures contracts,"
  MNQ's presence or absence among them is not stated.

### How this relates to project objectives

- **The VPIN false-positive-rate parameter set (item 4) is a concrete, citable prior worth checking against
  if/when this project ever independently tests VPIN on MNQ** (already logged as Q18.3/Q19.3) — not to be
  adopted uncritically, but a useful starting point/comparison for parameter choices (median vs. closing
  price for volume bars, bucket/bar counts, threshold values) if this project's own VPIN implementation is
  ever built.
- **The "intrinsic event" robustness check (item 5) is a directly reusable, general-purpose validation
  pattern** for this project's own Phase 5+ work: testing whether a detected signal's *frequency* is robust
  to reasonable threshold perturbations is a cheap, concrete way to distinguish genuine structure from
  threshold-artifact noise, applicable to any threshold-based feature this project ever builds (entropy
  thresholds, SADF thresholds, VPIN thresholds, etc.) — a candidate addition to RESEARCH_RULES.md's overfitting-bias
  checklist toolkit, not previously encountered in this specific form.
- **The non-uniform FFT-based TWAP-detection result (item 7) independently corroborates, with real data,
  Chapter 19's conceptual TWAP-detection discussion** — a genuine, if secondary, confirmation that this
  category of signature is real and detectable, not merely theorized.
- **No near-term engineering relevance**: consistent with Chapter 20/21, this project's own RESEARCH_RULES.md
  §0.11 stance (Python by default, revisit performance only with a measured bottleneck) means the specific
  HPC infrastructure (HDF5, MPI, ADIOS, dedicated clusters) described here is not something to adopt
  preemptively — it remains a reference point for if/when this project's own compute needs (most plausibly
  SADF-style features, per Ch.17/20) genuinely outgrow a standard Python/pandas workflow.

### Comparison with previously read chapters

- **Directly reuses and extends the VPIN theory from Chapters 18 and 19**, this time with a real,
  large-scale, cross-contract empirical application and specific tuned parameters — the third consecutive
  chapter (18, 19, 22) building on the same Easley/López de Prado/O'Hara VPIN research line, reinforcing its
  status as one of the most-referenced, most cross-validated concepts in the entire corpus.
- **Directly reuses the HHI-of-fragmentation concept**, previously encountered in Chapter 14's return-
  concentration metrics (a different HHI application there — concentration of trade returns, vs. market
  fragmentation here) — the same underlying mathematical tool (Herfindahl-Hirschman Index) applied to a
  third distinct financial use case across the book, worth noting as a versatile, recurring piece of
  machinery.
- **A guest chapter with a different authorial voice and evidentiary style than the rest of the book**:
  written by computational scientists rather than the book's primary author, with a stronger emphasis on
  engineering benchmarks and less on statistical/financial-theory derivation — appropriately read as a
  practical case study/capstone rather than core methodology, consistent with its placement as the book's
  final chapter.
- **No new tension found.** This chapter is consistent with and reinforces existing material (VPIN, HHI,
  TWAP detection) without introducing new conflicts. Tensions #1 and #3 remain the book's only two
  outstanding items, now confirmed unresolved across the entirety of AFML's 22 chapters.

### Established methodology vs. opinion vs. author's own contribution

- **Established, cited to external sources**: MPI (Gropp, Lusk & Skjellum 1999), HDF5 (Folk et al. 2011),
  the Google File System (Ghemawat, Gobioff & Leung 2003), general HPC-vs-cloud cost comparisons (multiple
  independent studies cited: Yelick et al. 2011, Holzman et al. 2017, a 2016 National Academies study).
- **Guest authors' own contribution, directly reported as their own applied research**: the CIFT project's
  specific speedup results (HDF5's 21-fold and VPIN's 720-fold), the tuned VPIN parameter set and its
  20%→7% false-positive improvement, the intrinsic-event robustness check, the non-uniform FFT TWAP finding,
  and the LTAP electricity-usage baseline model — all explicitly "our work" throughout the chapter, a
  genuinely applied, non-self-cited-from-the-book's-primary-author contribution (this is the one chapter in
  AFML not primarily authored by López de Prado).

### Open questions requiring future validation

- **Q22.1**: If this project ever independently implements and tests VPIN on MNQ (per Q18.3/Q19.3), should
  the specific parameter set reported here (median-price volume bars, 200 buckets/day, 30 bars/bucket,
  Student-t bulk classification with ν=0.1, 0.99 CDF threshold) be used as a starting reference point, given
  it was reportedly tuned across 100 diverse futures contracts without per-contract fitting? Open, directly
  extends the already-logged VPIN questions.
- **Q22.2**: Would the "intrinsic event" robustness check (does detected-event frequency stay stable under
  threshold perturbation) be a useful, generalizable addition to this project's own Phase 5+ overfitting-bias
  checklist, applicable beyond VPIN to any threshold-based feature? Open, low-cost methodological candidate.

### Research opportunities identified (not implemented)

- **Phase 4/5 (if VPIN is independently tested on MNQ)**: use this chapter's reported parameter set as a
  starting reference point for VPIN calibration (Q22.1), while still independently validating rather than
  adopting it uncritically, per RESEARCH_RULES.md §0.12's evidence hierarchy.
- **Phase 5+ methodology**: adopt the "intrinsic event" threshold-robustness check as a general-purpose
  overfitting/artifact diagnostic for any threshold-based feature this project builds (Q22.2) — a
  lightweight, reusable addition to the existing named-bias checklist.
- **No near-term HPC infrastructure action items** — consistent with Chapters 20/21, this remains a
  reference resource conditional on a measured future bottleneck, not a current task.

---

## AFML (Advances in Financial Machine Learning) — full-book synthesis

**All 22 chapters of AFML are now complete.** This closes the first book in the approved v15.0 Phase 1
reading order (AFML → MLAM → Halls-Moore → Algo Trading Cheat Codes → Entry and Exit), selected specifically
because its methodology (López de Prado) sits at rank 4 of RESEARCH_RULES.md's source-authority hierarchy — directly
below this project's own evidence and general statistical/quantitative-research principles, but above
system-engineering references and strategy/idea books. What follows is a synthesis across the whole book,
distinct from and building on the four part-level interim syntheses already written (Part 1 after Ch.5,
Part 2 after Ch.9, Part 3 after Ch.16, Part 4 after Ch.19).

### The book's overall shape, in one paragraph

AFML is not a loose collection of 22 independent topics — it is a single, deliberately engineered pipeline.
Part 1 (Data Analysis, Ch.2-5) builds the foundational, non-IID-aware primitives (bar construction,
labeling, sample weighting/uniqueness, fractional differentiation). Part 2 (Modelling, Ch.6-9) shows how to
fit and validate a model correctly *given* those primitives (ensembles, purged CV, feature importance,
hyperparameter tuning) — every single Part 2 chapter consumes Chapter 4's concurrency/uniqueness machinery
directly. Part 3 (Backtesting, Ch.10-16) addresses how to size, evaluate, and avoid overfitting a strategy
built on that foundation (bet sizing, three genuinely complementary anti-overfitting tools — PBO/CPCV/
synthetic-data OTR — three explicit "Laws of Backtesting," strategy-risk fragility analysis, and portfolio
construction). Part 4 (Useful Financial Features, Ch.17-19) supplies domain-specific feature-construction
techniques (structural breaks, entropy, microstructure) that plug back into the Part 1-3 machinery. Part 5
(HPC Recipes, Ch.20-22) is the only part with no financial-methodology content of its own — pure engineering
infrastructure, correctly scoped by RESEARCH_RULES.md as conditional on a measured future bottleneck, not immediate
research material.

### The book's own explicit throughlines, confirmed across all 22 chapters

1. **Chapter 4's concurrency/uniqueness machinery is the single most-reused piece of infrastructure in the
   entire book** — consumed directly by Ch.6 (bagging), Ch.7 (purged CV, the *identical* overlap definition),
   Ch.8 (MDA), Ch.9 (hyperparameter search), and Ch.10 (bet sizing) — five distinct downstream uses,
   confirming Part 1 is genuinely prerequisite infrastructure, not one option among several.
2. **Three distinct, complementary anti-overfitting tools**, not overlapping alternatives: PBO/CSCV (Ch.11,
   detects selection bias across many candidate strategies), CPCV (Ch.12, reduces estimation variance for
   one candidate strategy via a path distribution), and synthetic-data OTR derivation (Ch.13, avoids one
   specific overfitting source — exit-threshold calibration — at the root by never historically backtesting
   that decision). All three ultimately feed into DSR (Ch.14), which requires knowing both the number and
   variance of trials attempted — the precise mathematical reason RESEARCH_RULES.md's variant-budget discipline is
   not just prudent but load-bearing.
3. **Three explicit, self-titled "Laws of Backtesting"** stated across three separate chapters (Ch.8: "backtesting
   is not a research tool, feature importance is"; Ch.11: "researching under the influence of a backtest is
   like drinking and driving"; Ch.14: "every backtest result must be reported with all trials involved") —
   a deliberate, escalating argument the author built across the book, not three unrelated aphorisms.
4. **Exactly two genuine tensions with RESEARCH_RULES.md's existing design survived all 22 chapters, never resolved
   by the source material itself**:
   - **Tension #1** (Ch.2, reinforced by Ch.5, Ch.18, and Ch.19): AFML's evidence-backed critique of time
     bars (this project's OHLCV default) in favor of volume/dollar/information-driven bars — logged, not
     acted on, pending a bounded empirical test using the MBO corpus.
   - **Tension #3** (Ch.11): AFML's explicit skepticism of single-security strategies ("likely a false
     discovery") vs. this project's MNQ-only scope — flagged as higher-priority than Tension #1 since it
     bears on Phase 9-10 validation design, still requiring an explicit, reasoned resolution (cross-regime
     diversity as a substitute robustness axis, or an honestly-reported scope limitation) before backtesting
     begins.
5. **A recurring "structural mismatch" category, distinct from both tensions and convergences**: material
   that is correct and well-evidenced but requires a capital/scope regime this project doesn't currently
   have — continuous position sizing (Ch.10), multi-asset portfolio construction (Ch.16, Ch.21). Neither
   wrong nor actionable now; both logged as far-future candidates only.
6. **A genuine, concrete continuity point with this project's own pre-Phase-1 history**: Kyle's Lambda and
   VPIN (Ch.18, 19, 22) are not abstract book concepts — they are tools the archived v14.0 MBO-microstructure
   cycle already built, tested, and relied on. This is the first and only point in Phase 1 where a book
   chapter's content has directly intersected with this project's own prior empirical work, not just its
   theoretical framework, and it opens a genuine, source-grounded re-scoping opportunity (Q18.3/Q19.3/Q22.1)
   for revisiting that cycle's decisive adverse-selection finding under the new, open execution-method regime.

### What AFML validates in RESEARCH_RULES.md vs. what it refines

**Validates without requiring change** (independently corroborated, not previously derived from AFML):
"name the loser" (Ch.1), the triple-barrier exit structure (Ch.3), purged/embargoed CV (Ch.7), the deflated
Sharpe ratio/PBO citation (Ch.11, Ch.14), the general "effective, not raw, sample size" principle (Ch.4).

**Refines with new, previously-missing specificity** (candidate RESEARCH_RULES.md refinements, not yet applied,
logged cumulatively in `PHASE1_KNOWLEDGE_MAP.md` items #1-60 pending the full cross-book Phase 1 synthesis):
a concrete effective-sample-size *method* (Ch.4's concurrency/uniqueness machinery) where RESEARCH_RULES.md
previously only stated the principle; a k→T leakage-plateau diagnostic for purged CV (Ch.7); a
statistical (not just qualitative) overfitting check via PCA-ranking agreement (Ch.8); the precise
mechanism behind the "selectivity" gate via F1-under-class-imbalance (Ch.9); a fully specified DSR
computation with explicit tracking requirements (Ch.14); `binHR`, arguably the single most directly
actionable new tool in the entire book, connecting RESEARCH_RULES.md's own $400/3%-affordability arithmetic to a
concrete precision-viability screen for any candidate mechanism (Ch.15); concrete tools for empirically
mapping this project's multi-regime corpus (Ch.17); and several new candidate hypotheses and mechanisms
for Phase 4/5 (entropy-conditioned momentum/mean-reversion, maximum-entropy/black-swan, regime-transition-
slow-trader, four predatory-algorithm archetypes) — none yet tested, all logged as candidates per RESEARCH_RULES.md's
"theory before statistics" discipline.

### What remains explicitly deferred to the end-of-Phase-1 synthesis

Per the owner's own instruction, no RESEARCH_RULES.md changes have been made based on any single book's findings —
AFML's full candidate-refinement list (60 items in `PHASE1_KNOWLEDGE_MAP.md`) is preserved for cumulative
evaluation only once all five books are read, alongside whatever MLAM, Halls-Moore, and the two Kevin Dave
books contribute. This AFML-level synthesis is a checkpoint, not a decision point.
