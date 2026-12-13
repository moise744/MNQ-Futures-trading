# MBO Microstructure Track — Hypothesis Family #1: Order-Flow Pressure → Expected → Actual Price Response (Absorption / Confirmation)

**Status: NULL.** No cross-period-consistent evidence, on either real MBO order flow or the OHLC+volume BVC proxy, that "response strength given similarly extreme aggressive flow" predicts forward returns at 5/15/30-minute retail-accessible horizons. Real MBO shows no significant cell anywhere in either period. Incremental value over the already-owned BVC proxy: **none found** — if anything the proxy showed marginally more (still non-replicating) signal than real order-book data on this specific construction.

Script: `scripts/mbo_absorption_pressure_response_evidence_gathering.py`. Data cache: `reports/_mbo_cache/absorption_bins_2020.parquet`, `absorption_bins_2026.parquet`.

## 1. Hypothesis, pre-registered before results were seen

Owner directive (2026-09-24, "New Research Direction: MNQ Information & Microstructure Edge Discovery"): does the *relationship* between aggressive order flow and the resulting price move carry information beyond flow magnitude alone? Specifically: extreme aggressive flow that fails to move price as much as similar flow usually does (**absorption**, WEAK response) may predict something different from flow that produces a strong response (**confirmation**, STRONG response).

Both directions were tested with equal seriousness (Part II §II.6):
- **WEAK response** (absorption candidate): REVERSAL hypothesis — the flow's own direction is the losing side going forward (liquidity defended the level).
- **STRONG response** (confirmation candidate): CONTINUATION hypothesis — genuine information, the move continues.

## 2. Construction

RTH-only (09:30–16:00 ET), 5-minute non-overlapping bins. `signed_flow` = sum of aggressor-signed trade sizes per bin (real MBO, side='A'→ask-lifted→+, side='B'→bid-hit→−, verified convention). Top-decile |flow| bins define the extreme-flow population; within that population, bins are split into WEAK/MID/STRONG response terciles by |bar_return|. Forward return at 5/15/30-minute horizons, signed onto the triggering bin's own flow direction (positive = flow's own direction continues).

**Incremental-value test**: the identical construction run twice — once keyed on real-MBO `signed_flow`, once on `bvc_signed_flow` (Bulk Volume Classification, an OHLC+volume-only proxy already used elsewhere in this program, e.g. v22.160/224) — holding bins, horizons, and tercile logic identical, computed from the same underlying trades' own price/volume columns.

**Sampling, disclosed**: for tractability, 40 days were sampled from each period (2020: every 8th trading day; 2026: every 3rd trading day, given the shorter window), not the full corpus. This is a real limitation on statistical power beyond the already-disclosed small-effective-n problem below — a full-corpus run would give more bins but was not tractable in a single session alongside the parallel H_S overlay work.

## 3. Results — both periods reported independently, never pooled (MBO coverage gap, Part I §3: 2021–2025 missing)

| period | flow source | bucket | horizon | n | mean signed fwd return (pts) | p |
|---|---|---|---|---|---|---|
| 2020 | REAL_MBO | WEAK | 5m | 104 | +1.51 | 0.279 |
| 2020 | REAL_MBO | WEAK | 15m | 104 | +9.03 | 0.322 |
| 2020 | REAL_MBO | WEAK | 30m | 104 | +8.57 | 0.408 |
| 2020 | REAL_MBO | STRONG | 5m | 102 | +3.32 | 0.115 |
| 2020 | REAL_MBO | STRONG | 15m | 102 | −6.78 | 0.239 |
| 2020 | REAL_MBO | STRONG | 30m | 102 | **−15.14** | **0.058** |
| 2020 | BVC_PROXY | WEAK | 5m | 99 | +2.04 | 0.881 |
| 2020 | BVC_PROXY | WEAK | 15m | 99 | −6.22 | 0.598 |
| 2020 | BVC_PROXY | WEAK | 30m | 99 | −19.37 | 0.216 |
| 2020 | BVC_PROXY | STRONG | 5m | 99 | −1.69 | 0.877 |
| 2020 | BVC_PROXY | STRONG | 15m | 99 | −16.61 | 0.576 |
| 2020 | BVC_PROXY | STRONG | 30m | 99 | −7.92 | 0.852 |
| 2026 | REAL_MBO | WEAK | 5m | 98 | +1.26 | 0.662 |
| 2026 | REAL_MBO | WEAK | 15m | 98 | +2.18 | 0.640 |
| 2026 | REAL_MBO | WEAK | 30m | 98 | +0.38 | 0.902 |
| 2026 | REAL_MBO | STRONG | 5m | 99 | +2.86 | 0.630 |
| 2026 | REAL_MBO | STRONG | 15m | 99 | +4.64 | 0.600 |
| 2026 | REAL_MBO | STRONG | 30m | 99 | +7.71 | 0.564 |
| 2026 | BVC_PROXY | WEAK | 5m | 98 | +23.12 | 0.094 |
| 2026 | BVC_PROXY | WEAK | 15m | 98 | +18.18 | 0.386 |
| 2026 | BVC_PROXY | WEAK | 30m | 98 | +26.48 | 0.217 |
| 2026 | BVC_PROXY | STRONG | 5m | 101 | +12.17 | **0.035** |
| 2026 | BVC_PROXY | STRONG | 15m | 101 | +16.14 | 0.169 |
| 2026 | BVC_PROXY | STRONG | 30m | 100 | +15.02 | 0.211 |

