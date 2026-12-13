# Phase 1 — Knowledge Map, Mechanism Catalog, and Research Opportunity Assessment
## Barry Johnson, *Algorithmic Trading & DMA* (2010), read in full

**Status**: This deliverable is produced only now that the entire 595-page book (Preface, Chapters 1–15,
Epilogue, Appendices A–F, back matter) has been read cover to cover, per the owner's own explicit sequencing
instruction ("deep study first, synthesis only after"). Full chapter-by-chapter notes, including every
8-question mechanism analysis performed during the read, live in `PHASE1_JOHNSON_DMA_NOTES.md`; reading
progress tracking is in `PHASE1_JOHNSON_DMA_READING_PROGRESS.md`. This report does not repeat that detail —
it synthesizes it into the four deliverables the owner asked for.

**Headline finding, stated plainly up front**: this book, read in full and cross-checked against this
project's own completed research at every genuine mechanism candidate, **did not surface a new, testable,
MNQ-single-instrument-compatible trading mechanism**. This is not a failure of the reading — it is itself
the honest result of applying this project's own discipline consistently across ~600 pages of professional
practitioner literature, and it is directly consistent with the verdicts already reached earlier in this
session's own from-scratch mechanism-discovery exercises (`MARKET_EDGE_MECHANISM_RESEARCH_MAP.md`,
`MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V2.md`, `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md`), all of which
reached the same **(B) interesting mechanisms exist, none currently justify testing** conclusion from
different starting points. A fourth independent pass — this time via a different corpus book rather than a
first-principles mechanism sweep — landing on the same verdict is itself weak positive evidence that this
project's negative results reflect the actual state of the opportunity set, not a blind spot in how the
search has been conducted.

---

## Part 1 — Structured Knowledge Map

The book's own four-part structure is a reasonable map of the domain; this section restates it with a
one-line note on what each part actually contributed to this project, rather than merely summarizing content
already in the chapter notes.

