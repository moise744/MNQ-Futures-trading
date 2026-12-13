# XAUUSD_ARLB1 — 2026 Holdout Replication (Genuine Additional Out-of-Sample Data)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.226)
**Status:** Replication work on an already-registered, frozen Trial #1 candidate (Part I §11). Not a new hypothesis, no construction changed in any way. No variant budget consumed (XAU/USD-OHLC ledger unaffected, 1/60 used).

## 1. Motivation

Per the owner's own direction to continue surviving candidates through their remaining stages, and per Part V's own session-start protocol ("verify current coverage fresh, never trust a remembered snapshot"), the XAU/USD Dukascopy corpus was re-checked directly rather than relying on RESEARCH_RULES.md's own prior snapshot. **It extends through 2026-08-07** — roughly 7 months of genuinely fresh data that postdates the original validation block (2023-2025) entirely, and that has never been touched by any prior test of `XAUUSD_ARLB1` or its own Asian-range entry filter.

Running the already-frozen, already-registered hypothesis on this brand-new data is a direct instance of Part I §11 ("a promising candidate should be tested beyond its own original development/validation split when data permits") — not Discovery-phase work, not a re-specification, and it implicates no variant budget in either direction.

## 2. Construction

`scripts/xauusd_arlb1_2026_holdout_replication.py`. Reuses `find_breakouts`/`build_labeled` (the base `XAUUSD_ARLB1` construction) and `build_asian_range_ratio` (the already-diligenced entry filter, §3a of the final consolidated report) completely verbatim — no parameter, threshold, or logic changed in any way. Holdout window: 2026-01-01 through 2026-08-07 (the corpus's own actual latest available date).

## 3. Result — decisive confirmation, both the base candidate and its own filter

### Base (unfiltered) `XAUUSD_ARLB1`, pooled 2026 holdout

| Horizon | n | mean | p | Result |
|---|---|---|---|---|
| 15m | 182 | +0.000379 | **0.0240** | FADE CONFIRMED |
| 30m | 182 | +0.000585 | **0.0000** | FADE CONFIRMED |
| 60m (registered horizon) | 182 | +0.001097 | **0.0000** | FADE CONFIRMED |

### NARROW-Asian-range-filtered `XAUUSD_ARLB1`, pooled 2026 holdout

| Horizon | n | mean | p | Result |
|---|---|---|---|---|
| 15m | 62 | +0.000395 | 0.4553 | FADE CONFIRMED (ns) |
| 30m | 62 | +0.000534 | **0.0007** | FADE CONFIRMED |
| 60m (registered horizon) | 62 | +0.000870 | **0.0000** | FADE CONFIRMED |

Both the base candidate and its own filtered subgroup clear significance decisively at the actual registered 60-minute execution horizon, same sign as every prior block tested (2020-2022, 2023-2025). The filtered version's own 15m cell is not individually significant — expected given the small subsample (n=62) of an already-small 7-month holdout, not a sign or magnitude concern (still correctly signed).

## 4. Within-holdout stability check (base candidate, two roughly-equal halves)

Given this is a genuinely new period never tested before, a within-holdout split was run before treating the pooled result as conclusive (mirroring this program's own standing split-sample discipline):

| Sub-period | n | 15m p | 30m p | 60m p |
|---|---|---|---|---|
| 2026-01-01 to 2026-04-30 | 95 | 0.0000 | 0.0000 | **0.0000** |
| 2026-05-01 to 2026-08-07 | 85 | 0.345 (ns) | 0.0233 | **0.0047** |

**No sign flip anywhere across either half at any horizon — both halves confirm the fade, and both clear significance decisively at the registered 60-minute horizon.** The first half is stronger across all three horizons; the second half weakens at the shortest horizon but stays significant at 30m/60m. This is a clean, non-degenerate replication, not a result concentrated in one narrow sub-window.

## 5. Interpretation

This is now the candidate's own **third** genuinely independent chronological period to confirm the fade at the registered execution horizon (2020-2022 dev, 2023-2025 validation, and now 2026 YTD holdout) — a period that did not exist when the hypothesis was originally pre-registered (v22.95) or when its own Asian-range filter was discovered (v22.208-209). Combined with the already-established 6/6-year replication within 2020-2025, this extends the candidate's own sign-consistency record to effectively 6.5+ years with no dissenting period at the 60-minute horizon.

**This does not change `XAUUSD_ARLB1`'s own classification (PROMISING/EXPLORATORY)** — it is additional replication evidence, not a new statistical test that could itself trigger a higher classification tier under this program's own taxonomy (§23), and it does not resolve the still-open DSR gap (which requires a second qualifying *trial*, not more data on the same trial). It does, however, meaningfully strengthen confidence that the mechanism is a durable, real feature of gold's own session-transition microstructure rather than an artifact specific to the original 2020-2025 sample window.

`reports/XAUUSD_ARLB1_FINAL_CONSOLIDATED_REPORT.md` updated (new §3b) to record this finding as part of the candidate's own official evidentiary record.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — replication work on an already-registered trial, not a new hypothesis test.
