# "What are we missing?" review (RESEARCH_RULES.md §30), 2026-09-30

**Why now:** a milestone. The minute-scale cross-market branch (S&P, NVDA, AAPL, MSFT, gold, FX, T-bond) is exhausted, and the owner fixed OHLCV bars as the primary historical dataset (v23.7).

| # | Question | Answer (with evidence) |
|---|---|---|
| 1 | Information MNQ responds to that we haven't measured | **Market participation / concentration (layer H).** Whether an index move is broad or carried by a few mega-caps has never been measured. Intraday options flow/0DTE (E) is also unmeasured, but not owned |
| 2 | Participant behaviour not observed | Dealer intraday hedging (only daily GEX owned); vol-target/CTA flows (proxy-able from realised vol and trend); broad institutional participation vs narrow mega-cap chasing (see #1) |
| 3 | Historically unavailable data | Order-level data (owner decision: not used); option chains; true breadth (A/D); NQ/ES futures ticks |
| 4 | Exists but not PIT-reconstructed | Economic surprise values (investing.com values not first-print). First-print macro vintages (ALFRED) could be reconstructed, but consensus is not owned |
| 5 | Horizons ignored | Largely covered: minute through session and multi-day. Multi-day effects harvested intraday were tried for TTTTTT (failed: a genuine multi-day drift) |
| 6 | Interactions not investigated | Participation-state × intraday move; positioning state (COT, GEX) × intraday events beyond standard scalps |
| 7 | States not conditioned on | **Breadth/participation regime** (never); rates regime and COT positioning regime (as states for intraday events) |
| 8 | Execution information missing | Queue/fill data (not used by owner decision); fills are modelled conservatively |
| 9 | Prior validated edges and their information | Archived-program edges came from GEX/VXN (magnitude), insider flow (TTTTTT, multi-day direction) and order flow. TTTTTT's intraday translation was already tested and failed; the insider data ends 2024 |
| 10 | Framework assumptions that could suppress discovery | Sealed-set scarcity: candidates stall at Level 1 until S1 exists. Not a reason to stop discovery, but it caps confirmation |

## Decision (information value, §29)
The highest-value **untested** question answerable with owned, PIT-clean data is **#1/#7: does market participation change what MNQ's move means?**
- **Data:** a participation proxy built from owned minute data (Dukascopy USA500, NVDA, AAPL, MSFT; broker quotes) alongside MNQ.
- **Branches:** J (market internals, via a proxy) and L (hybrid state × move). Neither appears in the Null Ledger.
- **Recorded as a limitation:** true breadth (A/D) is not owned; this is a 4-series proxy, DATA-LIMITED.


## Follow-up after the review's items were tested (v23.8-23.11)
| Item | Test | Result |
|---|---|---|
| Participation (#1/#7) | v23.8 | NULL (4-series proxy) |
| Positioning regime (#6/#7) | v23.9 | Prediction REJECTED; reverse pattern NULL with HAC |
| Rates regime (#7) | v23.10 | Intraday NULL; overnight tilt MARGINAL, objective-incompatible |
| State × event × reaction (#6) | v23.11 | EXPLORATORY / UNDERPOWERED (high-gamma accepted breaks fail) |

**Updated information-value ranking for what's next:**
1. **Forward MNQ OHLCV data (S1).** It unlocks confirmation for everything pending, and the power problem (e.g. GXB-EXP) can only be solved by accumulating data.
2. **A futures independent era** (purchased NQ/ES bars 2012-2019): more events for underpowered candidates.
3. **Real breadth/participation.** A free route exists: Dukascopy CFDs for ~30 Nasdaq-100 constituents (throttled download, many hours). It turns the failed 4-series proxy into a genuine breadth measure.
4. **Intraday options / 0DTE:** not owned.

Owned daily/weekly states (VIX, GEX, COT, rates, participation proxy) are now substantially exhausted as intraday conditioners.
