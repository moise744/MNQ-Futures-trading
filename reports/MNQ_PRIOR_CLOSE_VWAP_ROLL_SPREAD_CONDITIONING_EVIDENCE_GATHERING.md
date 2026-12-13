# MNQ Prior-Close-vs-VWAP Reversion × Roll-Spread Illiquidity Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.403)
**Track:** Track B, autonomous continuation, under the v22.385 conditional-directional-probability objective
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

A genuinely fresh Phase F-style combination of two already-independently-established pieces never paired before: the prior-close-vs-VWAP next-day REVERSION candidate (v22.358, MARGINAL — development significant reversion, p=0.0107; validation fades but stays correctly signed) conditioned on the newly-validated Roll-implied DAILY illiquidity classifier (v22.399, PROMISING/EXPLORATORY, a decisive 6/6-year-replicated illiquidity-clustering finding).

Mechanism, both tested with equal seriousness: **HIGH-illiquidity** (mechanical dislocation account — a close-vs-VWAP premium/discount formed on a genuinely illiquid day is more likely to be a forced, temporary mispricing that snaps back harder once liquidity normalizes) vs. **LOW-illiquidity** (efficient-information account — a premium/discount formed on a liquid, well-functioning day more likely reflects genuine, still-settling information, and should revert less).

## 2. Construction

Reuses `build_daily()` from `mnq_prior_close_vs_vwap_next_day_evidence_gathering.py` verbatim (causal within-day VWAP, prior-day close-vs-VWAP sign, next-day session return). Combines with yesterday's own daily-aggregate Roll-implied illiquidity RATIO (reusing `build_panel()` + `build_daily()` from `mnq_roll_spread_daily_persistence_evidence_gathering.py` verbatim — the already-validated day-to-day persistence ratio itself, matching that classifier's own established causal convention). HIGH/LOW illiquidity terciled within each block separately. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — real discrimination in development, genuine sign instability underneath validation's own fade

| Block | Group | n | mean reversion return | p |
|---|---|---|---|---|
| Dev (2020–2022) | LOW-illiquidity | 252 | +0.000311 | 0.6567 |
| Dev (2020–2022) | HIGH-illiquidity | 252 | **+0.002296** | **0.0027** |
| Val (2023–2025) | LOW-illiquidity | 257 | −0.000263 | 0.4887 |
| Val (2023–2025) | HIGH-illiquidity | 258 | +0.000158 | 0.9613 |

Development cleanly confirms the mechanical-dislocation account: HIGH-illiquidity is decisively significant reversion, LOW-illiquidity is not. Validation shows neither group significant, and HIGH-illiquidity's own point estimate collapses to essentially zero.

**Year-by-year, HIGH-illiquidity group only:**

| Year | n | mean reversion return | p |
|---|---|---|---|
| 2020 | 80 | +0.004117 | **0.0080** SIG (reversion) |
| 2021 | 86 | +0.001171 | 0.2950 ns (reversion) |
| 2022 | 86 | +0.001262 | 0.4430 ns (reversion) |
| 2023 | 86 | −0.000307 | 0.7320 ns (continuation) |
| 2024 | 87 | **−0.003183** | **0.0050 SIG (continuation)** |
| 2025 | 85 | +0.004420 | **0.0140 SIG (reversion)** |

This is not a clean fade to noise. Validation's own pooled near-zero result masks two individually significant, opposite-signed years inside it: 2024 is significantly CONTINUATION (the wrong sign entirely), 2025 is significantly REVERSION (the right sign) — the two cancel almost exactly in the pooled figure. 4 of 6 years lean the predicted reversion direction (2020, 2021, 2022, 2025), 2 lean continuation (2023, 2024), with one individually-significant year on each side.

## 4. Classification

**NULL for the discrimination hypothesis** — matching this program's own established precedent for this exact shape (v19.20's own sign-only lag-1 autocorrelation screen: a massively significant per-block/per-year relationship that reverses sign is regime instability, not a real, stable discriminating tendency, and is classified NULL rather than MARGINAL even when one block clears significance decisively). Does not alter v22.358's own pooled MARGINAL classification for the underlying unconditioned candidate, which stands unchanged.

## 5. Interpretation

Illiquidity conditioning did surface a real, decisively significant effect in development — genuinely stronger evidence for the mechanical-dislocation account than the unconditioned candidate's own base finding. But the year-by-year breakdown shows this is not a stable, reproducible discrimination: one individually-significant year (2024) actively contradicts the mechanism inside the very block where the pooled test failed to confirm it, while another (2025) confirms it just as strongly. This is a cleaner and more informative negative result than a simple fade would have been — it identifies a genuine source of year-to-year instability underneath what looked, in the pooled two-block view alone, like an unremarkable non-replication.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
