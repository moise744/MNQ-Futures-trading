# XAU/USD — The Leverage Effect: An Independent Test on Gold

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.62)
**Status:** Discovery-phase screen, Question A (magnitude) only (RESEARCH_RULES.md §6). Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_leverage_effect_evidence_gathering.py`

## 1. Motivation

An independent test, on a structurally different instrument, of the leverage effect already decisively confirmed on MNQ (v22.39: all 18 test cells significant and correctly signed). Unlike `MNQ_CAA1`'s own microstructure-specific mechanism (which failed to transfer to gold, v22.38), the leverage effect is a general, structural financial-markets phenomenon — a reasonable prior that it is more likely to replicate across instruments than an instrument-specific price-level mechanism. Not assumed to transfer — built and tested entirely fresh on XAU/USD's own data.

## 2. Construction

Identical design to the MNQ version (v22.39): NY-session-only, past return = signed 30-minute log return, forward realized volatility over 5/10/15 minutes, magnitude terciles computed per block, negative- vs. positive-signed subsets compared via `block_bootstrap_difference`. Standard dev 2020-2022 / validation 2023-2025 split.

## 3. Results

| Block | Horizon | Small | Medium | Large |
|---|---|---|---|---|
| Dev | 5m | −0.000001 (p=0.735, opposite) | +0.000009 (**p=0.012**) | +0.000036 (**p=0.0000**) |
| Dev | 10m | −0.000000 (p=0.920, opposite) | +0.000008 (**p=0.032**) | +0.000034 (**p=0.0000**) |
| Dev | 15m | +0.000001 (p=0.878) | +0.000008 (p=0.070) | +0.000032 (**p=0.0000**) |
| Val | 5m | −0.000000 (p=0.961, opposite) | +0.000004 (p=0.223) | +0.000045 (**p=0.0000**) |
| Val | 10m | −0.000002 (p=0.633, opposite) | +0.000004 (p=0.220) | +0.000042 (**p=0.0000**) |
| Val | 15m | −0.000004 (p=0.480, opposite) | +0.000004 (p=0.258) | +0.000038 (**p=0.0000**) |

(Sample sizes are large throughout: ~40,000 per side for small tercile, ~80,000–90,000 per side for medium/large.)

## 4. Interpretation

**A genuine, but only partial, replication — decisively confirmed for large moves, absent for small ones.** The large-magnitude tercile shows a fully decisive leverage effect: **all 6 cells (3 horizons × 2 blocks) significant at p=0.0000**, the same order of confirmation strength as MNQ's own result. The small tercile shows no effect in either block at any horizon (and leans, non-significantly, the opposite way). The medium tercile is mixed — significant at two of three development horizons, not significant anywhere in validation.

**This differs from the MNQ result in an informative way.** On MNQ, all three magnitude terciles showed the effect (18 of 18 cells significant). On XAU/USD, the effect is real but concentrated specifically in large moves — suggesting the leverage-effect mechanism (whether a financial-leverage account or a volatility-feedback account) may operate at a different threshold, or with different strength, on gold than on an equity index future. This is a genuinely useful piece of cross-instrument evidence, obtained the right way: independently tested, not assumed to transfer, and honestly reported as a partial rather than full match.

**Classified PROMISING/EXPLORATORY for the large-magnitude subset specifically — not established for the small/medium subsets.** Explicitly Question A (magnitude) only; makes no directional claim.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
