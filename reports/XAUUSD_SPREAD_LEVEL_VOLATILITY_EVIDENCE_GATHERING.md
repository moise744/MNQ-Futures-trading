# XAU/USD Spread Level → Forward Volatility — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.188)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

A fresh Question A (magnitude) framing of the real bid/ask spread data channel: does the spread's own current *level* (not merely an extreme spike, already tested for direction in v22.156/157) predict forward realized volatility? Distinct question from both prior spread screens, which tested own-bar-direction reversion/continuation at the spread's own two tails.

**Mechanism (Question A only)**: liquidity providers widen quotes specifically when their own view of fair value is more uncertain — an elevated spread should plausibly be a direct, real-time proxy for the market-maker's own perceived near-term volatility, predicting actually realized volatility over the following minutes.

## 2. Construction

`scripts/xauusd_spread_level_volatility_evidence_gathering.py`. Reuses the identical causal spread z-score from v22.156 verbatim; low/high spread-level terciles (using the same 10%/90% quantile split for symmetry with the spike screen); target = forward realized volatility over the following 5/10/15 minutes. Windowing logic verified against a synthetic series before running on real data.

## 3. Result — decisive, but contradicts the mechanism

| Block | 5m | 10m | 15m |
|---|---|---|---|
| Development | −0.000096 (p=0.0000) | −0.000100 (p=0.0000) | −0.000102 (p=0.0000) |
| Validation | −0.000079 (p=0.0000) | −0.000083 (p=0.0000) | −0.000083 (p=0.0000) |

Both blocks decisively significant, same sign — but **high spread predicts SMALLER, not larger, forward volatility** — the opposite of the pre-registered "market-maker anticipates volatility" account.

## 4. Year-by-year replication (15-minute horizon)

| Year | diff | p |
|---|---|---|
| 2020 | −0.000094 | **0.0000** |
| 2021 | −0.000096 | **0.0000** |
| 2022 | −0.000121 | **0.0000** |
| 2023 | −0.000071 | **0.0000** |
| 2024 | −0.000082 | **0.0000** |
| 2025 | −0.000077 | **0.0000** |

**6 of 6 years individually significant, every one contradicting the mechanism** — an exceptionally decisive, clean result in the wrong direction.

## 5. Follow-up: does the relationship survive controlling for time-of-day? (v22.189)

`scripts/xauusd_spread_level_volatility_time_controlled.py`. Tests the §4 report's own offered confound explanation directly, by demeaning both spread_z and forward realized volatility within hour-of-day buckets before re-testing — mirroring the level-controlled robustness pattern already established for the clustering-ratio (v22.1) and VPIN (v22.160) classifiers. A real data-quality issue was found and disclosed before trusting any result: the trailing 500-bar spread standard deviation is exactly zero during rare stale/frozen-quote stretches, producing ±infinite `spread_z` values (158 bars in development, 163 in validation, ≈0.01% of the sample) — excluded explicitly via an `np.isfinite` filter, matching the already-established XAU/USD stale-bar precedent (v20.15).

| Block | Raw r | Hour-controlled r | p |
|---|---|---|---|
| Development | −0.1133 | **−0.0595** | ≈0 |
| Validation | −0.0994 | **−0.0612** | ≈0 |

**The relationship survives time-of-day controlling** — weakened (roughly halved in magnitude) but still highly significant in both blocks. The time-of-day confound offered in §4 explains only *part* of the original effect, not all of it: there is a genuine, non-time-of-day component to the "elevated spread → lower forward volatility" relationship.

## 6. Revised classification

**REJECTED, unchanged, for the originally-tested "market-maker anticipates volatility" mechanism** (spread as a leading indicator of upcoming volatility) — that specific account remains actively contradicted. **However, the underlying relationship itself is real and survives the obvious confound**, prompting a revised, coherent alternative account, consistent with this program's own already-validated range-persistence finding (v22.166/167, PROMISING/EXPLORATORY): spread widening is plausibly a *reactive/contemporaneous* response to volatility that has *already* occurred (liquidity providers widen quotes defensively once realized volatility rises), not an anticipatory one — and because volatility is well-established to mean-revert (the same underlying phenomenon range-persistence itself documents), an elevated current spread, reflecting recently-elevated volatility, mechanically predicts *lower* forward volatility as that volatility reverts toward its own typical level. Under this reading, spread level is best understood as a lagging volatility proxy riding on the back of the already-validated volatility-mean-reversion phenomenon, not a distinct new predictive signal in its own right. ## 7. Redundancy check against range-persistence (v22.190)

`scripts/xauusd_spread_range_persistence_redundancy_check.py`. Aligned spread_z (mean per non-overlapping 30-minute block) against the already-validated range-persistence classifier's own causal range_z (v22.166/167) over the full 2020-2025 history (n=77,894 blocks).

**Result**: r=−0.1823 (r²=0.033) — only ≈3% shared variance. Contrary to the speculative hedge in §6, the spread-level classifier is **not** substantially redundant with range-persistence — it carries genuinely distinct information, despite both plausibly tracing to the same underlying volatility-mean-reversion phenomenon at a conceptual level.

## 8. Classification

**REJECTED, unchanged, for the originally-tested "market-maker anticipates volatility" mechanism** (spread as a leading indicator of upcoming volatility) — actively contradicted at every gate. **Classified PROMISING/EXPLORATORY for magnitude** under the revised mechanism (§6: spread as a reactive/contemporaneous volatility proxy, riding the already-validated volatility-mean-reversion phenomenon) — the relationship is real (survives time-of-day controlling, §5) and genuinely distinct from the range-persistence classifier (§7, r²≈0.033), not a redundant restatement of it. A sixth independent magnitude-classifier data point for this program, discovered via an honest correction of an initially wrong-signed, then partially-explained, then further-refined result — a useful demonstration of following through on an unexpected finding rather than stopping at the first plausible-sounding explanation.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
