# MNQ Daily Roll-Spread Illiquidity Level → Next-Day Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.404)
**Track:** Track B, autonomous continuation, under the v22.385 conditional-directional-probability objective
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

A genuinely fresh DIRECTIONAL (Question B) test of the daily-aggregate Roll (1984) implied bid-ask spread — already validated as a magnitude classifier predicting forward realized volatility (intraday, v22.290-291) and as a day-to-day illiquidity-persistence classifier (v22.399, PROMISING/EXPLORATORY for magnitude) — but never itself tested as a standalone predictor of *tomorrow's own directional return*, unconditioned on any other candidate. Distinct from every prior Roll-spread combination (intraday spike/level direction, v22.292/302; conditioning of already-existing candidates, v22.331-336/366).

Mechanism, both tested with equal seriousness: HIGH-illiquidity day (mechanical dislocation account — thin, forced liquidity provision, more likely to revert as normal conditions reassert) vs. CONTINUATION (illiquidity reflects genuine, still-unresolved information flow).

## 2. Construction

Reuses `build_panel()` from `mnq_roll_implied_spread_volatility_evidence_gathering.py` verbatim; daily mean Roll spread causally normalized by a trailing 20-day rolling average (shifted one day, matching v22.399's own convention). Terciled within each block. Forward target = the following trading day's own full RTH-session return, signed onto direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a dev-insignificant/validation-significant asymmetry that does not survive year-by-year scrutiny

| Block | Group | n | P(up) | prob p | mean return | ret p |
|---|---|---|---|---|---|---|
| Dev | LOW-illiquidity | 252 | 0.5278 | 0.3693 | +5.33bp | 0.2453 |
| Dev | HIGH-illiquidity | 252 | 0.5198 | 0.5700 | −7.77bp | 0.2127 |
| Val | LOW-illiquidity | 257 | 0.5525 | 0.1127 | +4.45bp | 0.3713 |
| Val | HIGH-illiquidity | 258 | **0.5853** | **0.0020** | +9.27bp | 0.1167 |

Development shows nothing in either group on either metric. Validation's HIGH-illiquidity group clears significance on the probability metric decisively — but the mean-return metric does not confirm it (p=0.1167), a genuine probability/magnitude divergence. This is exactly the dev-insignificant/validation-significant asymmetry Part I §10 flags as suspicious, requiring an immediate year-by-year check before any encouraging conclusion.

**Year-by-year, HIGH-illiquidity group:**

| Year | n | P(up) | p |
|---|---|---|---|
| 2020 | 80 | 0.5500 | 0.359 |
| 2021 | 86 | 0.5465 | 0.536 |
| 2022 | 86 | 0.4884 | 0.821 |
| 2023 | 86 | **0.6163** | **0.017 SIG** |
| 2024 | 87 | 0.5287 | 0.502 |
| 2025 | 85 | 0.5882 | 0.056 (near-miss) |

Only 2023 is individually significant. The pooled validation significance (2023-2025) traces substantially to 2023 alone — 2024 sits essentially at chance, and while 2025 leans the same direction as a near-miss, no year besides 2023 clears the bar. This is the classic "pooled significance concentrates in one unusual year" pattern this program has repeatedly calibrated against (v19.30's own placebo diagnostic: ~26.5% chance of at least one nominally-significant year purely by chance across six independent yearly tests).

## 4. Classification

**NULL** — development shows no real effect to begin with, and validation's own apparent significance does not survive year-by-year scrutiny, consistent with the split-sample discipline (Part I §10) working exactly as designed.

## 5. Interpretation

A clean demonstration that the standing discipline continues to catch exactly the pattern it exists to catch: a single-metric, single-block "significant" result, checked immediately rather than reported as encouraging, resolves into a single-year artifact once split further. Daily-aggregate illiquidity level, unconditioned, does not supply a genuine directional edge on MNQ — consistent with this program's own repeated finding that its best-validated Roll-spread results are magnitude (not directional) classifiers.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
