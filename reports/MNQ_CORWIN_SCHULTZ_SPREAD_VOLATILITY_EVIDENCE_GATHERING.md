# MNQ Corwin-Schultz Spread Magnitude Classifier — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.293)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **PROMISING/EXPLORATORY for magnitude, decisively — a genuine two-gate pass, genuinely incremental over Roll's own estimator (r²=0.054).**

## 1. Motivation

A second, genuinely fresh, academically-grounded, OHLC-ONLY (no volume needed) microstructure estimator, distinct from Roll's own implied spread (v22.290-291, decisively validated): the Corwin & Schultz (2012) high-low spread estimator ("A Simple Way to Estimate Bid-Ask Spreads from Daily High and Low Prices," *Journal of Finance*). Roll's estimator uses the serial covariance of consecutive price CHANGES; Corwin-Schultz instead uses the RATIO of high-low RANGES over two consecutive periods, exploiting the fact that a period's own range reflects both true price variance AND the bid-ask bounce, while variance scales with the interval length but the bounce component does not — a genuinely different theoretical mechanism and data input, even though both are classical OHLC-only spread estimators.

**Mechanism (Question A/magnitude only)**: identical "coiled spring" account already used for Roll's estimator. A secondary, explicitly disclosed question: does this estimator add genuinely incremental information beyond Roll's own already-validated one, or is it largely redundant?

## 2. Construction

`scripts/mnq_corwin_schultz_spread_volatility_evidence_gathering.py`. RTH-only, pure OHLC. Standard Corwin-Schultz 2-period estimator (β from summed squared log high-low ratios over 2 consecutive bars, γ from the 2-bar combined high-low ratio, α and the implied spread derived per the published formula), computed per-day, shifted to be strictly causal (no lookahead). Terciled within each block; target = forward realized volatility at 5/10/15-minute horizons. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a decisive two-gate pass

| Block | Horizon | high_mean | low_mean | diff | p |
|---|---|---|---|---|---|
| Development | 5m | 0.000560 | 0.000453 | +0.000107 | **0.0000 (SIG)** |
| Development | 10m | 0.000583 | 0.000480 | +0.000104 | **0.0000 (SIG)** |
| Development | 15m | 0.000594 | 0.000490 | +0.000104 | **0.0000 (SIG)** |
| Validation | 5m | 0.000442 | 0.000377 | +0.000065 | **0.0000 (SIG)** |
| Validation | 10m | 0.000458 | 0.000398 | +0.000060 | **0.0000 (SIG)** |
| Validation | 15m | 0.000463 | 0.000408 | +0.000055 | **0.0000 (SIG)** |

Both blocks decisively significant at all 3 horizons, on very large samples (n≈98,000-114,000 per tercile per block, n≈296,000-297,000 bars total per block).

## 4. Redundancy check against Roll's own implied-spread classifier (v22.290)

`scripts/mnq_corwin_schultz_roll_redundancy_check.py`: correlation between the two estimators, full 2020-2025 pooled sample (n=564,340): **r=0.2331, r²=0.0543** — genuinely low overlap (~5.4% shared variance), despite both being classical OHLC-only spread estimators. Corwin-Schultz adds substantially incremental information, not a redundant restatement of Roll's own measure.

## 4b. Directional companion test — NULL, consistent sign but no significance

`scripts/mnq_corwin_schultz_direction_evidence_gathering.py`, matching this program's own established diligence pattern (every strong magnitude classifier gets a directional companion test, e.g. Roll's own spread v22.292). Pre-registered expectation disclosed up front: the magnitude finding was expected not to imply a directional one.

| Block | Horizon | n | mean_ret | p |
|---|---|---|---|---|
| Development | 5m | 29,667 | +0.000021 | 0.3193 (ns, up) |
| Development | 10m | 29,667 | +0.000020 | 0.5773 (ns, up) |
| Development | 15m | 29,667 | +0.000012 | 0.8193 (ns, up) |
| Validation | 5m | 29,554 | +0.000013 | 0.4653 (ns, up) |
| Validation | 10m | 29,554 | +0.000028 | 0.3873 (ns, up) |
| Validation | 15m | 29,554 | +0.000049 | 0.2733 (ns, up) |

No cell approaches significance, though all 6 cells lean UP consistently (unlike Roll's own directional companion, v22.292, which flipped sign between blocks) — a mild, non-significant texture, not escalated. The magnitude finding (§3-4) is unaffected.

## 5. Classification

**PROMISING/EXPLORATORY for magnitude, decisively** — a genuine two-gate pass using a second, genuinely novel and largely-independent OHLC-only liquidity estimator. Question A only, no directional claim (not yet tested — a directional companion test is a reasonable next step, matching the pattern already applied to Roll's own estimator).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
