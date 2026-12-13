# MNQ — Surprise-Conditioned Extreme-Move Reversal (Book-Grounded ACTIVE Direction #1)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.2)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC ledger, 0/60 used throughout).
**Script:** `scripts/mnq_surprise_conditioned_extreme_move_evidence_gathering.py`

## 1. Motivation and book grounding

Directly implements RESEARCH_RULES.md §25's book-grounded ACTIVE direction #1, distilled from `books/trades-quotes-and-prices/TQP_SYNTHESIS_AND_RESEARCH_DIRECTIONS.md` (§2 item 4, §3.2). "Asymmetric dynamical liquidity" means the market's own most-expected next outcome carries the smallest impact — a genuine surprise carries more. This motivates re-conditioning an already-tested event class (Phase A screen 1's extreme-move-reversal construction, v19.1, MARGINAL) by a causal "expectedness" proxy, rather than sampling yet another fresh, unrelated construction.

Deliberately **not** the same conditioning variable as v19.14 (Phase D, MARGINAL) — that screen already split this identical base mechanism by the *level* of trailing realized volatility. This screen instead splits by *directional* consistency with the immediately preceding local trend, a genuinely distinct dimension, to avoid quietly re-running already-closed work under a new name (Part I §12).

## 2. Pre-registered hypothesis

Stated before any result was seen: the reversal tendency should be more pronounced and more replicable in the **AGAINST-TREND** subset (the extreme move contradicts the preceding 30-minute local trend — a genuine surprise) than in the **CONFIRMS-TREND** subset (the extreme move extends the preceding local trend — an outcome the market's own recent order flow had already partly signalled, and which per the book's own account should carry less forward information). Both subsets reported in full regardless of outcome (Part I §12). Explicitly not a rescue of v19.1's own already-reported result, which stands unchanged.

## 3. Construction

Reuses v19.1's own `to_rth`/`build_signal` verbatim (Part II §II.8). Adds a causal trend-context variable: the sign of the cumulative return over the 30 minutes immediately preceding the extreme move's own 5-minute measurement window (`t-35` to `t-5`, non-overlapping by construction with the move's own `t-5` to `t`). A move CONFIRMS the trend if its own sign matches this preceding context, and goes AGAINST it otherwise. Same top/bottom-decile extreme-move definition, same dev 2020-2022/validation 2023-2025 split, same forward horizons (5/10/15m) as v19.1.

## 4. Results

| Block | Subset | n | 5m r (p) | 10m r (p) | 15m r (p) |
|---|---|---|---|---|---|
| Dev | CONFIRMS trend | 30,073 | −0.0282 (**0.0087**) | −0.0254 (0.0613) | −0.0213 (0.1567) |
| Dev | AGAINST trend (surprise) | 29,357 | −0.0489 (**0.0000**) | −0.0481 (**0.0033**) | −0.0388 (**0.0033**) |
| Val | CONFIRMS trend | 29,581 | +0.0008 (0.9820) | +0.0007 (0.9500) | −0.0022 (0.9953) |
| Val | AGAINST trend (surprise) | 29,696 | −0.0168 (0.2413) | −0.0062 (0.6500) | −0.0024 (0.8473) |

**Development cleanly confirms the pre-registered hypothesis**: the surprise (against-trend) subset is significant at all three horizons with larger point estimates (r=−0.039 to −0.049) than the confirms-trend subset, which is significant only at 5m (r=−0.028) and fades to non-significance by 15m (r=−0.021, p=0.157).

**Validation fades to non-significance in both subsets**, the same recurring shape as the underlying v19.1 screen and most of this program's own record — but with one genuine, honestly-reported point of contrast: **the surprise subset stays correctly (negatively) signed at all three validation horizons**, while the **confirms-trend subset loses even directional consistency**, flipping to a (non-significant) positive sign at 5m and 10m. This is not a "both fade equally" null — the two subsets behave visibly differently in validation, in the direction the pre-registered hypothesis predicted, even though neither clears conventional significance.

## 5. Interpretation

This is the most partially-encouraging of the three book-grounded directions run so far, without overstating it: it does **not** clear the two-gate standard (validation is not significant in either subset), so it is not escalated to PROMISING/EXPLORATORY or beyond, and it is explicitly not a rescue of v19.1's own MARGINAL classification, which stands unchanged. But unlike direction #3 (which saw its own regime ordering flip outright between blocks), this screen's own subset ordering — surprise stronger than confirms-trend — is preserved in *direction*, if not magnitude/significance, across both blocks. That is a genuinely different, slightly more favorable shape than most of this program's own conditioning attempts, and is consistent (not proof) with the book's own asymmetric-dynamical-liquidity account: a move that contradicts the market's own recently-revealed local expectation appears to carry somewhat more, and somewhat more durable, forward information than one that merely extends it.

**Classified MARGINAL** — real, theory-consistent development evidence with a directionally-preserved (if not significant) validation echo; the underlying v19.1 candidate's own classification is unaffected.

## 6. Next step

The last book-grounded direction, #4 (a volume-weighted candle-body-location proxy for queue imbalance, explicitly pre-registered as likely to replicate the already-NULL v19.3 rejection-candle screen), remains untested, alongside the two originally-untested ACTIVE-list items (absorption near objectively defined levels, a swing-point-based sweep variant).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