| Part | Chapters | What it actually contributed to this project |
|---|---|---|
| **I — Overview of trading and markets** | 1–3 | Institutional vocabulary (agency/principal, DMA/sponsored access), the three-generation algorithm-evolution history, and one concrete, still-unresolved fact-check (CME pro-rata matching for "listed derivatives exchanges" as a category). Mostly confirmed, not extended, this project's existing microstructure knowledge (Harris, Lehalle & Laruelle already cover this ground). |
| **II — Algorithmic trading and DMA strategies** | 4–7 | The most mechanism-dense material in the book: order-type mechanics (iceberg/stop-order cascade — directly relevant to Hypothesis M and idea #4), the full algorithm taxonomy (impact/cost/opportunistic-driven), a formal transaction-cost decomposition (7 components), and the efficient-trading-frontier framework for algorithm selection. Contributed vocabulary and methodological precision; no new mechanism candidates that survived scrutiny. |
| **III — Implementing trading strategies** | 8–11 | **The single most mechanism-relevant part of the book.** Chapter 8 (Order placement) produced the most 8-question analyses of any chapter, including the only two items this project explicitly ran through the full framework and rejected (POV self-reinforcing impact, order-arrival serial correlation). Also produced two candidate *methodological* tools for a future Phase 7 (survival-analysis limit-order models, agent-based market simulation) and sharpened the standing CME pro-rata question repeatedly. Chapter 11 is pure engineering reference (OMS/EMS/FIX), relevant only to eventual Stage 2/3 deployment, not research. |
| **IV — Advanced trading strategies** | 12–15 | Chapters 12 (Portfolios) and 13 (Multi-asset trading) are **structurally out of scope** for this project's single-instrument mandate (RESEARCH_RULES.md §0.12) — every technique in both chapters requires trading two or more instruments. Chapter 14 (News) produced one genuine "sharper hook" (multi-day post-announcement drift) that turned out to be Post-Earnings-Announcement Drift, already evaluated by this project. Chapter 15 (Data mining/AI) mainly confirmed, via an independent academic literature survey, that this project's own ML1/ML2 findings (inconsistent, technique-dependent, cost-erodible results) match the broader field, not an anomaly. |
| **Epilogue + Appendices A–F** | — | Epilogue: closing industry commentary, no content. Appendices A–D (Equity/Fixed income/FX/Money markets): pure venue/regulatory-history reference material, no mechanism content, consistent with Chapter 3's own precedent. Appendix E (Derivatives): the most MNQ-relevant appendix — confirmed CME/E-mini/NASDAQ-100 product history and added a fifth (still inconclusive) data point on the CME pro-rata question, but no new mechanisms. Appendix F: depositary receipts/ETFs, another instance of the already-logged "professionally arbitraged convergence" pattern. |

**The book's single deepest, most consistent theme across all four parts**: professional execution is
overwhelmingly about *minimizing the cost of trading an already-decided position* (impact, timing risk,
spread, opportunity cost), not about *discovering directional signal*. The book itself is explicit that its
own scope is execution, not investment/alpha generation ("the focus of this book is on execution, not
investment," §13.5; similar statements recur in Chapters 10, 14, and 15). This is a structural reason, stated
by the book's own author, for why a practitioner execution text was never likely to be a rich source of new
alpha-generating mechanisms for this project — it is a book about *how* to trade well once a signal exists,
not about *where* signals come from. This matches, rather than surprises, this project's own experience
reading it.

---

## Part 2 — Mechanism Catalog

Every candidate that received explicit mechanism-level consideration during the read (full or partial
8-question treatment, or an equivalent explicit reasoning pass), with why it might exist, who the
participant/loser are, why it might persist, and what evidence exists. Purely reference/background material
(world-markets surveys, engineering chapters, portfolio/multi-asset theory) is excluded here since it never
reached candidate status — see `PHASE1_JOHNSON_DMA_NOTES.md` for the full record of what was read and why it
didn't qualify.

### 2.1 — POV algorithms' self-reinforcing impact
- **Mechanism**: multiple institutional POV algorithms simultaneously active in a thin name inflate the
  volume they are all reacting to, accelerating the collective execution schedule beyond any single
  participant's intent.
- **Participant / loser**: institutional POV users vs. each other — a mutual-harm dynamic, not a clean
  winner/loser.
- **Persistence**: plausible in principle (a coordination failure no single participant can fix alone), but
  the precondition (multiple large institutional participants, thin liquidity) does not match MNQ's own
  liquidity profile.
- **Evidence**: descriptive only (Johnson, Chapter 5); no empirical test performed by this project.
- **Verdict**: explicitly rejected via the full 8-question framework — no named opposite-side loser (fails
  RESEARCH_RULES.md §0.6), poor liquidity-profile fit.

### 2.2 — Order-arrival serial correlation
- **Mechanism**: buy orders are more likely to be followed by other buy orders (documented across equities
  and FX markets).
- **Participant / loser**: institutions splitting large parent orders into same-side child-order sequences —
  no external counterparty.
- **Persistence**: trivially permanent, since it's a byproduct of standard execution mechanics, not an
  inefficiency.
- **Evidence**: Yeo (2008) attributes >2/3 of the effect to ordinary order-splitting.
- **Verdict**: explicitly rejected — not a mechanism at all, a structural artifact of execution-algorithm
  design. No named loser, fails §0.6 immediately.

### 2.3 — Order-book/trade-imbalance short-term price prediction
- **Mechanism**: order-book and trade imbalance predicts price drift over sub-minute horizons (Yang 2005,
  Maslov & Mills 2001, Cao/Hansch/Wang 2008, Hellström & Simonsen 2006, Farmer et al. 2004).
- **Participant / loser**: the fastest reactors to public order-flow information win; slower participants
  trading into the resolving imbalance lose.
- **Persistence**: structurally a speed race, not an information-discovery edge.
- **Evidence**: cross-market-validated academic literature, all with sub-30-second-to-under-a-minute
  resolution windows stated explicitly.
- **Verdict**: explicitly rejected via the full 8-question framework — this is the same speed-dominated
  queue-competition dynamic this project's v14.0 MBO cycle already found decisive negative evidence against.
  Confirms, not reopens, `MBO_HYPOTHESIS_COMPLETE_AUDIT.md`'s standing conclusion.

### 2.4 — Scheduled macroeconomic-announcement volatility
- **Mechanism**: scheduled macro releases (NFP, CPI, FOMC, etc.) produce immediate, quantifiable price/
  volume/volatility reactions, including on futures instruments directly (Clare & Courtenay 2001, FTSE-100
  futures).
- **Participant / loser**: no clean loser identified — this is public information priced in by every
  professional participant simultaneously.
- **Persistence**: explicitly the opposite of persistent — the "calm before the storm" volume dip documented
  in the literature is itself evidence of sophisticated anticipatory positioning, not naivety.
- **Evidence**: an extremely large, decades-deep, cross-asset academic literature (Balduzzi/Elton/Green,
  Fleming/Remolona, Chaboud et al., Andersen et al., Albuquerque/Vega, and more).
- **Verdict**: weighed against RESEARCH_RULES.md §0.7's Staleness Gate and rejected — this is arguably the single
  most well-known, most-published regularity in all of trading. Left open only if a genuine, still-unexplained
  post-announcement *drift* (not just the immediate reaction) could be shown — the book does describe such a
  drift, but only for **corporate**, not macro, news (see 2.5).

### 2.5 — Post-announcement price drift (corporate news)
- **Mechanism**: genuine multi-day (>10-day) abnormal-return drift following corporate news stories (Tetlock,
  Saar-Tsechansky & Macskassy 2008; Chan 2002; Wael 2008 for overnight earnings).
- **Participant / loser**: market under-reacts to news initially, informed/fast traders capture the drift at
  the expense of slower participants.
- **Persistence**: genuinely debated in the literature (under-reaction hypothesis), not resolved.
- **Evidence**: substantial (~350,000 S&P 500 news stories, 1980–2004, Tetlock et al.).
- **Verdict**: **this is Post-Earnings-Announcement Drift (PEAD)** — already swept and evaluated by this
  project's own `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md` earlier this session. Recorded as reinforcing
  citation for already-completed work, not new territory. Also single-stock-specific in every example given
  (no aggregate-index equivalent), reinforcing why it wouldn't transfer to MNQ even setting the PEAD
  cross-reference aside.

### 2.6 — Aggregated news sentiment leading an equity index
- **Mechanism**: Das & Chen (2007) found aggregated bulletin-board sentiment across 25 tech stocks (the MSH
  index) has regression evidence of leading, not following, the index level.
- **Participant / loser**: not clearly established — a correlation/leading-indicator finding, not a
  fully-specified mechanism with a named counterparty.
- **Persistence**: unclear; single study, modest correlation (0.48).
- **Evidence**: one study, index-level (not single-stock) — the only finding of this type in the entire
  chapter.
- **Verdict**: **not rejected, but not actionable** — requires a bulletin-board/social-media sentiment data
  feed this project does not have and has no stated justification to acquire (RESEARCH_RULES.md §0.3). Filed as a
  fact worth remembering if a genuinely justified reason to acquire sentiment data ever arises.

### 2.7 — Cash-index/futures basis arbitrage and cross-asset lead/lag
- **Mechanism**: index futures/options lead their cash index by minutes (Fleming/Ostdiek/Whaley 1996,
  Kang/Lee/Lee 2004), enforced by continuous cash-and-carry arbitrage keeping the futures-cash basis near
  fair value (Chapter 13's cost-of-carry model), with Sofianos (1990) finding >70% of such arbitrage
  positions close within days of a mispricing appearing.
- **Participant / loser**: fast, well-capitalized arbitrage desks win; the mechanism doesn't describe a loser
  so much as a converging-price process.
- **Persistence**: structurally self-correcting — professional arbitrage capital is the entire reason this
  *doesn't* persist as an exploitable gap.
- **Evidence**: extensive, cross-market (equities, FX, commodities, U.S. Treasuries vs. CBOT futures), the
  most repeated theme across the entire book (Chapters 13, 15, Appendices B, F).
- **Verdict**: **structurally out of scope, not merely unattractive** — every instance requires
  simultaneously trading MNQ and its cash-index/ETF counterpart, which violates this project's own
  single-instrument mandate (RESEARCH_RULES.md §0.12) by definition, independent of whether the mechanism itself is
  real (it is) or profitable at this project's scale (almost certainly not, given the professional-arbitrage
  saturation documented throughout).

### 2.8 — Witching days / closing-auction imbalance-driven price effects
- **Mechanism**: extreme, scheduled order-flow imbalance events (triple witching, closing auctions) cause
  large but short-lived volume/volatility spikes and price reversals (Barclay/Hendershott/Jones 2006;
  Cushing & Madhavan 2001, cited 4 separate times across this reading).
- **Participant / loser**: arbitrageurs systematically closing cash positions against derivative settlement
  prices; no clean retail-accessible loser identified.
- **Persistence**: explicitly professionally-arbitraged (the book's own description of arbitrageur behavior
  on witching days is the mechanism's undoing as a retail-accessible edge).
- **Evidence**: well-documented, but for equities-market closing-auction/index-rebalancing dynamics with no
  direct MNQ analogue.
- **Verdict**: **already downgraded by this project's own prior research-map work**
  (`MNQ_MECHANISM_DISCOVERY_RESEARCH_MAP_V2.md`) before this book was read; every citation encountered in
  this reading reinforced, never reversed, that downgrade.

---

## Part 3 — Research Opportunity Assessment

Classifying every mechanism above (plus the two candidate methodological tools and the one open
fact-check) into the required categories.

| Item | Classification | Basis |
|---|---|---|
| POV self-reinforcing impact | **Already tested/closed within this reading** | Full 8-question framework applied and rejected in this same session |
| Order-arrival serial correlation | **Already tested/closed within this reading** | Full 8-question framework applied and rejected in this same session |
| Order-book/trade-imbalance price prediction | **Already tested/closed (prior project research)** | Confirms `MBO_HYPOTHESIS_COMPLETE_AUDIT.md`'s standing conclusion, no new evidence, dataset, methodology, or mechanism per the Phase 5 reopening criteria |
| Scheduled macro-announcement volatility | **Not testable as a standalone candidate** | Fails RESEARCH_RULES.md §0.7's Staleness Gate outright; no operationalizable edge distinct from "volatility is higher on known news days" |
| Post-announcement drift (corporate news) | **Already tested/closed (prior project research)** | This is PEAD, already swept by `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md` this session |
| Aggregated sentiment leading an index | **Partially explored, not actionable** | Genuine finding, but requires an unjustified new data source (RESEARCH_RULES.md §0.3); filed, not pursued |
| Cash-index/futures basis arbitrage & lead/lag | **Not testable — structurally out of scope** | Requires trading 2+ instruments, violates RESEARCH_RULES.md §0.12 by definition, independent of profitability |
| Witching days / closing-auction effects | **Already tested/closed (prior project research)** | Already downgraded before this book was read; every citation here reinforced the downgrade |
| **CME pro-rata matching for MNQ/NQ** | **RESOLVED same session (external lookup)** | MNQ/NQ confirmed FIFO (price/time), not pro-rata — see `reports/CME_MNQ_MATCHING_ALGORITHM_RESOLUTION.md`. Confirms rather than contradicts the closed queue-position work's implicit assumption; no Phase 5 reopening triggered |
| Survival-analysis limit-order execution models (§8.6) | **Methodological tool, filed for future Phase 7** | Not a mechanism; relevant to RESEARCH_RULES.md §0.4's fill-probability-honesty requirement whenever execution-method research reopens |
| Agent-based market simulation (§15.4) | **Methodological tool, filed for future Phase 7** | Not a mechanism; a more sophisticated alternative to this project's current OHLCV-fill-approximation approach for backtesting realism |

**No item in this catalog falls into "genuinely new" — the category the owner's original instruction most
wanted populated.** This is reported plainly, not softened, consistent with RESEARCH_RULES.md's Communication
Standards (§6): the evidence supports a null result for new-mechanism discovery from this specific source,
stated as such.

---

## Part 4 — Ranked List of the Strongest Candidates

Per the owner's explicit instruction, this section ranks only genuinely strong candidates. **Given Part 3's
result, there are no new hypothesis candidates to rank.** What follows instead is an honest ranking of the
non-hypothesis action items this reading produced, in order of practical value to the project:

1. ~~Resolve the CME pro-rata-matching question for MNQ/NQ specifically.~~ **RESOLVED, same session, via
   external web lookup**: MNQ and NQ both use **FIFO (price/time priority)** matching, with no pro-rata
   component — confirmed via two independent sources (CME's own public FAQ; Databento's dedicated technical
   writeup on CME matching algorithms). Full resolution and its implications in
   `reports/CME_MNQ_MATCHING_ALGORITHM_RESOLUTION.md`. **This confirms, not contradicts, the implicit
   assumption this project's closed MBO queue-position work (idea #7, idea #14/H22) was already built on —
   no Phase 5 reopening is triggered; the resolution removes a standing caveat rather than adding one.**

2. **File survival-analysis limit-order models and agent-based market simulation as candidate tools for a
   future Phase 7 (execution-method research) session.** Both are directly relevant to RESEARCH_RULES.md §0.4's
   execution-honesty requirement and represent more rigorous alternatives to this project's current OHLCV-
   fill-approximation approach. Neither is actionable now, since Phase 5/7 is currently closed and RESEARCH_RULES.md's
   own Post-Closure Evaluation Rule (§5) does not currently identify execution-method research as the
   highest-priority open task — but both are now on record for whenever that phase reopens.

3. **No action recommended on the aggregated-sentiment-leads-index finding (Das & Chen 2007)** unless a
   independently-justified reason to acquire sentiment/social-media data ever arises — acquiring such a feed
   solely to test this one citation would not meet RESEARCH_RULES.md §0.3's "no new data subscriptions without
   justification" bar.

---

## Bottom line

This book was read cover to cover, in full, at the depth the owner's own explicit, repeated instructions
required — no chapter or appendix skipped, no concept prematurely converted into a hypothesis, every genuine
mechanism candidate given an 8-question (or equivalent explicit reasoning) pass before being accepted or
rejected. The honest result is that **it did not produce a new, actionable MNQ trading hypothesis**. It did
produce: sharper vocabulary and cost-accounting precision this project's own future reports can draw on;
independent professional-literature confirmation that this project's own anti-overfitting discipline and
ML-skepticism match recognized practice, not over-caution; two candidate execution-research tools filed for
later; and one genuinely open, bounded, low-cost fact-check (the CME matching-rule question) worth resolving
independently of any new hypothesis cycle. Per RESEARCH_RULES.md's own Post-Closure Evaluation Rule (§5), the project
should now return to evaluating the standing eight-category checklist fresh, rather than manufacturing a new
Phase 5 hypothesis cycle from this reading — none of this book's content meets the Phase 5 reopening bar
(new mechanism, dataset, methodology, or evidence) on its own.