Significance via moving block bootstrap (`block_bootstrap_mean`, block_size=5), per this project's own standing statistical toolkit (RESEARCH_RULES.md §14).

## 4. Interpretation

**Real MBO: no significant cell anywhere, in either period.** The closest is 2020 STRONG/30m (p=0.058, reversal-leaning — the opposite of the pre-registered "confirmation" continuation account). No REAL_MBO cell in 2026 comes remotely close (best p=0.564).

**The BVC proxy's one nominally-significant cell does not replicate — it is contradicted.** 2026 STRONG/5m clears p=0.035 (positive, continuation-leaning) on the proxy — but the identical cell in 2020 is −1.69 (p=0.877), essentially zero and wrong-signed. This is the exact "single-period significance, not confirmed — in fact contradicted — by the other available period" shape this project's own methodology has repeatedly classified NULL rather than MARGINAL (e.g. v19.20's sign-only lag-1 autocorrelation precedent): a single nominally-significant cell out of 24 tested is well within what pure multiple-testing chance would produce, and the sign instability across the two periods is itself evidence against a real, stable effect.

**Sign instability more broadly**: the STRONG bucket alone flips from reversal-leaning in 2020 (real MBO, −15.14 at 30m) to continuation-leaning in 2026 (real MBO, +7.71 at 30m; BVC, +12.17 to +16.14 across horizons). Neither the absorption/reversal nor the confirmation/continuation account holds consistently across both available periods.

## 5. Incremental-value verdict (the owner's own explicit requirement)

**No incremental value found.** Real order-flow data did not produce a cleaner, more significant, or more consistent signal than the already-owned OHLC+volume BVC proxy anywhere in this test — if anything, the one place either flow source came close to significance was on the *proxy*, not real MBO. For this specific construction (extreme-flow response-strength terciles, 5/15/30-minute horizons), a genuinely new order-book signal was not required to reach the same (null) conclusion the free proxy already gives.

This does **not** mean real order-flow data is generally useless in this program — the deeper order-book-depth overlay running in parallel (resting liquidity, fill-vs-cancel at a specific price level, replenishment) measures something the trade-tape/BVC comparison structurally cannot: actual resting liquidity, not just executed-trade direction. This result closes the *specific* trade-tape-vs-trade-tape-proxy comparison, not the whole track.

## 6. Classification

**NULL** (RESEARCH_RULES.md §23) — no meaningful evidence, on real MBO, at this horizon and construction. The one nominally-significant proxy cell is a single-period result actively contradicted by the other period, not escalated per the standing anti-cherry-picking discipline (§12).

## 7. Limitations, disclosed

- 40-day sample per period, not the full corpus (314 days in 2020, 129 in Jan–May 2026) — a genuine power limitation on top of the already-small effective n (~100 extreme-flow bins per cell after top-decile filtering and tercile splitting).
- 2020 and 2026 are never pooled and never treated as a two-gate development/validation pair — MBO's own coverage gap (2021–2025 missing) makes that structurally impossible; both are reported as independently-earned, non-overlapping evidence.
- 5/15/30-minute horizons and the top-decile/tercile split are choices made before any result was seen, but remain specific choices — not swept for robustness here, since nothing survived to justify that further work (Part I §12: no rescuing a null with post-hoc parameter search).
- This tests the *unconditioned*, general absorption/confirmation relationship — it does not rule out the mechanism being real but conditional on a specific market state (time of day, level proximity, volatility regime) not tested in this pass.
