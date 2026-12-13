# MNQ Order-Flow Imbalance Conditioned on Volatility Regime (OHLC+MBO) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.324+)
**Status:** Track B, continuing the owner-authorized MBO reopening. Budget-free Discovery-phase, no variant budget consumed. **NULL, on both available real order-flow periods, both regimes.**

## 1. Motivation

Tests the remaining genuinely untested PARKED mechanism (Part I §25): **order-flow behavior CONDITIONED ON VOLATILITY REGIME** — distinct from the already-tested "order-flow conditioned on GEX regime" (v20.10, NULL, an options-derived regime). This uses a pure OHLC-derived realized-volatility regime instead, never applied to raw order-flow imbalance before. **Pre-registered**: does OFI's own predictive content concentrate in HIGH-volatility regimes (more forced/urgent flow, clearer signal) or LOW-volatility regimes (calmer, more genuinely informed positioning)? Both directions tested with equal seriousness.

## 2. Construction

`scripts/mnq_ofi_volatility_regime_conditioning_evidence_gathering.py`. Reuses the raw, unconditioned 5-minute OFI construction verbatim from v20.1 (NULL unconditionally in both periods); adds a causal trailing 20-day realized RTH daily-return volatility (the already-established Phase D convention, v19.14), median-split into HIGH/LOW regimes within each MBO period separately. Genuinely OHLC+MBO. Both available periods (2020 full year, 2026 Jan–May) reported side by side, neither a matched two-gate test.

## 3. Result

| Period | Regime | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| 2020 | HIGH | 45,114 | p=0.34 (cont.) | p=0.22 (cont.) | p=0.66 (rev.) |
| 2020 | LOW | 54,031 | p=0.21 (cont.) | p=0.25 (cont.) | p=0.40 (cont.) |
| 2026 | HIGH | 16,241 | p=0.33 (rev.) | p=0.19 (rev.) | p=0.53 (rev.) |
| 2026 | LOW | 24,271 | p=0.28 (rev.) | p=0.55 (rev.) | p=0.68 (cont.) |

No cell significant in either period, either regime — decisively clean nulls on well-powered samples (45K–54K bars in 2020, 16K–24K in 2026). The sign is also inconsistent between periods (2020 leans continuation in both regimes; 2026 leans reversal in both regimes) — no discrimination by volatility regime is visible, and no unconditional OFI signal is visible either, consistent with v20.1's own already-established unconditioned null.

## 4. Classification

**NULL.** Volatility regime does not discriminate raw order-flow's own (already-null) predictive content on either available real-data period. This closes the last genuinely untested PARKED mechanism from the original 8-item list (Part I §25) that does not require the heavier `BookBuilder` full order-book reconstruction — every trade-tape-based PARKED idea has now been tested in some form.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
