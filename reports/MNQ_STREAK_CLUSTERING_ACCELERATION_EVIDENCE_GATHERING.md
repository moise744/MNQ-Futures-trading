# MNQ — Streak Continuation Conditioned on Clustering-Ratio Acceleration

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.19)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial; this screen adds none).
**Script:** `scripts/mnq_streak_clustering_acceleration_evidence_gathering.py`

## 1. Motivation

A genuinely fresh mechanism-inventory angle, distinct from every screen tried this session. The book's own "market-maker panic" account (Ch. 22 of *Trades, Quotes and Prices*) describes a self-reinforcing continuation mechanism: a run of same-direction moves creates anxiety for opposing-side liquidity providers, who withdraw, accelerating the very move that spooked them — structurally the opposite of the ordinary tit-for-tat resilience this program's other conditioning attempts have mostly probed (which favors fade). This motivates a directly different test: does a same-direction streak's own forward-return profile depend on whether market activity is currently *accelerating* (rising clustering ratio), as opposed to merely being at an elevated *level* (already tested, unconditionally in v19.2 and by level in v22.2/v22.5/v22.19)?

## 2. Pre-registered hypothesis

Stated before any result was seen: streaks (reusing Phase A screen 2's own construction, v19.2, MARGINAL when tested unconditionally) should show a more continuation-leaning (or at least less reversal-leaning) forward-return profile when clustering ratio is **rising** (compared to its own value 10 bars earlier) than when it is flat or falling during the same streak. Not a rescue of v19.2's own classification, which stands unchanged.

## 3. Construction

Reuses Phase A screen 2's own `to_rth`/`build_signal` verbatim (streak length 4, the strongest cell in that screen's own original result). Adds a causal clustering-ratio-acceleration indicator: `cr_rising = clustering_ratio > clustering_ratio.shift(10)`. Same dev 2020-2022/validation 2023-2025 split.

## 4. Results

| Block | Subset | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Dev | RISING | 8,334 | −0.000036 (p=0.0300) | −0.000053 (p=0.0280) | −0.000063 (p=0.0307) |
| Dev | FLAT/FALLING | 9,281 | −0.000036 (p=0.0060) | −0.000043 (p=0.0280) | −0.000029 (p=0.233) |
| Val | RISING | 8,007 | −0.000003 (p=0.875) | +0.000002 (p=0.901) | −0.000009 (p=0.711) |
| Val | FLAT/FALLING | 8,930 | +0.000009 (p=0.442) | +0.000026 (p=0.120) | +0.000033 (p=0.099) |

## 5. Interpretation

**The pre-registered hypothesis is not supported.** In development, both subsets are reversal-leaning with nearly identical magnitudes — the RISING subset is not meaningfully more continuation-leaning than FLAT/FALLING; if anything it is slightly *more* reversal-leaning at the 15-minute horizon, the opposite of what was predicted, though the gap between the two subsets is small relative to their own confidence intervals. In validation, neither subset is significant anywhere, and the FLAT/FALLING subset actually leans (weakly, non-significantly) more continuation-favoring than RISING — again opposite the predicted direction, though within noise.

This screen also incidentally reproduces v19.2's own base finding: development shows a real, mostly-significant reversal lean for streak-4 (matching that screen's own original, unconditioned MARGINAL result), which fades to near-zero in validation — not new information, simply confirming the base rate this conditioning attempt was applied to.

**Classified NULL for the pre-registered conditioning hypothesis.** The "market-maker panic" acceleration mechanism, at least in this specific operationalization (a 10-bar-lagged rising/falling comparison of the clustering ratio), does not discriminate streak continuation from streak reversal. This does not itself falsify the book's own qualitative account — only that this particular measurement of "acceleration" fails to isolate it. Does not alter v19.2's own MARGINAL classification, which stands unchanged.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
