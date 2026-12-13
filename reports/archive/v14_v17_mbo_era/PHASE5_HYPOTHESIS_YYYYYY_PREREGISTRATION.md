# MNQ Phase 5 — Hypothesis YYYYYY Pre-Registration: Mega-Cap Concentration Breadth Divergence (MNQ vs. QQQE) as a Mean-Reversion Predictor

**Pre-registered BEFORE any result is seen (RESEARCH_RULES.md 0.7/0.20).** This document freezes the mechanism,
predictor, target, statistical test, and decision rule. Nothing below may be adjusted after the result is
computed.

## 0. Novelty check and disclosed data-source proximity

QQQE (Direxion Nasdaq-100 Equal Weighted Index Shares) has been used once before in this project — as one of
five inputs to an equal-weighted BASKET AVERAGE for a cross-asset correlation-regime construction (Hypotheses
DD/II, testing whether MNQ's own momentum persists more strongly when broadly correlated with other risk
assets). **This is a genuinely different construction**: rather than averaging QQQE into a basket, this
hypothesis tests the DIRECT performance SPREAD between MNQ (cap-weighted Nasdaq-100) and QQQE (the identical
underlying universe, equal-weighted) as a standalone mega-cap-concentration breadth signal — a distinct
mechanism (narrow mega-cap leadership vs. broad participation within the SAME index) from DD/II's own
cross-asset momentum-persistence question. Confirmed via direct inspection of `PHASE5_HYPOTHESIS_DD/II_
PREREGISTRATION.md` — neither ever computed or examined this specific MNQ-vs-QQQE spread.

**A genuine, disclosed data-integrity check was performed before use**: QQQE's own existing build script
(`scripts/build_qqqe_dataset.py`) uses the identical `.tz_convert("America/Chicago")` pattern already found
buggy for DXY earlier today (`reports/DXY_DATE_MISLABELING_BUG_CORRECTION_2026-08-30.md`). Checked directly —
QQQE's raw Yahoo timestamps anchor to 14:30 UTC (9:30 AM ET, market open), not midnight, so a Chicago-vs-New-
York conversion never crosses a calendar-date boundary (unlike DXY's own midnight-anchored timestamps). **Not
a bug** — confirmed by an independently-built full-history downloader (`scripts/download_qqqe_full_history.py`,
using `America/New_York` explicitly) whose own 2020 COVID-trough value (41.11) exactly matches the existing,
already-verified 2020-2023 dataset's own value.

## 1. Mechanism (RESEARCH_RULES.md 0.6 — named loser)

MNQ tracks the CAP-weighted Nasdaq-100, disproportionately influenced by a handful of mega-cap names; QQQE
tracks the identical constituent universe EQUAL-weighted. A period where MNQ (cap-weighted) meaningfully
outperforms QQQE (equal-weighted) reflects a rally concentrated in a small number of dominant, mega-cap names
rather than broad participation across the index — the widely-discussed "market concentration"/"Magnificent
Seven" narrative. Narrow, concentration-driven strength is historically regarded as more fragile than broad
strength. **Predicted sign: NEGATIVE.** A wide, positive divergence (MNQ's own trailing performance far
exceeding QQQE's) is predicted to precede a WEAKER subsequent MNQ return.

**Named loser**: a participant extrapolating a concentration-driven cap-weighted rally forward without
accounting for the historical fragility of narrow, mega-cap-concentrated market strength.

## 2. Construction

Identical structure to Hypothesis XXXXXX (Russell 2000 breadth divergence, NOT SUPPORTED, closed earlier
today), substituting QQQE for Russell 2000 — reuses `build_daily_close` (RESEARCH_RULES.md 0.11):

- **Predictor**: trailing 20-trading-day return SPREAD, `MNQ_20d_return − QQQE_20d_return`, known as of day
  t's close (`data/qqqe/qqqe_daily_full_history.csv`).
- **Target**: MNQ's own forward 10-trading-day return.
- **Statistical test**: `block_bootstrap_correlation` (block_size=5).
- **Split**: dev = 2020-01-01 to 2023-12-31; validation = 2024-01-01 to 2024-12-31 (2025 remains the
  permanently-spent one-shot holdout, not touched).

## 3. Decision rule (frozen)

**Gate 1 (dev)**: r < 0 AND p < 0.05. **Gate 2 (validation)**: same rule, only if Gate 1 passes. **Overall
SUPPORTED** requires both gates to pass.

## 4. What would falsify this

A null or wrong-signed (positive) correlation on the dev block decisively falsifies this hypothesis — matching
the disposition of the structurally identical Russell 2000 test (Hypothesis XXXXXX, NOT SUPPORTED, clean
null) would be a coherent, informative (not merely repetitive) outcome: two independent breadth-divergence
constructions (cross-cap-tier and within-index-concentration) both failing would meaningfully strengthen the
conclusion that market-breadth divergence, as tested here, carries no detectable forward-predictive content
for MNQ — disclosed explicitly in advance as a legitimate, expected possible outcome.
