# Phase 1 — Reading Progress: Algorithmic Trading & DMA (Barry Johnson, 2010)

Tracks progress through the newly-added sixth corpus book, following the same discipline as the original
five-book v15.0 Phase 1 read: cover to cover, no skipping, notes taken before any mechanism/hypothesis
discussion. **Extraction method**: `pypdf` full-text extraction to a scratchpad `.txt` file with
`===PAGE N===` markers (native PDF rendering unavailable in this environment, consistent with the original
Phase 1 convention) — 595 pages, 25,155 extracted lines. Detailed notes, organized by the owner's own
8-question framework (participant / objective / constraint / behavior / winner-loser / persistence /
MNQ-observability / mechanism-vs-pattern), live in `PHASE1_JOHNSON_DMA_NOTES.md`.

**Explicit instruction being followed**: do not extract trading strategies directly from the book, do not
convert every concept into a hypothesis. This is a knowledge-building phase; mechanism/hypothesis discussion
is deferred until reading is genuinely complete.

## Book structure (4 parts, 15 chapters + epilogue + appendices)

| Part | Chapters | Content |
|---|---|---|
| I — Overview of trading and markets | 1–3 | Overview of algo/DMA trading; market microstructure theory; world markets survey |
| II — Algorithmic trading and DMA strategies | 4–7 | Order types; algorithm taxonomy (TWAP/VWAP/POV/IS/etc.); transaction costs; optimal strategy selection |
| III — Implementing trading strategies | 8–11 | Order placement decisions; execution tactics; forecasting/enhancement; infrastructure |
| IV — Advanced trading strategies | 12–15 | Portfolio trading; multi-asset trading; news; data mining/AI |

## Status by chapter

