# MNQ Information & Microstructure Edge Discovery Track — Consolidated Synthesis (v22.454–v22.469)

Mirrors this project's own established practice of a chapter-closing synthesis after a cluster of related screens (e.g. `MNQ_V22_327_343_SEGMENT_SYNTHESIS.md`, `MNQ_INDEPENDENT_EDGE_SEARCH_V22_SYNTHESIS.md`). Scope note, stated explicitly to avoid any conflation: this covers **only** the current, owner-directed "MNQ Information & Microstructure Edge Discovery" track opened 2026-09-24 (RESEARCH_RULES.md v22.454 onward). `reports/MBO_HYPOTHESIS_COMPLETE_AUDIT.md` and several adjacent files in `reports/` (`MBO_LARGE_TRADE_OFI...`, `MBO_NATIVE_ML...`, `MBO_ORDER_FLOW_IMBALANCE...`, `MBO_SESSION_WINDOWED_OFI...`) belong to the earlier, **already-closed and archived** v14.0/v15.0 MBO-microstructure cycle (the "idea #1–#19" register, its own separate, frozen 195/205-used variant-budget ledger) — that program reached its own exhaustive negative conclusion independently, before this current track ever began, and is not restated or re-litigated here.

## 1. What this track actually tried

| # | Construction | Data used | Result |
|---|---|---|---|
| 1 | Absorption/pressure-response (order-flow pressure → expected → actual price response), run identically on real MBO signed flow and the free BVC proxy | Real MBO trade-tape + BVC(OHLC+volume) | **NULL, no incremental value** — real MBO showed no significant cell anywhere; the proxy's own one nominal hit didn't replicate cross-period |
| 2 | H_S-specific overlay, Part 1: RTH trade-tape flow features around a value-area breakdown | Real MBO trade-tape | **Q1 BLOCKED** (H_S's own profile uses the full ~23hr continuous session, not RTH — a structural window mismatch); **Q2 REJECTED** (2/16 next-session flow match rate, binomial p=0.0042) |
| 3 | H_S-specific overlay, Part 2: real resting depth / fill-vs-cancel replenishment at the VAL level | Full `BookBuilder` order-book reconstruction | **BLOCKED** — the DEFENDED bucket (the case the mechanism specifically needed) was empty, n=0 |
| 4 | Range-exhaustion overlay: does flow intensity during an intraday pause distinguish genuine exhaustion from a temporary lull | Real MBO trade-tape (reused cached bins) | **NULL** — sign-flip between periods at the 5-minute horizon (2020 +6.64pt p=.000, 2026 −6.94pt p=.000) |
| 5 | Order-book depth imbalance: resting bid-vs-ask depth across the top 5 price levels, sampled every 5 minutes | Full `BookBuilder` order-book reconstruction | **NULL** — near-zero correlation at every horizon in the well-powered 2020 data; 2026's one nominal hit (n≈150, 2 days only) didn't replicate |

**Every genuinely new construction this track built to extract directional signal from real order-flow or order-book data came back NULL or BLOCKED — five for five.** None of them found incremental value over a price/volume-only baseline, which was the owner's own explicit bar (deliverable 8 of the original directive).

## 2. What the track actually found

The one candidate that survived diligence — `D2N` (close < prior-day value-area low, AND that breakdown day's own close-location value > 1/3 → long at ~10:00 ET the next RTH session, flat at that session's own close) — **needs no order-flow or order-book data of any kind.** It is pure OHLC, a single close-location calculation on an already-owned daily profile. It was only *testable* because this track's own MBO reconstruction supplied genuine 2026 price data no official corpus reaches yet — the MBO infrastructure was the enabling tool, not the source of the edge itself.

D2N has now cleared 9 independent checks (genuine 2026 OOS, parameter-robustness sweep, pre-entry order-flow toxicity [itself NULL — real-time flow adds nothing D2N's pure-OHLC construction doesn't already capture], trade-level MAE/MFE, MBO-native realistic cost, CPCV, PBO, stop-necessity, sub-population concentration), every one either agreeing with what was already known or disclosing a non-escalated limitation honestly. Full detail: `reports/D2N_CONSOLIDATED_EVIDENTIARY_RECORD.md`. It remains **PROMISING/EXPLORATORY, not adopted, not fed into H_S**, formal registration explicitly the owner's own call.

`V3` (VIX/VIX3M term-structure backwardation → long MNQ) was retested on genuine MBO-derived 2026 prices and stays **MARGINAL, unchanged** — a real, sign-consistent, small-n lead, not escalated.

## 3. The honest pattern

This track reproduces, at a different data granularity, the exact shape this project's own book-grounded synthesis (v22.0) already predicted: naive, publicly-inferable directional patterns built on price alone are what competitive liquidity provision exists to price away — and that erosion is not limited to price patterns. Every one of this track's own attempts to find a genuinely *informational* edge in raw order-flow or resting-liquidity structure also came back null. If real microstructure information carries a tradable directional edge on MNQ at this data's own coverage and granularity, this track's own five independent, structurally different attempts did not find it.

This is consistent with, and reinforces rather than contradicts, this project's own separately-archived v14.0/v15.0 MBO cycle's own exhaustive negative conclusion (`MBO_HYPOTHESIS_COMPLETE_AUDIT.md`, §6: "a complete, exhaustive negative result... not a partial one with an easy next step left on the table") — two structurally independent MBO research efforts, run under different owners' directives, years apart in this project's own history, both converging on the same honest answer.

## 4. What remains open, and what does not

- **The MBO data itself remains genuinely useful as an enabling tool**, not as a source of directional signal in its own right — it supplied the only real 2026 MNQ prices this project has, which is what let D2N (and V3) be tested out-of-sample at all. Continuing to mine it for a *fresh price* source, rather than a fresh *microstructure mechanism*, is a live, different use.
- **D2N's own remaining "gaps" are deliberate stopping points, not diligence gaps**: Stage 2 sizing/stop design beyond the already-closed naive-fixed-point-stop question, and an independent (not doubled) exit-side cost measurement. Neither is pursued without either a fresh, explicit diligence reason or the owner's own direction, per Part I §12.
- **A genuinely different microstructure mechanism** (not a re-measurement of pressure-response/absorption/depth-imbalance under a new name) remains, in principle, untested — but per this track's own now-five-for-five negative record and the archived cycle's own sixteen-mechanism negative record before it, the marginal likelihood of a sixth or seventeenth construction succeeding where every predecessor failed is judged low without a specific, new, stated reason to expect otherwise (Part II §II.13's own reopening discipline: a new attempt needs new evidence or a materially different question, not simply "try again").

## 5. Classification

**Framework-only synthesis — no new hypothesis tested, no result altered.** Consolidates five closed constructions in this track (4 NULL, 1 partial BLOCKED/REJECTED) alongside D2N's own fully-diligenced PROMISING/EXPLORATORY status and V3's own unchanged MARGINAL status. Not logged against any variant budget.
