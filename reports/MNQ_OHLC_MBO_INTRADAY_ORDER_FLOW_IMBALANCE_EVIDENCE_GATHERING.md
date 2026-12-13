# MNQ — Intraday Order-Flow Imbalance (OHLC+MBO) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Data layer:** `OHLC+MBO` (Part I §3) — this finding depends on order-book/trade-tape data and must never be silently merged with pure-OHLC findings.
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget (Part III note under the budget table).
**Script:** `scripts/mnq_mbo_intraday_order_flow_imbalance_evidence_gathering.py`
**Cache:** `reports/_mbo_cache/flow_2020.parquet` (312/314 days), `reports/_mbo_cache/flow_2026_v2.parquet` (129/129 days)

## 1. Motivation

This is the first MBO-based screen since RESEARCH_RULES.md v20.0 reopened order-book/trade-tape data (reversing the prior OHLC-only restriction — see RESEARCH_RULES.md §0). Per Part II §II.2, the raw edge must be established before any entry-mechanism research: this screen asks the most basic possible question — does a simple, causal, trailing measure of aggressor-side buy/sell imbalance in the MNQ trade tape predict the direction of the next few minutes of price?

**Mechanism / named loser (Part II §II.6):** if aggressive buying (lifting the offer) systematically outpaces aggressive selling over a short window, that could reflect informed flow or momentum ignition that continues to push price in the same direction (continuation), or it could reflect uninformed/retail market orders being absorbed by better-informed passive liquidity, in which case price would tend to revert once the aggressive flow subsides (reversal). Both directions are plausible a priori; this screen does not assume either.

## 2. Construction

