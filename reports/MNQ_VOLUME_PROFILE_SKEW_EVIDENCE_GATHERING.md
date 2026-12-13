# MNQ Daily Volume-Profile Skew — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.377)
**Track:** Track B, autonomous continuation (fresh base mechanism)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1` entirely untouched.

## 1. Motivation

A genuinely fresh construction never tested in this program: whether a day's own traded volume concentrates in the UPPER or LOWER half of that day's own RTH high-low range predicts the FOLLOWING day's own direction. Distinct from every prior volume-profile construction: POC (v22.47/322, a single peak bucket's own LOCATION relative to a level), Value Area width (v22.75/199, the RANGE spanning 70% of volume, not where within it volume sits), and POC migration trend (v22.174/175, a multi-day drift of the peak bucket). This screen asks a genuinely different question — not *where* the single busiest price was, but whether the *whole distribution* of volume leaned toward the top or bottom of the day's own range.

## 2. Mechanism, both tested with equal seriousness

- **DISTRIBUTION/ACCUMULATION-REVERSAL**: heavy volume near the day's own HIGH without the session closing at a fresh extreme is a classic Wyckoff "distribution" signature (informed sellers using strength to exit) — predicts a bearish REVERSAL the next day. The mirror (heavy volume near the day's own LOW) is "accumulation," predicting a bullish reversal.
- **CONTINUATION**: heavy volume near an extreme instead reflects genuine, still-unfolding conviction at that price — predicts CONTINUATION of the day's own implied bias, not reversal.

## 3. Construction

RTH-only, OHLC+volume. Coarse volume profile (typical price = (H+L+C)/3, binned into 5-point buckets, weighted by bar volume, reusing the established POC-screen binning approach). `volume_skew = (volume above the day's own range midpoint − volume below it) / total volume`. Top/bottom decile of `volume_skew` defines TOP-skew and BOTTOM-skew event days; forward return = the FOLLOWING trading day's own full RTH-session return. Standard dev 2020-2022 / validation 2023-2025 split from the first run.

## 4. Result

| Block | Event | n | REVERSAL mean | REVERSAL p | CONTINUATION mean | CONTINUATION p |
|---|---|---|---|---|---|---|
| Dev | TOP-skew | 78 | +0.000078 | 0.918 | −0.000078 | 0.918 |
| Dev | BOTTOM-skew | 78 | −0.003501 | **0.0173** | +0.003501 | **0.0173** |
| Val | TOP-skew | 78 | +0.000747 | 0.378 | −0.000747 | 0.378 |
| Val | BOTTOM-skew | 78 | +0.002170 | **0.0027** | −0.002170 | **0.0027** |

TOP-skew shows nothing in either block. BOTTOM-skew (heavy volume near the day's own LOW) is individually significant in BOTH blocks — but with **opposite signs**: development significantly confirms CONTINUATION (bearish day → bearish next day, mean +0.003501 for the continuation-signed test); validation significantly confirms the opposite, REVERSAL/ACCUMULATION-bounce account (bullish reversal, mean +0.002170 for the reversal-signed test).

## 5. Classification

**NULL, for genuine sign instability** — both blocks are individually significant, but on opposite accounts, exactly the "highly significant, opposite-signed" shape this program has already documented at v19.20 (sign-only lag-1 return autocorrelation) and classified NULL rather than MARGINAL: a massively significant relationship that reverses sign between blocks is not a real, tradable directional tendency, it is evidence of regime instability at this specific construction. TOP-skew shows no effect at all in either block.

## 6. Interpretation

Consistent with this program's own repeated finding that even individually-significant per-block results are not trustworthy without cross-block sign agreement (Part I §10's own two-gate discipline, and the split-boundary placebo diagnostic, v20.9). Volume-profile SHAPE (as opposed to peak location or spanned width) does not show a stable directional relationship on MNQ at the daily/next-day horizon tested.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
