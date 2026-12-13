# MNQ — Swing-Break Reclaim/Fade Conditioned on Broken-Level AGE

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.74)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_swing_break_level_age_conditioning_evidence_gathering.py`

## 1. Motivation

A genuinely fresh conditioning variable applied to the already-studied swing-structure-break mechanism (Phase B screen 1, v19.6/v19.7/v19.8, MARGINAL after its own year-by-year downgrade): the AGE of the broken level — how many bars have elapsed since the swing point being broken was itself confirmed — never tested as a conditioning variable on this candidate before. Not a rescue of the already-closed pooled result (Part I §12); age is a genuinely new, independently-motivated dimension applied to the identical frozen break-detection logic.

## 2. Mechanism (named loser, Part II §II.6)

Both directions plausible, tested with equal seriousness: a **fresh-level account** — a just-confirmed swing point reflects the market's own still-relevant understanding, carrying more genuine reaction weight when retested soon after (implying YOUNG levels are more reclaim-prone). An **aged-level account** — an older level that has survived many bars represents a more heavily tested, more significant level, so its eventual break might represent either a more decisive capitulation (continuation) or a stronger institutional-memory defense (reclaim) — the direction is not assumed in advance.

## 3. Construction

RTH-only, pure OHLC. Reuses the identical K=3 fractal swing-point detector and first-break-of-current-level logic verbatim from Phase B screen 1; adds the AGE (in bars) of the broken level at the moment of the break. Age split into within-block terciles (young/medium/old). Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Tercile (median age) | Horizon | n | mean | p |
|---|---|---|---|---|---|
| Dev | YOUNG (5 bars) | 5m | 9,361 | −0.000051 | **0.0000** |
| Dev | YOUNG (5 bars) | 10m | 9,361 | −0.000050 | **0.0227** |
| Dev | YOUNG (5 bars) | 15m | 9,361 | −0.000085 | **0.0007** |
| Dev | OLD (12 bars) | 5m | 5,606 | −0.000014 | 0.4987 |
| Dev | OLD (12 bars) | 10m | 5,606 | −0.000018 | 0.5133 |
| Dev | OLD (12 bars) | 15m | 5,606 | −0.000053 | 0.1047 |
| Val | YOUNG (5 bars) | 5m | 8,594 | −0.000001 | 0.9920 |
| Val | YOUNG (5 bars) | 10m | 8,594 | +0.000016 | 0.3620 |
| Val | YOUNG (5 bars) | 15m | 8,594 | +0.000027 | 0.2133 |
| Val | OLD (12 bars) | 5m | 5,687 | −0.000031 | **0.0380** |
| Val | OLD (12 bars) | 10m | 5,687 | −0.000086 | **0.0000** |
| Val | OLD (12 bars) | 15m | 5,687 | −0.000082 | **0.0060** |

## 5. Interpretation

**A genuine ordering-flip between blocks — the discrimination hypothesis is NOT supported.** In development, the YOUNG tercile carries all of the significant reclaim/fade signal (all 3 horizons significant) while the OLD tercile shows nothing. In validation, this reverses completely: the OLD tercile now carries all of the significant reclaim/fade signal (all 3 horizons significant) while the YOUNG tercile shows nothing — and even drifts toward continuation at the longer horizons. Neither age tercile reliably discriminates the mechanism across both blocks; whichever tercile "worked" in development was the one that didn't work in validation, and vice versa — the same non-generalizing ordering-flip shape already documented for other regime-discrimination attempts in this program (e.g. v22.2's mean-reversion-vs-trend-acceleration split).

**Classified NULL for the age-discrimination hypothesis.** Note this does not reopen or alter v19.6/v19.8's own underlying pooled classification (MARGINAL, unchanged) — the reclaim/fade mechanism itself does appear somewhere significant in both blocks (just in different, non-corresponding age terciles), consistent with a real-but-noisy, non-durably-conditionable effect.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