- **Instrument:** MNQ, dominant outright contract per day (`dominant_outright_instrument`, reused from the archived program's own verified extraction code).
- **Trade tape extraction:** `extract_trade_tape_with_side` (reused, archived program). Aggressor-side convention (previously verified, documented in that script): a TRADE record's `side` field names the resting/passive side — `side=="ASK"` → an aggressive buy lifted the ask (buy_vol); `side=="BID"` → an aggressive sell hit the bid (sell_vol).
- **Per-minute aggregation:** buy_vol, sell_vol, and last-traded price, per minute, RTH only (09:30–16:00 America/New_York).
- **Order-flow imbalance (OFI):** `(rolling 5-minute signed volume) / (rolling 5-minute total volume)`, shifted by 1 bar (strictly causal — uses only completed history).
- **Forward return:** log-return over 5/10/15-minute horizons.
- **Statistic:** block-bootstrap correlation (`block_bootstrap_correlation`, block size 30, 3,000 resamples), consistent with this session's standard toolkit.

## 3. Data coverage — a genuine, disclosed gap

The MBO corpus (`data/mbo/`) covers **only** 2020-01 through 2020-12 (314 daily files, 2 benign holiday gaps — 2020-04-10 Good Friday, 2020-12-25 Christmas, both zero/negligible-volume days that fail `dominant_outright_instrument`'s own max-over-empty-dict check, expected and non-fatal) and **2026-01 through 2026-05** (129 daily files). **2021–2025 is entirely missing from the MBO corpus.** This makes a standard, matched-scale two-gate development/validation split (as used throughout the rest of this program) impossible. Both blocks are therefore reported here in full, on their own terms, regardless of whether they agree — this is explicitly **not** a Gate-1/Gate-2 test.

A second, independent data-coverage mismatch was discovered while building this screen: the separate MNQ OHLCV corpus (`data/ohlcv-1m/`) does not extend into 2026 (confirmed elsewhere this session: current only through 2025-12), even though the MBO corpus does. For the 2026 block, price series were therefore reconstructed directly from the MBO trade tape's own last-traded-price-per-minute (forward-filled across minutes with no trades) — a disclosed approximation, not treated as equivalent to true OHLC bars, used only because no alternative price source covers this period.

**2020-specific caution:** 2020 has been independently implicated multiple times earlier in this session (across several now-downgraded or contradicted pure-OHLC findings) as a possibly-unusual regime (COVID crash and recovery). Any 2020-only significance in this screen is held to the same skepticism already applied elsewhere.

## 4. Results

### 2020 (full year, 99,140 valid bars)

| Horizon | n | r | Direction | p | 95% CI |
|---|---|---|---|---|---|
| 5m | 99,135 | +0.0068 | continuation | 0.0633 | [-0.0004, +0.0142] |
| 10m | 99,130 | +0.0058 | continuation | 0.1580 | [-0.0021, +0.0139] |
| 15m | 99,125 | +0.0016 | continuation | 0.7080 | [-0.0073, +0.0108] |

### 2026 Jan–May (later check, not a matched block, MBO-reconstructed prices, 40,507 valid bars)

| Horizon | n | r | Direction | p | 95% CI |
|---|---|---|---|---|---|
| 5m | 40,502 | -0.0092 | reversal | 0.1400 | [-0.0212, +0.0029] |
| 10m | 40,497 | -0.0067 | reversal | 0.3940 | [-0.0211, +0.0085] |
| 15m | 40,492 | -0.0014 | reversal | 0.8760 | [-0.0169, +0.0144] |

## 5. Interpretation

**No cell in either block clears significance at any horizon.** The 2020 block leans continuation (weak, borderline at 5m only — p=0.0633, just short of 0.05); the 2026 block leans the opposite direction, reversal, at every horizon — a full sign flip, though also not remotely significant (best p=0.14). Both effect sizes are small (|r| ≤ 0.01) even at their largest.

This is a **materially cleaner, more internally-inconsistent null** than several of the pure-OHLC screens tested earlier this session, several of which at least showed a same-signed, if fading, effect between their own dev/validation blocks. Here, the two blocks do not even agree on direction. Combined with the small effect sizes and the absence of a matched dev/validation design (making even the borderline 2020 5m cell impossible to treat as confirmed), there is no basis to call raw 5-minute order-flow imbalance a directional signal on its own.

**Classification: NULL** (Part I §23) for the raw, unconditioned mechanism. This does not rule out order-flow imbalance mattering *conditionally* — e.g., specifically around already-identified structural levels (prior-day high/low, swing points, breakout attempts) rather than as a standalone signal — which remains a distinct, not-yet-tested candidate per Part II §II.2's own entry-mechanism-comes-after-raw-edge discipline. Note that a conditional variant does NOT rescue this raw finding; per Part I §12/Part II §II.2, any such follow-up must have an independently-stated, prior reason (not a post-hoc narrowing to chase significance) and would itself be a new, separately-logged Discovery-phase screen.

## 6. Operational notes (process, not a research finding)

- **Output buffering trap**: the first extraction attempt (piped through `tail`, not run with `python -u`) appeared to hang for ~90 minutes with zero visible output, and was killed — discarding all buffered-but-unflushed stdout. Root cause: Python fully block-buffers stdout when not attached to a TTY; a non-follow `tail` also waits for EOF before producing anything, compounding the problem. Fixed by running with `python -u` and writing directly to the background task's own capture file with no intermediate pipe.
- **Checkpointing/resumability**: results are cached to Parquet per block (`reports/_mbo_cache/flow_2020.parquet`, `flow_2026_v2.parquet`), written every 5 files, with already-cached days (tracked by `source_day`) skipped on rerun. This let two subsequent bug-fix iterations reuse the already-completed 2020 extraction (312/314 days, ~314 x ~20s ≈ 100 minutes of work) without re-running it.
- **Duplicate-minute bug**: 2 duplicate `minute` timestamps existed in the cached 2020 data, causing a `reindex` failure. Fixed with a defensive `groupby("minute").agg(...)` immediately before reindexing (sums volumes, takes last close) — correct regardless of root cause, since a genuine duplicate-minute row represents real volume that occurred in that minute and should be combined, not dropped.
- **Schema-tolerant aggregation**: the `close` price field was added to the per-minute aggregation after the 2020 cache already existed (to support the 2026 MBO-price-reconstruction fallback); aggregation was made conditional on the field's presence to avoid forcing an expensive full re-extraction of the already-cached 2020 data.

## 7. Next steps (not yet run)

- Order-flow imbalance conditioned on proximity to already-tested OHLC structural levels (prior-day high/low, swing points) — does flow explain outcomes at breakout/rejection points better than price structure alone.
- A GEX/VXN-combined-with-OHLC test (options/vol-surface data, also reopened under v20.0), independently motivated and not a rescue of this result.
