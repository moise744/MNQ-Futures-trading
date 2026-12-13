# MNQ Phase 5 — Hypothesis HHHH: Large Single-Trade ("Block") Continuation

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new hypothesis

**The first MBO-based trial in the small-stop/1-minute family since Hypothesis UUU, and a genuinely different
construction from it.** UUU tested a **windowed aggregate** — buy-aggressor volume minus sell-aggressor volume,
summed over rolling 5-minute bins, predicting a net directional imbalance (found weak/wrong-signed,
`PHASE5_HYPOTHESIS_UUU_RESULTS.md`). This trial instead tests an **individual-event** signal: a single,
unusually large trade (top 1% of the dev block's own RTH trade-size distribution, a frozen threshold — not a
rolling window, not an aggregate) — genuinely distinct in kind, per RESEARCH_RULES.md 0.16's own multi-layer model
("institutional execution — large-order absorption, block trading" is named explicitly as its own mechanism
layer, separate from ordinary order-flow-imbalance microstructure).

**Named loser (0.6)**: participants unaware that an unusually large single trade just executed — a size well
outside the ordinary distribution for that instrument's own RTH session is a plausible signature of an
institutional or otherwise informed participant transacting with urgency, rather than the accumulation of many
small, uninformed retail orders. Slower participants who have not yet reacted to this print are on the other
side of the informed flow it represents.

**Why CONTINUATION, not reversion**: this is a different mechanism class from this session's own
"reversal-after-momentum" family (VVV/YYY/CCCC, all recurring geometric/statistical signals on the *price
series itself*) — a single large, genuine trade print is closer to the "informed order flow" story that OFI
research (UUU, and the earlier Discovery-phase daily-OFI work) has consistently framed as predicting
continuation, not reversion, even where the specific tested constructions haven't found significance. This
trial is not motivated by, and does not reuse, any of VVV/YYY/CCCC's own signals or already-seen results.

**Staleness gate acknowledgment**: "large prints move markets" is a well-known microstructure concept — tested
here with an appropriately low prior, using this project's own already-verified trade-tape extraction and
side-mapping (empirically confirmed correct in `mbo_order_flow_imbalance_evidence_gathering.py`'s own same-day
premise check), not re-derived.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ MBO trade tape, dominant outright instrument per day (reused verbatim from UUU's own
  already-verified `dominant_outright_instrument` / `extract_trade_tape_with_side`), RTH only (09:30–16:00 ET).
- **Trade-size threshold, frozen from dev-block-only data**: the 99th percentile of every individual RTH
  trade's own size across the entire dev block (2020 full year) — a single frozen absolute size value, applied
  unchanged to the validation block, matching this project's own established freeze-then-apply convention
  (SSS/GGGG's own range-ratio threshold, UUU's own |OFI| threshold).
- **Signal**: any individual trade whose own size is ≥ the frozen threshold.
- **Direction (reusing the already-verified side mapping verbatim)**: side=="BID" → buy-initiated → predict
  CONTINUATION up; side=="ASK" → sell-initiated → predict CONTINUATION down.
- **Entry**: at the OPEN of the next full 1-minute OHLCV bar after the large trade's own timestamp (avoiding
  same-bar lookahead) — matching this family's established convention.
- **Stop**: the low/high of the 1-minute bar containing the large trade itself (its low if long, its high if
  short) — small, natural, mechanism-derived, same convention as the rest of this family.
- **Exit**: whichever comes first — the stop is hit, or 10 minutes have elapsed since entry (same disclosed,
  non-tuned holding horizon used throughout this family).
- **Bet construction**: genuinely sequential (non-overlapping) — a qualifying large trade occurring within an
  already-open position's holding window is skipped, matching UUU's own sequential-exclusion convention.
- **Split**: dev block = full-year 2020 MBO (the only genuinely complete year this project's MBO corpus
  covers); validation block = 2026 Jan-May MBO (the only other period covered) — matching UUU's own already-
  established MBO-specific split, since the general OHLCV corpus's own 2020-2023/2024/2025 split does not apply
  to this data source. The 2025 one-shot OHLCV holdout remains permanently spent and is unrelated to this
  MBO-specific split.

## 3. Decision rule

Binary signal (qualifies or not), no threshold to freeze beyond the single dev-block-frozen size percentile.

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear this family's own **0.5-point**
materiality floor.

**Gate 3 (validation block, 2026 Jan-May, same frozen threshold)**: same construction — mean must be POSITIVE
and p<0.05.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 5 remaining. MNQ track: 110/115 before this trial, 111/115 after.
