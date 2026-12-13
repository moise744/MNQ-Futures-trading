# MNQ Swing-Structure Break — Intraday Roll-Spread Illiquidity Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.331+)
**Status:** Track B, fresh mechanism-inventory hunting. Budget-free Discovery-phase, no variant budget consumed. **MARGINAL for the HIGH-illiquidity discrimination account — the closest thing to a genuine two-gate discrimination pass found among this program's own conditioning attempts so far, but not a clean, monotonic confirmation.**

## 1. Motivation

Applies the intraday, bar-resolution Roll (1984) implied illiquidity estimator (already validated as a magnitude classifier, v22.290-291, 6/6-year replication on both MNQ and XAU/USD) as a conditioning variable on the swing-structure-break candidate (Phase B screen 1, v19.6/19.7/19.8 — MARGINAL after its own year-by-year downgrade: a real reclaim/fade effect concentrated substantially in 2020). Genuinely distinct from every conditioning variable already tried on this exact candidate: level AGE (v22.74, NULL, ordering flip), realized-volatility regime (v19.15, MARGINAL, dev-only concentration). Roll-implied illiquidity has never been tried on it, and this is the second application of Roll's estimator as a conditioning variable this segment (after v22.331's own daily-resolution NULL on a different candidate).

**HIGH-illiquidity account:** a swing-structure break occurring while the effective bid-ask spread is genuinely wide (thin two-sided liquidity, mechanical bid-ask bouncing) is more likely a stop-hunt/liquidity-grab that reverts once real liquidity returns, favoring a stronger reclaim/fade. **LOW-illiquidity account:** a break in a genuinely liquid, efficient environment more likely reflects a real shift in local structure, favoring continuation (or a weaker reclaim/fade). Both tested equally.

## 2. Construction

`scripts/mnq_swing_break_roll_spread_conditioning_evidence_gathering.py`. Reuses the frozen swing-structure-break event population verbatim (K=3 fractal, confirmation-lagged, re-arming); reuses the already-validated intraday Roll-spread bar-level construction verbatim (20-bar trailing rolling covariance of consecutive close-to-close price changes, per-day, shifted by one bar); terciled within each block.

## 3. Result

| Block | LOW illiquidity | MID illiquidity | HIGH illiquidity |
|---|---|---|---|
| Dev (n=8,176/4,884/6,530) | **SIG all 3** (5m p=0.0000, 10m p=0.0013, 15m p=0.0473), all FADE | ns at all 3 | ns 5m/10m; **SIG 15m (p=0.0100), FADE** |
| Validation (n=6,352/6,175/6,264) | ns at all 3, drifts CONTINUATION (wrong sign) | ns at all 3 | **SIG all 3** (5m p=0.0460, 10m p=0.0013, 15m p=0.0120), all FADE |

Development's own strongest, most significant subgroup is LOW-illiquidity (significant at all 3 horizons) — the opposite of the mechanism's own prediction. Validation's own strongest subgroup is HIGH-illiquidity (significant at all 3 horizons, matching the mechanism's own prediction), while LOW-illiquidity fails to replicate at all in validation (not significant, drifts to the wrong sign). **The one point of genuine cross-block agreement**: HIGH-illiquidity at the 15-minute horizon is independently significant, same sign (fade), in BOTH blocks (dev p=0.0100, validation p=0.0120) — the closest match to a genuine two-gate discrimination pass this program's own conditioning-variable search has produced.

### Year-by-year replication of the HIGH-illiquidity/15m cell (deliberate exception, per the established v19.21/v22.49-50/v22.121/v22.246 precedent, given the closeness of this specific cell)

`scripts/mnq_swing_break_roll_spread_high_illiquidity_replication_by_year.py` (tercile boundary computed within each year's own event distribution).

| Year | n | mean | Sign | p |
|---|---|---|---|---|
| 2020 | 2,177 | −0.000160 | FADE | 0.064 |
| 2021 | 2,147 | −0.000043 | FADE | 0.297 |
| 2022 | 2,207 | −0.000106 | FADE | 0.133 |
| 2023 | 2,113 | +0.000000 | essentially flat | 0.827 |
| 2024 | 2,088 | −0.000092 | FADE | 0.070 |
| 2025 | 2,062 | −0.000117 | FADE | 0.107 |

5 of 6 years lean fade (the sixth, 2023, is essentially exactly zero — not a genuine sign contradiction). No individual year clears significance (n≈2,000-2,200/year, a genuine power limitation once the pooled sample is split three ways by tercile and then six ways by year) — two years land close (2020 p=0.064, 2024 p=0.070).

## 4. Interpretation

A genuinely more corroborated result than the four prior filter-recipe/conditioning attempts this segment (v22.327-331, all clean NULLs or ordering flips with no cross-cell sign consistency) — the HIGH-illiquidity/15m cell shows: (1) independent significance in both pooled blocks with matching sign, and (2) reasonable year-by-year sign consistency (5/6, no genuine dissenting year). But the overall discrimination account is NOT cleanly confirmed: at 5m/10m in development the ordering is reversed (LOW is the strongest, significant subgroup, not HIGH), and LOW's own strong development-block signal collapses entirely in validation. This is a partial, horizon-specific match, not a monotonic confirmation of "illiquidity level determines reclaim strength."

## 5. Classification

**MARGINAL for the HIGH-illiquidity/15m discrimination specifically** — real, sign-consistent, cross-block-matched evidence at one horizon, insufficient for SUPPORTED/PROMISING given no individually-significant year and the non-monotonic ordering at shorter horizons. Does not alter the underlying swing-structure-break candidate's own pooled MARGINAL classification (v19.6/19.8), which stands on its own already-established evidence. Not escalated further this session (no robustness/parameter-perturbation or cost-net work) given the mixed, non-monotonic overall shape.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
