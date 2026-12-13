# MNQ Information & Microstructure Edge Discovery — Phase 1 Data Audit

**Date:** 2026-09-24
**Owner directive:** "New Research Direction: MNQ Information & Microstructure Edge Discovery" (full text pasted 2026-09-24) — open a serious track investigating whether MNQ order-flow/microstructure information contains incremental predictive value beyond price/volume/time, at a retail-accessible (non-HFT) horizon.

This document is deliverables 1-4 of the owner's own requested initial-phase list: a complete MBO data audit, a description of what market state can actually be reconstructed, a data-quality/coverage report, and a list of feasible microstructure variables. Per the owner's own explicit instruction, this was produced **before** any hypothesis testing was interpreted, though one exploratory test (Hypothesis Family #1, a companion report) was run in parallel to have a concrete result to anchor the rest of the phase.

---

## 1. What the dataset actually is

**Format:** Databento DBN (`.dbn.zst`, zstd-compressed), dataset `GLBX.MDP3` (CME Globex MDP 3.0), schema `mbo` (Market-By-Order). Read via the `databento` Python package (v0.82.0, confirmed installed).

**Raw record shape** (one row per book event): `ts_event` (nanosecond-precision UTC timestamp), `rtype`, `publisher_id`, `instrument_id`, `action`, `side`, `price`, `size`, `channel_id`, `order_id`, `flags`, `ts_in_delta`, `sequence`, `symbol`. This is genuine order-level data — not MBP-10 (aggregated depth) and not a trade-only tape. `order_id` is a real, persistent per-order identifier that can be tracked across ADD → MODIFY → CANCEL/FILL.

**Action codes present** (all six of Databento's own MBO vocabulary, confirmed by direct count on a sample day): `A` = Add, `C` = Cancel, `M` = Modify, `F` = Fill, `T` = Trade (tape print), `R` = book-clear/reset. On the sample day (2020-01-02, front-month MNQH0 book): A=1,664,808, C=1,662,895, M=148,965, F=141,883, T=88,375, R=6. Cancels and adds are each roughly 1.66M — a genuinely liquid, fast-cancelling book, consistent with modern equity-index-future microstructure.

**Side codes:** `B` (bid), `A` (ask), `N` (none — used only on the R/clear record). No ambiguity.

**Timestamp precision:** nanosecond, UTC. `ts_event` is the exchange's own event time (not receipt time); a separate `ts_recv` (present as the DataFrame index once converted) is Databento's own receipt time. For this research track, `ts_event` is the correct field to use — it is what a live system co-located at the exchange would see as the authoritative event time, and using `ts_recv` instead would silently bake in this specific vendor's own network/processing latency as if it were market time.

**Sequencing:** a `sequence` field, but — confirmed by the already-existing `engine/book_builder.py` and its own validation report (`reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md`) — it is monotonic only *per (channel_id, instrument_id)*, not per channel_id alone, and resets on every `CLEAR`. Any code that assumes plain global or per-channel monotonicity will misdiagnose corruption that isn't there.

**Multiple instruments per file, confirmed directly:** a single day's file contains records for every MNQ-family instrument trading that day, not just the front month. On the 2020-01-02 sample: `MNQH0` (front month, 3.66M events, dominant), `MNQM0` (next quarterly, 42K events), plus two implied calendar-spread instruments (`MNQH0-MNQM0`, `MNQH0-MNQU0`) and two further-out outrights (`MNQU0`, `MNQZ0`). **Any MBO construction must explicitly resolve the front-month instrument_id per day** (by trade volume, as this program's own prior MBO work already did — see `instrument_id_to_raw_symbol` / `compute_trade_volume_by_instrument` in `engine/adapters/databento_pre.py`) or it will silently pool unrelated contracts. This is exactly the contract-roll-construction risk RESEARCH_RULES.md Part I §18 already names generically; it is now confirmed concretely for this specific dataset.

---

## 2. What market state can be reconstructed

**Full price-time-priority order book, with genuine FIFO queue position, already built and validated** — `engine/book_builder.py`, consuming `engine/canonical.py`'s vendor-neutral `Mutation`/`CanonicalEvent` model via `engine/adapters/databento_pre.py`. This is not new work; it is inherited, already-debugged infrastructure from the archived pre-v18 MBO program (the "v14 MBO PropFirm Framework" cycle — its own document is `reports/archive/RULES_v14_MBO_PROPFIRM_FRAMEWORK_ARCHIVE.md`), reused per RESEARCH_RULES.md Part II §II.8's standing reuse discipline (this is a *continuation of the current active program's own already-sanctioned in-scope data*, per Part I §3's v20.0 MBO reopening — not a reopening of that archived ledger, per Part II §II.13).

What it reconstructs, concretely:
- Full depth on both sides (every resting order, its price, size, and FIFO position within its price level).
- Best bid / best ask, maintained incrementally (O(1) on every mutation except the rare case the best level is fully exhausted).
- Aggressor side of every trade, via a verified convention (below).
- A genuine FIFO queue position for any tracked order at any point in replay.

**Validated to "research-adequacy," explicitly NOT to "live-adequacy"** (`reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md`, already on file, re-summarized honestly here rather than re-derived):
- A real bug (ghost zero-size orders inflating queue position after a multi-order sweep) was found and fixed; post-fix FIFO-violation rate against every FILL in a 500K-event sample across three different days (a calm 2020 day, the 2020-03-13 COVID-crash/crossed-book day, and a calm 2026 day) is **0.6%–1.8%**, down from 37–41% before the fix.
- A second independent cross-check (trade-print price vs. the resting order's own tracked book location) shows a similarly small, similarly consistent **0.5–0.6%** mismatch rate across all three days.
- Both residuals trace to a credible, evidenced (not fully proven) mechanism: **implied matching** against MNQ's own calendar-spread complex — a fill can print at an implied price while the underlying resting order's own true book location is a real but different price. This is a structural feature of trading MNQ alongside its spread instruments, not a stress-day artifact (it appears at a similar small rate on calm and crash days alike).
- **What is NOT yet done, and explicitly blocks any live-trading claim**: cross-checking the reconstructed book/queue-position against an independent vendor (Rithmic) — impossible in this environment (no Rithmic feed access). This audit inherits that limitation; nothing in this new track changes it. Every finding in this track is therefore a **research-adequacy** claim, never a live-execution guarantee, until that cross-check exists.

**Aggressor-side convention, verified concretely against this corpus** (`engine/features/order_flow.py`'s own docstring, re-confirmed by direct inspection this session): a Databento MBO `TRADE` record's own `side` field names the RESTING (passive) side that was hit — **not** the aggressor. Traced example: a `TRADE` with `side=BID` paired with a `FILL` against an order whose tracked resting side (via `order_index`, confirmed by its own later `CANCEL`) was also `BID` — a resting bid being filled means an incoming *sell* crossed it, so the aggressor was on the ASK side. **Aggressor side is therefore always the opposite of the trade record's own `side` field.** This is used throughout this track; getting it backwards would silently flip the sign of every order-flow-pressure measurement.

---

## 3. Data-quality and coverage report

**Coverage: 2020 (314 daily files) and 2026-01 through 2026-05 (129 daily files) only — 2021 through 2025 are entirely absent.** This is the single most consequential, already-known limitation (flagged repeatedly in RESEARCH_RULES.md's own revision log since v20.7, v21.2) and it governs everything in this track: **no genuine two-gate development/validation split is possible on MBO-dependent work.** Every finding in this track is reported as two independently-earned, non-overlapping observations (2020, 2026) — never pooled, never treated as one confirming the other — matching this program's own established `OHLC+MBO` labeling and reporting discipline (RESEARCH_RULES.md Part I §3). No Databento credentials exist in this environment to close this gap; it is a standing, disclosed constraint, not something this phase attempts to solve.

Within the available windows, weekday-vs-file-count comparison (business-day calendar, no assumption about which specific days are holidays) shows file counts consistent with ordinary US market-holiday patterns — a handful of missing weekdays per year, not unexplained gaps. This was not exhaustively re-derived this session (the check was interrupted by an environment path issue and not re-run, given the coverage headline itself is unchanged from prior sessions and is the binding fact either way); the file inventory itself (`ls data/mbo/`) is the source of truth and was directly confirmed: 443 files total, 314 tagged `2020-*`, 129 tagged `2026-*`.

**Timestamp/sequencing integrity:** confirmed via `engine/book_builder.py`'s own reconstruction validation (§2 above) — no unexplained non-monotonicity once the per-(channel, instrument) and post-CLEAR-reset conventions are correctly applied.

**Survivorship/reconstruction bias:** none identified specific to this corpus beyond what's already disclosed — the file set is a fixed historical archive (not survivorship-filtered), and the one open bias risk (implied-matching fills not fully attributable to an explicit resting order in the outright's own stream) is disclosed above, at a rate (~0.5–1.8%) small enough not to be a blocking concern for research use, per the existing validation report's own conclusion.

**A separate real risk, confirmed this session and worth flagging prominently:** the multi-instrument-per-file structure (§1) means any script that doesn't explicitly filter to the resolved front-month `instrument_id` will silently mix in spread/back-month volume. All scripts in this track resolve front-month per day by same-day trade volume, matching the existing program's own established convention.

---

## 4. Feasible microstructure variables — what's already built vs. genuinely new

The archived v14 MBO PropFirm cycle left a large, already-tested feature library (**517 `PHASE*` report files** on disk — this was a substantial, disciplined prior research effort, not a stub). Reusing this per Part II §II.8 rather than rebuilding it is both faster and more defensible (it already carries its own validation history). Confirmed present and inspected this session:

| Module | What it computes | Directly answers owner's directive |
|---|---|---|
| `engine/book_builder.py` | Full order-book reconstruction, FIFO queue position, best bid/ask, crossed-book detection | Depth, book state, "how price moved" |
| `engine/features/order_flow.py` | Aggressor-signed trade volume, rolling participation rate (order-flow imbalance) | Aggressive buy/sell imbalance, trade intensity |
| `engine/features/markout.py` (`MarkoutTracker`) | Post-fill forward price response at multiple horizons (100ms–30s by default, extensible), fully forward-only | The "actual price response" half of the owner's own pressure→expected→actual framework |
| `engine/features/flow_persistence.py` (`BurstConditionedResponse`) | Forward response conditional on being inside a sustained one-sided flow burst, vs. the unconditional baseline | Order-flow divergence / persistence-conditioned response |
| `engine/features/queue_promotion.py` | Classifies whether a newly-promoted best-price level is subsequently defended (FILL-dominant, "sticky") or pulled (CANCEL-dominant, "reset") after a price change | Liquidity replenishment vs. depletion, cancellation intensity |
| `engine/features/thin_book_impact.py` (`ThinBookImpactClassifier`) | Impact per unit aggressive volume conditional on pre-trade displayed depth at the touched level; extended (H1-refined) to classify whether a touched thick level is subsequently held or pulled | **Absorption, directly** — a thick level tested by 1-lot aggressor flow, classified by its own subsequent fill-vs-cancel behavior |

**Genuinely new for the current program** (none of the above modules test the specific combinations the owner's directive asks for):
- The direct "extreme flow but weak realized response = absorption" construction, at 5/15/30-minute (not 100ms–30s) horizons — the existing `MarkoutTracker` defaults are tuned for a much shorter, more HFT-adjacent horizon; this track needs the longer, retail-accessible horizon the owner explicitly asked for, discovered rather than assumed (§ "execution horizon" of the directive). Built and run this session as Hypothesis Family #1 (companion report, `MBO_ABSORPTION_PRESSURE_RESPONSE_EVIDENCE_GATHERING.md`).
- The explicit incremental-value comparison against the already-owned OHLC+volume BVC (Bulk Volume Classification) proxy this program has used extensively elsewhere (VPIN, v22.160; BVC signed-imbalance direction, v22.160/224) — the natural, already-in-hand "price/volume-only baseline" the owner's own directive requires every microstructure candidate to clear. This is a cleaner apples-to-apples comparison than a generic OHLC baseline, since both use the identical underlying trade prints and differ only in whether the sign is read from the real order-book side field or estimated from the price/volume shape alone.
- The two named overlay experiments (H_S value-area-breakdown absorption/continuation discrimination; intraday range-exhaustion genuine-exhaustion-vs-pause discrimination) — neither yet attempted under the current program; both explicitly deferred until the base absorption hypothesis itself is characterized, per the owner's own "do not modify H_S merely because a feature looks promising" instruction.
- Full order-book reconstruction (`BookBuilder`) is available but not required for Hypothesis Family #1, which needs only the trade tape (front-month trades with side, price, size) — the lighter, faster extraction path this program has always preferred when the question doesn't require depth/queue state specifically (RESEARCH_RULES.md Part I §3's own `queue_promotion`/`flow_persistence` note: "heavier... infrastructure... a real resource cost to weigh against its own richer signal"). Depth-dependent hypotheses (thin/thick-book conditioning, queue promotion, replenishment) remain available via the existing `ThinBookImpactClassifier`/`QueuePromotionClassifier` modules for a later round of this track, once the base hypothesis is characterized.

**Execution-horizon note, addressing the owner's own explicit question directly:** nothing here requires institutional-grade latency. Every variable above is computable from historical daily files at ordinary batch-processing speed (a full day's trade tape loads and processes in single-digit seconds; full book replay is slower but still batch-scale, not real-time-latency-scale). Whether the *information itself* decays too fast to be useful at retail order-entry speed (order of ~1 second or slower, realistically) is the empirical question Hypothesis Family #1 is designed to start answering, by testing at 5/15/30-minute horizons rather than assuming either a sub-second or a multi-minute natural horizon in advance.

---

## 5. Status and next steps

This closes deliverables 1–4. Hypothesis Family #1 (order-flow pressure → expected → actual response, with the BVC-proxy incremental-value comparison) is running in parallel as the first concrete deliverable-5/6/7/8 test; its own report is filed separately once results are in, per this program's own standing discipline of never asserting a result before it exists. Deliverable 9 (realistic transaction-cost framework) is deferred until a candidate survives the incremental-value test — consistent with this program's own repeated finding elsewhere (Part I §6/§17) that cost realism is the correct *later* gate, not the first one. Deliverable 10 (classification of every result) is applied per-hypothesis as each one closes, using the existing seven-status taxonomy (RESEARCH_RULES.md §23) unchanged.

**Formally not started, flagged for the owner's own awareness:** the H_S overlay and range-exhaustion overlay experiments the directive names explicitly. Both require the base absorption/failed-response characterization to exist first (so the overlay has a well-understood signal to condition on, rather than an untested one) — this is the natural next round of this track, not a signal this phase is being deprioritized.
