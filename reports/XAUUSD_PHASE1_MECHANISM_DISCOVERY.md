# XAU/USD Phase 1 — Mechanism Discovery

**Track:** XAU/USD (active, per RESEARCH_RULES.md v17.0). **Phase:** 1 of 12 (Mechanism Discovery, 0.15). **Status:** Discovery only — per 0.20, nothing below is a hypothesis, a pre-registered test, or a profitability claim. Every candidate still needs the mechanism-timeframe compatibility check (0.16), pre-registration (0.7), and full statistical validation (0.5) before it may be tested in Phase 5.

## 1. Corpus re-assessment (0.15, §2) — fresh judgment, not a re-test

The shared `books/` and `video_transcripts/` corpus was fully read during the MNQ cycle. Per v17.0's explicit instruction, applicability to XAU/USD is judged fresh here, not inherited:

- **López de Prado (×2) and Halls-Moore** — statistical-methodology and system-engineering references. Fully instrument-agnostic; nothing in them is CME- or MNQ-specific. Directly reusable for XAU/USD Phase 2+ without re-reading.
- **Harris (`first-hypothesis-book/`), Lehalle & Laruelle (`market microstructure in practice second edition/`), and Barry Johnson's *Algorithmic Trading & DMA*** (a book physically present in `books/` — `2.[ALGO-TRADING]...pdf` — that RESEARCH_RULES.md's own §2 prose never named explicitly, only the MNQ-track report `PHASE1_JOHNSON_DMA_KNOWLEDGE_MAP_AND_MECHANISM_CATALOG.md` used it; noted as a minor documentation gap, fixed alongside this report). All three are centralized-order-book/exchange-microstructure references. Per RESEARCH_RULES.md 0.16's own caveat, their subject matter (queue formation, book depth, DMA execution mechanics) has no direct analogue in the currently-owned XAU/USD data — there is no consolidated order book to observe. Their mechanism content is **not a source of new XAU/USD candidates** at this time; the one exception is that Johnson's book's general execution-cost/impact framework (not its book-specific mechanics) is a plausible input to Phase 3's cost-modeling work later.
- **Kevin Dave's two books and the 93 `video_transcripts/` files** — sampled fresh (`video1.txt`, `video30.txt`, `video60.txt`) to confirm content nature: informal practitioner commentary — discretionary trade management, session/day-of-week color, generic risk philosophy — not CME- or MNQ-specific in subject matter. These remain a valid rank-6 (0.12) hypothesis-generator pool for XAU/USD. Rather than re-catalog every individual claim in this pass (most were already itemized during the MNQ cycle's own Claims Extraction work, and re-verifying each one's gold-specific nuance is better done at the point a specific claim is actually pulled for testing), this report treats the corpus as a **standing, always-available source** — pulled through the Claims Extraction Pipeline (0.15) individually as candidates are prioritized, not exhaustively re-processed today.

**What does transfer from the MNQ cycle**: methodology lessons, not findings. Two are worth flagging explicitly so they're actively checked for on gold rather than rediscovered the hard way: (1) an apparently clean day-of-week or calendar result can be a confound for a *different*, more generic day-of-week/volatility pattern rather than the specific effect claimed — the MNQ track's own monthly-OpEx correction is the precedent; (2) a statistically real relationship (e.g., a magnitude-only correlation) is not automatically a directional trading edge — the MNQ track's gap-magnitude→range finding is the precedent. Neither of these is XAU/USD evidence; both are checks to actively run.

## 2. Candidate mechanisms

