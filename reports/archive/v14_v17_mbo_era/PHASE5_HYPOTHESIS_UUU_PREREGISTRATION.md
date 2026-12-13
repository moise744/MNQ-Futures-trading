# MNQ Phase 5 — Hypothesis UUU: Short-Horizon (5-Minute) MBO Order-Flow Imbalance Momentum

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

MNQ's own MBO (market-by-order) data enables a genuinely different data *type* from every candidate tested
this session so far (all OHLCV-derived): actual trade-level buy/sell aggressor volume. This project's own prior
MBO order-flow-imbalance work (`MBO_ORDER_FLOW_IMBALANCE_EVIDENCE_GATHERING.md`, Discovery-phase, not logged
against the budget) tested **full-session, daily-granularity** OFI predicting the next TRADING DAY's return —
a clean null at that horizon. **This trial tests a genuinely different, much shorter horizon**: does a
**5-minute window's own** order-flow imbalance (buy-aggressor volume minus sell-aggressor volume, normalized)
predict the **immediately following short window's** return — the classic short-horizon price-impact/
informed-order-flow framing (Kyle 1985's own lambda, at the timescale it was originally intended for, not the
daily aggregation the prior test used). Reuses the prior work's own already-verified extraction and side-
mapping (`extract_trade_tape_with_side`, empirically confirmed via the same-day premise check before being
trusted) — no re-derivation of that specific methodology risk.

**Named loser**: participants not monitoring the market's own short-horizon order-flow composition in real
time — the same Kyle-1985 informed-trading story as the original daily-horizon test, now at the timescale that
literature actually describes.

**Data and split, a genuine improvement over the prior MBO-only work's Discovery-phase-only limitation**: this
project's MBO corpus covers full-year 2020 (314 days) **and** five months of 2026 (Jan-May, 129 days) — two
temporally-separated periods, unlike the prior OFI work's single-year-only constraint that limited it to
Discovery-phase, never-calibration status (RESEARCH_RULES.md 0.8). **2020 serves as the dev block, 2026 (Jan-May) as a
genuine out-of-sample validation block** — allowing this specific candidate a real, formal Phase 5 test, not
merely a Discovery-phase directional check.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: short-horizon order-flow imbalance is a well-established
concept in the market-microstructure literature and among quantitative/HFT practitioners — tested here with
full rigor on MNQ's own actual trade data, not assumed to transfer from other markets or timescales.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ MBO, RTH only (09:30–16:00 ET, converted from the MBO records' own UTC timestamps) —
  matching this session's own established small-stop/1-minute family convention.
- **Signal window**: non-overlapping 5-minute bins within each RTH session. For each bin: `buy_vol` (side==
  "BID" trades, per the already-verified mapping) minus `sell_vol` (side=="ASK" trades), normalized by total
  volume in that bin: `ofi = (buy_vol - sell_vol) / (buy_vol + sell_vol)`.
- **Extreme-subset threshold**: top-decile of `|ofi|` on the **dev block only** (2020), frozen before the 2026
  validation window is touched.
- **Direction**: `sign(ofi)` of the qualifying (extreme-imbalance) window.
- **Entry**: at the OPEN of the 1-minute bar immediately following the signal window's own last bar (avoiding
  same-window lookahead).
- **Stop**: the signal window's own opposite extreme (its low if long, its high if short, from the underlying
  1-minute OHLCV data for that window) — a small, natural, mechanism-derived stop, matching this session's own
  established small-stop convention (SSS, TTT).
- **Exit**: whichever comes first — the stop is hit, OR 10 minutes have elapsed since entry (matching SSS/TTT's
  own disclosed, non-tuned holding horizon for direct comparability within this family).
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only (no overnight
  spillover, no cross-window contamination past RTH close).
- **Split**: **dev block = full-year 2020**; **validation block = 2026, January through May** (the only 2026
  MBO months currently owned). **The MNQ OHLCV track's own 2025 one-shot holdout is a separate resource
  entirely and remains untouched and irrelevant here** — this trial's own split is MBO-specific, using the
  MBO corpus's own actually-available date ranges, not the OHLCV track's 2020-2023/2024/2025 convention.

## 3. Decision rule

**Gate 1 (dev block, 2020)**: block-bootstrap correlation(|ofi| among qualifying windows, trade return) —
must be POSITIVE and p<0.05.

**Gate 2 (dev block)**: sequential mean edge on the same qualifying trades, against a **0.5-point** materiality
floor (matching SSS/TTT's own convention for this short-horizon, tight-stop family).

**Gate 3 (validation block, 2026 Jan-May)**: same construction (frozen threshold), tested fresh.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 8 remaining. MNQ track: 97/105 before this trial, 98/105 after.
