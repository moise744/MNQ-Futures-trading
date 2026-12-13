# XAU/USD Weekend Gap Fill (Friday Close -> Monday Reopen)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.104)
**Purpose:** one of four candidates tried for an independent second XAU/USD-OHLC trial (to make `XAUUSD_ARLB1`'s own DSR calculation meaningful), per owner instruction. Budget-free Discovery-phase screen — not a pre-registered hypothesis.

## 1. Construction

The weekend gap-fill construction already tested on MNQ (v22.43, NULL for the weekend-specific subset), never before tested on XAU/USD. Gap = log(Monday's own NY-session open) − log(the immediately preceding Friday's own NY-session close), located by exact calendar-date arithmetic (Monday − 3 days) rather than index position, since the corpus tags a thin, single-print Sunday 17:00 ET reopen tick with its own calendar date — the row immediately preceding a Monday in the daily index is that Sunday stub, not the real Friday. Forward return = Monday's own NY-session close vs. open, signed onto the NEGATIVE of the gap (positive = confirms gap-fill/reversion). Causality verified by construction: the gap is fully known and fixed the moment Monday's own session opens. `scripts/xauusd_weekend_gap_fill_evidence_gathering.py`, `scripts/xauusd_weekend_gap_fill_replication_by_year.py`. Standard dev 2020-2022/validation 2023-2025 split.

## 2. Result — pooled two-block test

| Block | n Mondays | mean | p |
|---|---|---|---|
| Dev | 155 | −0.000073 | 0.8200 (not significant) |
| Validation | 154 | −0.001656 | **0.0007 (SIGNIFICANT)** |

Both blocks lean the SAME direction — CONTRADICTS gap-fill (i.e., gap-and-go/continuation) — but development shows essentially no effect while validation is decisively significant. This is precisely the dev-insignificant/validation-significant asymmetry RESEARCH_RULES.md Part I §10 flags as suspicious, requiring an immediate year-by-year replication check before any conclusion is drawn.

## 3. Year-by-year replication (required per Part I §10)

| Year | n | mean | p | Lean |
|---|---|---|---|---|
| 2020 | 52 | +0.000431 | 0.8627 | gap-fill (dissents) |
| 2021 | 52 | −0.000456 | 0.5360 | gap-and-go |
| 2022 | 51 | −0.000195 | 0.7453 | gap-and-go |
| 2023 | 50 | −0.000802 | 0.4360 | gap-and-go |
| 2024 | 52 | −0.001812 | **0.0040** | gap-and-go, SIGNIFICANT |
| 2025 | 52 | −0.002320 | **0.0133** | gap-and-go, SIGNIFICANT |

5 of 6 years lean gap-and-go (only 2020 dissents), but only the two most recent years (2024, 2025 — gold's own sustained bull-market period) are individually significant. The pooled validation-block significance traces substantially to these two recent years rather than being evenly distributed across the validation block's own three years — the same "pooled significance concentrates in a subset of years" pattern this program has repeatedly documented and calibrated against (v19.30's own placebo diagnostic: six independent yearly checks at α=0.05 have a ~26.5% chance of showing at least one nominally significant year by chance alone; here 2/6 are individually significant, modestly above that baseline but not decisively so).

## 4. Classification

**MARGINAL** — a real, sign-consistent (5/6 years) lean toward continuation, but concentrated in the two most recent years rather than reproduced evenly, and development shows no effect at all pooled. Does not clear the two-gate standard cleanly enough to serve as a qualifying, well-corroborated second XAU/USD-OHLC trial. Not registered. A plausible, undefended reading (not tested further, per Part I §12's anti-post-hoc-rescue discipline): 2024-2025's own unusually strong, sustained directional gold rally may simply have produced more week-over-week continuation generally, a regime-specific effect rather than a structural weekend-gap mechanism.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
