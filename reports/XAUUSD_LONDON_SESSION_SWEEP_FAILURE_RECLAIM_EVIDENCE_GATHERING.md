# XAU/USD — Liquidity Sweep-Failure-Reclaim in the London Session

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.54)
**Status:** Discovery-phase screen, this track's own ninth screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_london_session_sweep_failure_reclaim_evidence_gathering.py`

## 1. Motivation

Tests whether the already-tested liquidity-sweep-failure-reclaim mechanism (v22.53, NULL in the New York session) behaves differently in the London session — a genuinely well-motivated choice for gold specifically, not an arbitrary re-slice: London, via the London Bullion Market Association's own historical role, has at least as strong a claim to being gold's own "primary" trading session as New York does. Testing the same mechanism in a session with a genuinely different participant composition and liquidity profile is a legitimate question.

## 2. Construction

Reuses the exact sweep/reclaim/MAE-MFE logic from v22.53 verbatim — only the session filter changes (London, Europe/London local time for trade-date grouping, instead of New York). Standard dev 2020-2022 / validation 2023-2025 split.

## 3. Results

| Block | n | 5m | 10m | 15m | MAE/MFE ratio |
|---|---|---|---|---|---|
| Dev | 270 (137 long/133 short) | −0.000049 (0.47) | −0.000057 (0.72) | −0.000171 (0.11) | 0.822 |
| Val | 246 (118 long/128 short) | +0.000087 (0.25) | +0.000038 (0.80) | −0.000045 (0.66) | 0.893 |

## 4. Interpretation

**A clean, decisive null — if anything, a cleaner null than the New York-session version.** No cell approaches significance in either block, and the sign is inconsistent both within and between blocks. The MAE/MFE ratios are notably more unfavorable here (0.822 dev, 0.893 validation) than in the NY-session version (0.977, 0.937) — a genuinely worse excursion profile, not merely an absence of a directional signal.

**Classified NULL.** The liquidity-sweep-failure-reclaim mechanism does not show a detectable edge in the London session either — two independently-tested sessions on the same instrument, both null, reinforces rather than merely repeats the NY-session finding.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