Organized by category (0.15's list). Each entry: proposed mechanism/named loser (0.6), natural timeframe estimate (0.16), and required data with acquisition status.

### A. Macro / monetary

| # | Candidate | Named loser (0.6) | Natural timeframe | Data required | Status |
|---|---|---|---|---|---|
| 1 | Real-yield sensitivity — gold (non-yielding) inversely tracks real interest rates (e.g., 10Y TIPS yield); rate moves reprice gold's opportunity cost | Momentum-chasing gold longs / duration-mismatched carry positioning slow to reprice on a rate move | Days–months (macro/valuation layer) | US real-yield series (e.g., FRED `DFII10`) | **External, likely free** — not owned |
| 2 | USD/DXY inverse relationship — broad dollar strength mechanically raises gold's price in other currencies, damping ex-US demand | Cross-currency hedgers/arbitrageurs slow to reprice on a dollar catalyst | Intraday–multi-day | A USD strength proxy | **Partially buildable in-house** — the same Dukascopy downloader already supports EURUSD (`instruments.py`); a DXY-style basket would need more pairs, a plain EURUSD proxy needs none |
| 3 | FOMC/scheduled-macro-event drift — systematic pre/post-announcement price behavior around known-in-advance events | Uninformed traders caught by scheduled macro repricing | Hours around event (event-driven layer) | FOMC calendar dates | **Likely free** (Fed's own published schedule) for dates alone; a full surprise/consensus economic-calendar service may be paywalled — apply 0.18 if that finer data is actually needed |

### B. Safe-haven / official-sector / fund flows

| # | Candidate | Named loser | Timeframe | Data required | Status |
|---|---|---|---|---|---|
| 4 | Safe-haven co-movement with equity/risk-off stress — regime-dependent, **not assumed constant** (2008 saw gold sell off first on liquidity deleveraging before rallying — a real regime-risk to test explicitly, not assume) | Risk-asset holders who reallocate into gold late, or short-gold carry positioning unwound in a scramble | Hours–days around stress episodes | A risk/vol proxy (VIX or an equity series) | **External, not owned** |
| 5 | Central-bank official-sector demand — persistent net EM central-bank buying, a structural multi-year demand shift | Weak "named loser" fit — this is closer to a slow structural demand shift than a repeatable information asymmetry; if pursued, likely a regime-conditioning input rather than a standalone hypothesis, flagged honestly | Quarterly/structural | World Gold Council reserve statistics | **External, public, low-frequency** |
| 6 | ETF (GLD/IAU) creation-redemption flow — daily flow could lead or lag price depending on whether flow is informed or reactive; direction of causality stated as genuinely open, not assumed | Depends on which causal direction the evidence supports — must be resolved empirically, not assumed at pre-registration | Daily–multi-day | Daily ETF holdings (fund-sponsor sites) | **External, public**, not owned |

### C. Cross-market relationships

| # | Candidate | Named loser | Timeframe | Data required | Status |
|---|---|---|---|---|---|
| 7 | Gold/silver ratio mean-reversion — classic precious-metals cross-ratio; genuine regime risk flagged (the ratio trended for years without reverting on any tradeable horizon in the 1990s–2000s) | Relative-value/pairs traders on the other side, if reversion is real and not already priced away | Weeks–months | XAG/USD (silver) | **Cheap to acquire** — same downloader already supports XAGUSD, no new vendor |
| 8 | Gold vs. mining equities (e.g., GDX-type) divergence as a sentiment signal | Slow-reacting equity holders vs. faster bullion repricing, or vice versa — open question | Days–weeks | Miner-equity data | **External, not owned**, lower near-term priority |
| 9 | Gold vs. nominal yield-curve dynamics — related to but distinct from #1; the MNQ track's own yield-curve-slope work was genuinely **inconclusive** (corpus-length-limited), not falsified — explicitly a fresh XAU/USD question per §1's non-transfer rule, not an inherited null | Days–months | Treasury yield series (FRED) | **External, free** — acquisition path already proven working during the MNQ track's own credit-proxy research |

### D. Session / time-of-day (OTC-native — no order-book analogue needed)

| # | Candidate | Named loser | Timeframe | Data required | Status |
|---|---|---|---|---|---|
| 10 | London/NY/Asian session-overlap effects, incl. the historical London AM/PM gold-fix auction's intraday footprint | Liquidity-takers transacting in genuinely thin Asian-session windows facing wider effective spreads — **directly measurable now**, unlike the MNQ track which never had bid/ask granularity | Minutes–hours (session layer) | Owned M1 bid/ask/spread + explicit `America/New_York`/session-time conversion (0.3) | **Fully owned** — strong first candidate, no new data |
| 11 | Day-of-week effects | Depends on specific mechanism found; test with the OpEx-confound lesson (§1 above) actively applied | Days | Owned price data | **Fully owned** |

### E. Liquidity / spread dynamics (genuinely new — no MNQ analogue existed)

| # | Candidate | Named loser | Timeframe | Data required | Status |
|---|---|---|---|---|---|
| 12 | Spread widening/narrowing on Dukascopy's own feed as a stress/liquidity proxy — must be documented per 0.3 as *this feed's own* condition, never asserted market-wide | Liquidity-takers transacting during genuinely wide-spread windows | Minutes–hours | Owned `spread` column | **Fully owned** — only possible because this track, unlike MNQ's OHLCV-only corpus, actually has real spread data |

### F. Momentum / trend and mean-reversion (own price action)

| # | Candidate | Named loser | Timeframe | Data required | Status |
|---|---|---|---|---|---|
| 13 | Multi-week/multi-month time-series momentum — gold has shown extended secular trends (2003–2011, 2011–2015); the ~23-year history is far better suited to test this than MNQ's 6-year window ever was, and this is distinct from the MNQ track's own short-horizon own-price-action nulls | Slow-reacting fundamental holders/hedgers who under-react to trend information (standard time-series-momentum loser story) | Weeks–months | Owned, resampled from M1 | **Fully owned** |
| 14 | Intraday mean-reversion after large directional moves / liquidity-vacuum reversion, now conditionable on real spread data (impossible on the MNQ corpus) | Momentum-chasers extending a move that was partly a liquidity artifact | Minutes | Owned | **Fully owned** |

### G. Volatility regime

| # | Candidate | Named loser | Timeframe | Data required | Status |
|---|---|---|---|---|---|
| 15 | Pre/post-scheduled-event volatility compression–expansion pattern | Sellers of realized-vol-mispriced short-term risk into a known event window | Hours around events | Owned price + event calendar (#3) | **Partially owned** |

### H. Calendar / seasonal

| # | Candidate | Named loser | Timeframe | Data required | Status |
|---|---|---|---|---|---|
| 16 | Seasonal physical-demand patterns (e.g., festival/wedding-season buying) — **flagged for extra staleness suspicion (0.7)**: a widely publicized claim, and the ~23-year sample spans a period where financialized/paper demand's share plausibly grew relative to physical demand — a regime-stability risk to check explicitly | — (aggregate demand-shift framing, same caveat as #5) | Weeks–months, calendar-anchored | Owned | **Fully owned** |
| 17 | Month-end/quarter-end index-rebalancing flow effects | Passive rebalancers on a predictable calendar schedule | Days, calendar-anchored | Owned | **Fully owned** |

### Explicitly deprioritized / not pursued now

- **Order-book/queue-position microstructure** (0.16's top table row) — no consolidated book exists in owned data; not pursued, consistent with RESEARCH_RULES.md's own caveat.
- **Options/dealer-gamma hedging effects** (COMEX or OTC gold options) — a real category in principle (0.16's "dealer hedging" row) but no options data is currently owned; not pursued now. If ever prioritized, 0.18's blocked-data protocol applies rather than guessing.

## 3. Suggested prioritization for Phase 4 (not a decision — Phase 2 corpus audit comes first)

**Tier 1 (fully owned data, no acquisition step)**: #10 session effects, #11 day-of-week, #12 spread-as-signal, #13 multi-week momentum, #14 intraday mean-reversion, #16 seasonal, #17 month-end/quarter-end. These can move toward Phase 4 prioritization as soon as Phase 2's corpus audit and split design exist.

**Tier 2 (external but cheap/free/already-proven-acquirable)**: #7 gold/silver ratio (same downloader, no new vendor), #2 USD proxy via EURUSD (same downloader), #1 real yields and #9 Treasury yields (FRED, free, and #9's acquisition path was already proven during the MNQ track's credit-proxy work), #3 FOMC dates (free, public).

**Tier 3 (external, lower-frequency or possibly harder to source)**: #4 risk/vol proxy, #5 central-bank reserves, #6 ETF flows, #8 miner equities, #15 (depends on #3's finer data availability).

## 4. What this report is not

Per 0.20, this is Discovery-phase output only — no candidate here has a mechanism-timeframe compatibility check (0.16) completed, no hypothesis is pre-registered (0.7), no data beyond what was already verified has been fetched, and no statistical test has been run. Nothing above is a claim-type-2 "statistical evidence" result (§6) — every item is, at most, claim-type-4 "reasonable hypothesis."
