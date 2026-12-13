# MNQ — Dollar Index (DTWEXBGS) Day-Over-Day Change → Forward Direction

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.91)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_dollar_index_change_direction_evidence_gathering.py`

## 1. Motivation

The Dollar Index (DTWEXBGS) day-over-day change construction just tested on XAU/USD (v22.90, NULL), applied to MNQ directly — completing the cross-instrument comparison already done for the real-yield variable (v22.87 MNQ, v22.89 XAU/USD).

## 2. Mechanism (named loser, Part II §II.6)

**Negative/pressure account**: a stronger dollar pressures large multinational tech companies' own overseas earnings once translated back to USD (the Nasdaq-100 is heavily weighted toward multinational technology firms with substantial non-USD revenue) — a real, if less direct, channel than gold's own mechanical USD-denomination relationship. A contrarian/already-priced-in account tested with equal seriousness — dollar strength is also often a "risk-off" signal correlated with, not causing, equity weakness, so even the sign is genuinely debated.

## 3. Construction

Identical to the XAU/USD version — DTWEXBGS's own 1-day-lagged day-over-day change vs. MNQ's own forward 1/3/5-trading-day RTH close-to-close return, signed onto the NEGATIVE of the dollar-index change's own direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Dev | 1d | 775 | +0.000973 | 0.0647 (confirms) |
| Dev | 3d | 775 | +0.000957 | 0.2433 (confirms) |
| Dev | 5d | 775 | +0.000784 | 0.4627 (confirms) |
| Val | 1d | 772 | −0.000321 | 0.3640 (contradicts) |
| Val | 3d | 770 | +0.000351 | 0.6113 (confirms) |
| Val | 5d | 768 | +0.000628 | 0.5233 (confirms) |

## 5. Interpretation

**A clean-enough null, disclosed honestly with its own near-miss.** No cell reaches significance — development's own 1-day horizon comes closest (p=0.0647, just above the conventional threshold). 5 of 6 cells lean the same direction (confirming the negative/pressure account), with only validation's own 1-day cell weakly contradicting it — a reasonably, though not perfectly, sign-consistent picture, but with no cell individually significant in either block.

**Classified NULL** — a near-miss worth disclosing honestly (Part VI), but without at least one significant cell this does not clear even the MARGINAL bar this program has applied to other real-effect-but-fading candidates. Combined with XAU/USD's own dollar-index null (v22.90, genuine sign flip), the dollar-index-change variable shows no clear directional relationship on either instrument at this short daily-change frequency.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
