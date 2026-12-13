# MNQ — Overnight-Level Sweep → Failure → Reclaim — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.2+)
**Data layer:** pure OHLC (Part I §3) — overnight session used only to *define* the level (context, Part I §19), entries/exits remain RTH-only (§2's hard no-overnight-exposure requirement).
**Status:** Discovery-phase screen, fourth ACTIVE-list mechanism under v21.2. Not a formal pre-registered hypothesis; consumes no variant budget (MNQ-OHLC ledger, 0/60 used).
**Script:** `scripts/mnq_overnight_level_sweep_failure_reclaim_evidence_gathering.py`

## 1. Motivation

The same liquidity-sweep-failure-reclaim construction already tested on the prior-day RTH high/low (RESEARCH_RULES.md v21.3, NULL), applied to a genuinely distinct reference level: the overnight session's own high/low (prior RTH close 16:00 ET through today's RTH open 09:30 ET).

## 2. Construction

Overnight session high/low computed per RTH day from the full near-continuous CME Globex corpus. Sweep, reclaim (15-minute window), entry, and MAE/MFE construction identical to v21.3's own methodology. **A construction bug caught and fixed**: a timezone mismatch (tz-naive `Timestamp.combine` vs. tz-aware index) raised a comparison error on the first run — fixed by localizing to America/New_York before slicing, disclosed per standing practice.

## 3. Results

**Sweeps**: 962 up, 847 down. **Reclaim rate**: 79.0% (1,429 of 1,809) — notably higher than the prior-day-level version's own 60.0%, consistent with the overnight range typically being narrower/more frequently probed.

| Block | Horizon | n | mean signed ret | p |
|---|---|---|---|---|
| Dev | 5m | 718 | +0.000089 | 0.1500 |
| Dev | 10m | 718 | +0.000191 | **0.0240** |
| Dev | 15m | 718 | +0.000275 | **0.0107** |
| Val | 5m | 711 | +0.000087 | 0.0847 |
| Val | 10m | 711 | -0.000059 | 0.2360 |
| Val | 15m | 711 | -0.000024 | 0.6233 |

**MAE/MFE (15-minute horizon):**

| Block | MFE mean | MAE mean | Ratio | Favorable-trade rate |
|---|---|---|---|---|
| Dev | 32.669 | 28.846 | **1.133** | 2.8% |
| Val | 34.546 | 34.321 | 1.007 | 2.4% |

## 4. Interpretation

**Development clears significance at 2 of 3 horizons** (10m p=0.0240, 15m p=0.0107), positive-signed (confirming the fade), with the most favorable MAE/MFE ratio found among the ACTIVE-list mechanisms so far (1.133). **Validation does not confirm** — the 5m cell stays same-signed as a near-miss (p=0.0847), but 10m and 15m flip to the opposite sign, a partial sign flip rather than a clean fade to zero. MAE/MFE ratio in validation sits at essentially exact parity (1.007).

**Classification: MARGINAL.** The same recurring shape documented throughout this program — a real, statistically significant development-block effect that does not survive validation, here with a partial rather than complete sign reversal at the longer horizons. Per established practice, not escalated to a year-by-year replication check (that is reserved for candidates clearing both gates).

## 5. Session status

Fourth ACTIVE-list mechanism screen. Tally: liquidity sweep at prior-day level (NULL), breakout-absorption (MARGINAL), exhaustion-after-extreme-move (NULL), overnight-level sweep (MARGINAL). Two genuinely distinct reference levels for the same sweep-failure-reclaim construction now tested — both MARGINAL/NULL, neither clearing the two-gate standard, though the overnight-level version shows the most favorable single-block MAE/MFE profile of anything tested since MBO deprioritization.
