# XAU/USD: Activity-Clustering Ratio → Forward Realized Volatility — a Clean, Decisive Replication of MNQ's Own Validated Finding

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.148)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used). Tested on independent merit — chosen because it mirrors MNQ's own already-validated construction fresh on a different instrument, not because of any existing candidate's own monthly P&L. **Question A (magnitude) only — makes no directional claim.**

## 1. Construction

Does XAU/USD's own intraday activity-clustering ratio (Fano factor of 1-minute volume, Var/Mean, the exact construction already decisively validated on MNQ, v22.1, PROMISING/EXPLORATORY) also predict XAU/USD's own forward realized volatility? `scripts/xauusd_activity_clustering_magnitude_evidence_gathering.py`. Causal trailing 30-bar Var(volume)/Mean(volume); forward realized volatility (std of 1-min log returns) at 5/10/15-minute horizons.

## 2. Result — a clean, decisive two-gate pass

| Block | 5m | 10m | 15m |
|---|---|---|---|
| Dev (n=418,732) | corr=+0.0477, **p=0.0000** | corr=+0.0498, **p=0.0000** | corr=+0.0504, **p=0.0000** |
| Validation (n=418,307) | corr=+0.1310, **p=0.0000** | corr=+0.1321, **p=0.0000** | corr=+0.1302, **p=0.0000** |

Both blocks decisively significant at all 3 horizons on a very large sample — validation is actually STRONGER than development (correlation roughly 2.6x larger), the opposite of this program's own usual "development stronger, validation fades" shape.

## 3. Year-by-year replication (10-minute horizon)

| Year | n | corr | p |
|---|---|---|---|
| 2020 | 139,682 | +0.0263 | **0.0000** |
| 2021 | 139,364 | +0.0742 | **0.0000** |
| 2022 | 139,686 | +0.0670 | **0.0000** |
| 2023 | 139,055 | +0.2560 | **0.0000** |
| 2024 | 140,213 | +0.1800 | **0.0000** |
| 2025 | 139,569 | +0.0515 | **0.0000** |

**6 of 6 individual years significant, no dissenting year** — matching MNQ's own v22.1 precedent exactly (also 6/6 years).

## 4. Classification

**PROMISING/EXPLORATORY for the magnitude claim, decisively so** — remains Discovery-phase (no formal pre-registration), but this is now the second instrument on which this exact activity-clustering construction has cleared a full two-gate pass plus 6/6-year replication, strengthening the underlying theoretical account (near-critical, self-exciting bursts of activity predicting continued elevated volatility) as a genuine, cross-market phenomenon rather than an MNQ-specific artifact. **Explicitly not a directional claim** (§6) — makes no prediction about XAU/USD's own forward return sign, only its forward volatility magnitude. Not escalated to formal registration this session — presented as a genuine, well-evidenced finding for the owner's own future consideration, consistent with this program's own practice of not spending variant budget autonomously.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