| Ch. | Title | Status |
|---|---|---|
| — | Preface | **Done** |
| 1 | Overview | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md` |
| 2 | Market microstructure | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`, read critically against Harris/Lehalle & Laruelle for genuinely new content only |
| 3 | World markets | **Done** — mostly reference material; one directly relevant fact confirmed (pro-rata matching explicitly named for "listed derivatives exchanges") |
| 4 | Orders | **Done** — most mechanism-dense chapter so far; two findings of direct relevance to this project's own research history (stop-order cascade mechanics vs. Hypothesis M; implied/spread-derived liquidity vs. this project's MBO order-book work) |
| 5 | Algorithm overview | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`, including detailed 8-question analysis of POV's self-reinforcing-impact mechanism (flagged as not-pursuable for MNQ), AIM/PIM's opposing mean-reversion/trend-continuation assumptions, and Market-on-Close's Cushing & Madhavan (2001) citation relevant to the project's already-logged closing-auction candidate |
| 6 | Transaction costs | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`; primarily a quantitative cost-accounting methodology chapter (delay/spread/market-impact/price-trend/timing-risk/opportunity-cost decomposition), no new mechanism candidates, recorded as a methodological toolkit reference |
| 7 | Optimal trading strategies | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`; completes Part II. Methodological (algorithm-selection framework); refines the Ch.5 AIM/PIM note with the "skewed cost distribution" detail; §7.6's 2007-09 crisis case study cross-references and corroborates this project's own regime-aware validation discipline (RESEARCH_RULES.md 0.8) |
| 8 | Order placement | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`. The single most mechanism-relevant chapter of the book so far: sharpens the CME pro-rata question, rejects order-arrival serial correlation as a candidate (full 8-question treatment), retrospectively confirms idea #4's closure, and flags survival-analysis limit-order models (§8.6) as a candidate methodological tool for a future Phase 7 execution-method session |
| 9 | Execution tactics | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`. Layering's queue-priority value is stated to depend explicitly on price/time vs pro-rata matching — a fourth, load-bearing reinforcement of the standing CME/MNQ pro-rata question. Also surfaced a useful concrete data point: single-contract is empirically the single most common E-mini S&P 500 futures trade size (Burghardt 2006/FIA), reassuring context for this project's own $400/1-contract sizing |
| 10 | Enhancing trading strategies | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`. All predictable and unpredictable event categories covered; no new MNQ candidates, several explicitly assessed and rejected (witching days, index rebalancing) or filed as infrastructure corroboration (futures roll) |
| 11 | Infrastructure requirements | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`. Pure engineering/plumbing chapter throughout (OMS/EMS, FIX, latency/capacity, OOP platform design, testing/backtesting, compliance) — no mechanism content; the backtesting section's market-impact caution reinforces this project's own RESEARCH_RULES.md 0.4 execution-honesty discipline. **Part III (Ch.8-11) now entirely complete.** |
| 12 | Portfolios | **Done** — confirmed entirely out of scope for MNQ's single-instrument mandate (RESEARCH_RULES.md 0.12), read in full per "do not skip chapters," no mechanism content |
| 13 | Multi-asset trading | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`. Structurally out of scope throughout; basis-trading/index-arbitrage section recorded as valuable background (not a candidate); "Dependency" subsection's futures-lead-lag note also recorded as background only |
| 14 | News | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`. Corporate-news drift findings (Tetlock et al. 2008, Chan 2002) identified as Post-Earnings-Announcement Drift (PEAD) — already swept by this project's `ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md`, recorded as reinforcing citation not new territory. One index-level finding (Das & Chen 2007, MSH35 sentiment) filed as a fact for later, not actionable (requires an unjustified new data source) |
| 15 | Data mining and artificial intelligence | **Done** — full notes in `PHASE1_JOHNSON_DMA_NOTES.md`. Confirms the mixed/inconsistent AI-forecasting pattern throughout; flags agent-based market simulation (§15.4) as a candidate methodological tool for future Phase 7 execution-method research (same treatment as §8.6's survival-analysis models). **This completes the entire core book (Ch.1-15).** |
| — | Epilogue | **Done** — closing industry commentary, no new mechanism content |
| — | Appendix A — Equity markets | **Done** — pure venue/regulatory-history reference material, no mechanism content, consistent with Ch.3 |
| — | Appendix B — Fixed income markets | **Done** — pure reference material; noted a fixed-income-specific confirmation of the already-logged basis-trading/arbitrage theme (Treasury-vs-CBOT-futures arbitrage), not a candidate |
| — | Appendix C — Foreign exchange markets | **Done** — pure reference material, no mechanism content |
| — | Appendix D — Money markets | **Done** — pure reference material, no mechanism content |
| — | Appendix E — Derivatives markets | **Done** — the most MNQ-relevant appendix: confirms CME/NASDAQ-100/E-mini product history (context only); Table E-5 adds a fifth, still-inconclusive data point to the standing CME pro-rata-matching question (about US options exchanges, not CME's own Globex futures engine); swaps/CDS sections confirm CME's own institutional scope in OTC-derivative infrastructure, background only |
| — | Appendix F — Other markets (depositary receipts, ETFs) | **Done** — pure reference material; ETF arbitrage-to-NAV mechanism is another instance of the already-logged "professionally arbitraged convergence" pattern, not a new candidate. **This is the last numbered appendix.** |
| — | Back matter (Abbreviations, References, Index) | **Reviewed** — confirmed no additional narrative content; not read line-by-line since alphabetized reference/citation lists have no narrative to analyze |

**THE ENTIRE BOOK IS NOW 100% COMPLETE — all 595 pages, cover to cover, no chapters or sections skipped.**
Preface, Chapters 1–15, Epilogue, Appendices A–F, and back matter have all been read at the depth and rigor
established from the first session. This closes the reading phase in its entirety, per the owner's own
explicit, repeated sequencing instruction ("deep study first, synthesis only after"). The required 4-part
deliverable (structured knowledge map, mechanism catalog, research opportunity assessment, ranked candidate
list) is produced separately in `PHASE1_JOHNSON_DMA_KNOWLEDGE_MAP_AND_MECHANISM_CATALOG.md`.
