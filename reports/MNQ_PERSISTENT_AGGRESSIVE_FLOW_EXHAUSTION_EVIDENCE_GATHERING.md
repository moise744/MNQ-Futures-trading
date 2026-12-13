# MNQ Persistent Aggressive Flow → Exhaustion (OHLC+MBO) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.323+)
**Status:** Track B, owner-authorized reopening of MBO/order-flow data ("use what you want... never stop until you find something," 2026-09-10). Budget-free Discovery-phase, no variant budget consumed. **NULL, on both available real order-flow periods.**

## 1. Motivation

The current Track B search has been running in OHLC(+volume)-only space per an earlier redirect (`feedback_ohlc_only_not_macro_for_track_b`), which — as discussed directly with the owner — mirrors the exact data-scope restriction the project's own v20.0 diagnosis identified as the likely reason this project's *prior*, pre-v19 validated edges (which all depended on order-flow or options-positioning data) have not been reproduced under the current program. The owner has now explicitly authorized reopening whichever data source is most promising. This screen reuses **genuinely real, trade-level, aggressor-classified MBO order-flow data** — not an OHLC/volume proxy — via the already-extracted, cached parquet files from the v20.1/v20.2 screens (`reports/_mbo_cache/flow_2020.parquet`, `flow_2026_v2.parquet`), avoiding the multi-hour re-extraction this environment cannot otherwise afford (no Databento credentials).

Tests **PERSISTENT AGGRESSIVE FLOW → EXHAUSTION**, one of the two PARKED mechanisms (RESEARCH_RULES.md Part I §25) never actually tested in any form — distinct from "order-flow/price disagreement" (v21.2, tested once, parked) and from the raw/swing-break OFI screens (v20.1/v20.2, which used a *rolling average* imbalance, not a genuine consecutive-minute streak of one-sided flow).

## 2. Construction and mechanism

`scripts/mnq_persistent_aggressive_flow_exhaustion_evidence_gathering.py`. A minute is net-buying/net-selling if its own (buy_vol−sell_vol)/(buy_vol+sell_vol) exceeds ±0.15; a PERSISTENT-FLOW event fires the first time 3 consecutive same-direction RTH minutes are reached (causal-by-design, fires at the 3rd minute itself, learning directly from the `MNQ_SMBR1` lookahead lesson, v22.100). **EXHAUSTION** (a sustained one-sided burst is finite, urgent flow that reverts once it stops) vs. **CONTINUATION** (persistent flow reflects genuine informed accumulation/distribution) tested with equal seriousness.

**A genuine construction-adequacy correction, disclosed before any result was seen**: the originally-specified 0.2 threshold / 5-minute streak produced only 22 events in the full 2020 year and 1 in the 2026 window — inadequate to test at all. Loosened once, before any significance result was drawn, to 0.15/3 minutes (matching the same-session precedent set at v22.45's own ATR-stop grid widening).

**Coverage disclosure**: both available MBO periods (2020 full year, 2026 Jan–May) are reported side by side; **neither is treated as a matched two-gate dev/validation split** — the severe MBO coverage gap (2021–2025 entirely missing) makes that structurally impossible, identical to the disclosure on every prior MBO screen in this program. Labeled `OHLC+MBO` throughout (Part I §3).

## 3. Result

| Period | n events | 5m | 10m | 15m |
|---|---|---|---|---|
| 2020 (full year) | 1,111 | p=0.6813 (exhaustion) | p=0.1720 (continuation) | p=0.6633 (continuation) |
| 2026 (Jan–May) | 270 | p=0.8433 (continuation) | p=0.5007 (continuation) | p=0.6933 (continuation) |

No cell significant in either period, on a well-powered 2020 sample (n=1,111). The sign is not even internally consistent within 2020 (exhaustion at 5m, continuation at 10m/15m) — a genuinely decisive absence of effect, not merely a small-sample non-result.

## 4. Classification

**NULL.** A genuinely real, trade-level order-flow construction — not an OHLC proxy — finds no detectable directional tendency following a persistent run of one-sided aggressive flow, on either available real-data period. This closes the last untested PARKED mechanism family that does not require the heavier `BookBuilder` full order-book reconstruction (queue depletion/replenishment remains the only PARKED item genuinely untested for that reason).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
