# MNQ — Overnight Volume Predicts Following-Day RTH Realized Volatility

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.102)
**Status:** Discovery-phase screen, Question A (magnitude) only (RESEARCH_RULES.md §6). Budget-free (Part II §II.12) — no variant budget consumed. **A clean, well-replicated magnitude finding, comparable in quality to the already-validated clustering-ratio classifier (v22.1).**
**Scripts:** `scripts/mnq_overnight_volume_rth_volatility_evidence_gathering.py`, `scripts/mnq_overnight_volume_rth_volatility_replication_by_year.py`

## 1. Motivation

A genuinely fresh, magnitude-only construction: does elevated overnight (CME Globex) trading volume predict a larger realized-volatility RTH session the following day? Distinct from the already-validated clustering-ratio classifier (v22.1, a rolling Fano-factor of intraday volume variance-to-mean, not an overnight volume LEVEL) and from every options-based volatility predictor already tested (GEX, VXN, VIX9D level/velocity).

## 2. Mechanism (Question A only — no directional claim, RESEARCH_RULES.md §6)

Elevated overnight volume plausibly reflects a genuine information event (news, a macro data surprise, a large institutional order) being priced in outside RTH's own deeper liquidity pool — a "coiled spring" account, analogous to the already-tested XAU/USD Asian-range version (v22.73, NULL there), but here using MNQ's own genuinely exchange-reported volume (Part I §3) rather than a range-based proxy.

## 3. Construction

RTH-only for the target (realized volatility = std of 1-minute RTH log returns); the predictor uses the full corpus to sum overnight-session (16:00 ET prior day through 09:30 ET current day) volume, causally normalized by a trailing 20-day average before terciling. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Low-tercile mean RV | High-tercile mean RV | Diff (high−low) | p |
|---|---|---|---|---|
| Dev | 0.000470 | 0.000735 | +0.000265 | **0.0000** |
| Val | 0.000388 | 0.000646 | +0.000258 | **0.0000** |

**A genuine two-gate pass** — both blocks decisively significant, same direction, and remarkably consistent magnitude (+0.000265 dev vs. +0.000258 validation).

### Year-by-year replication

| Year | n | diff (high−low) | p |
|---|---|---|---|
| 2020 | 238 | +0.000279 | 0.1020 (n.s.) |
| 2021 | 258 | +0.000250 | 0.0000 (sig.) |
| 2022 | 258 | +0.000252 | 0.0000 (sig.) |
| 2023 | 257 | +0.000181 | 0.0000 (sig.) |
| 2024 | 259 | +0.000237 | 0.0000 (sig.) |
| 2025 | 257 | +0.000372 | 0.0000 (sig.) |

**5 of 6 years individually significant** — only 2020 misses (p=0.102), and even there the point estimate is correctly signed and of comparable magnitude to every other year — no dissenting year anywhere.

## 5. Interpretation

**A clean, well-replicated magnitude finding.** The relationship is decisively significant in both blocks, remarkably stable in magnitude across dev/validation, and replicates in 5 of 6 individual years with zero sign instability. This is comparable in evidentiary quality to the program's own best-established magnitude finding (the clustering-ratio classifier, v22.1).

**Explicitly Question A (magnitude) ONLY — makes no directional claim and must never be restated as one** (§6's own magnitude/direction discipline). This finding says nothing about whether the following RTH day tends to move up or down — only that it tends to move MORE (in either direction) following a high-overnight-volume night.

**Classified PROMISING/EXPLORATORY for the magnitude claim.** Not escalated to a formal trial in this session — remains Discovery-phase. A natural, independently-motivated next step (not pursued here to avoid post-hoc fishing) would be pairing this classifier with an existing directional candidate as a volatility-regime conditioning variable, mirroring how the clustering-ratio classifier was tested against several directional candidates (v22.2, v22.5, v22.19-21) — none of those attempts succeeded, but this is a genuinely different classifier and would be an independently fresh test if pursued.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
