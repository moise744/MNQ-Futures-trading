# XAUUSD_ARLB1 Asian-Range Filter — Causal-Threshold Verification

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.229)
**Status:** Verification work on an already-diligenced Stage 2 entry filter. Not a new hypothesis, no variant budget consumed (XAU/USD-OHLC ledger unaffected, 1/60 used).

## 1. Motivation

Extends `MNQ_CAA1`'s own analogous catch (v22.227-228) to `XAUUSD_ARLB1`'s own filter. The base construction (`find_breakouts`) was already confirmed genuinely causal at v22.101 — it uses only the same-day, already-complete Asian session's own high/low, no whole-block statistic at all. The Asian-range FILTER, however, uses the identical whole-block-quantile pattern found on the MNQ side: `threshold_lo = events["asian_ratio"].quantile(1/3)` — a single number from the entire dev or validation block's own event population. `asian_ratio` itself is already causal; only the tercile cutoff applied to it was not.

## 2. Construction

`scripts/xauusd_arlb1_asian_filter_causal_verification.py`. Replaces the whole-block tercile with a genuinely causal trailing rolling quantile of the full daily `asian_ratio` series (60/90/120-day windows), applied to the NARROW subgroup at all three registered horizons (15/30/60m).

## 3. Result — decisive, every single cell significant

| Window | Block | n | 15m p | 30m p | 60m p (registered horizon) |
|---|---|---|---|---|---|
| 60-day | Development | 390 | 0.0000 | 0.0000 | **0.0000** |
| 60-day | Validation | 413 | 0.0000 | 0.0000 | **0.0000** |
| 90-day | Development | 366 | 0.0007 | 0.0007 | **0.0007** |
| 90-day | Validation | 408 | 0.0027 | 0.0000 | **0.0000** |
| 120-day | Development | 356 | 0.0007 | 0.0000 | **0.0020** |
| 120-day | Validation | 399 | 0.0020 | 0.0007 | **0.0000** |

**All 18 cells (3 windows × 2 blocks × 3 horizons) are significant, with no exceptions whatsoever** — an even more decisive result than the analogous MNQ_CAA1 filter check (which had one near-miss out of 18). Sample sizes (356–413) are comparable to the original within-block-tercile construction (317–321).

## 4. Interpretation

Combined with the already-confirmed causal base construction (v22.101), **both of `XAUUSD_ARLB1`'s own live-relevant components (the breakout/fade event detection and its own Asian-range entry filter) are now confirmed fully causally implementable**, with a cleaner result than the MNQ side. A genuine live decision function for this candidate can be built entirely from trailing rolling windows, with no expected loss of edge relative to the research-only whole-block-quantile convention. `XAUUSD_ARLB1_FINAL_CONSOLIDATED_REPORT.md` updated (new §3c note) to record this finding.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — verification work on an already-diligenced Stage 2 filter, not a new hypothesis test.
