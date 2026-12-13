# MNQ Wick-Rejection Sequence (Price-Path Structure) — Multi-Representation Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.318+)
**Status:** Alternative-sampling directional discovery track, Mechanism family #3 (SEQUENCE / PRICE-PATH STRUCTURE). Budget-free Discovery-phase screen, no variant budget consumed. **NULL overall, on all 4 representations, after immediate year-by-year escalation on the one suspicious pooled result.**

## 1. Motivation and pre-registration

A run of ≥3 consecutive bars each independently showing a one-sided rejection wick on the SAME side (upper_wick_frac or lower_wick_frac ≥ 0.4), regardless of each bar's own body/close direction — a genuine price-PATH structure (Part I §5's own "sequences of candles" family), distinct from every prior single-bar wick-geometry screen (rejection candle, v19.3, NULL; two-sided rejection, v22.279/280, NULL). **Pre-registered**: REVERSAL/CONTINUATION-DOWN account — a run of repeated failed probes at the same level is decisive information, predicting an eventual turn. CONTINUATION-UP ("climbing the wall") account — each individual rejection is shallow and temporary, and the underlying persistent probing itself reflects genuine, still-unfolding pressure that eventually breaks through. Both tested with equal seriousness; forward return signed onto the reversal-predicted direction (positive = reversal confirmed, negative = climbing the wall). **Representation is part of the registered hypothesis** — the identical construction is tested on all four sampling representations in a single run, all results reported together, none selected after seeing results.

## 2. Construction

`scripts/mnq_wick_rejection_sequence_multi_representation.py`. Causal, day-boundary-aware run-length tracking; fires the first time a run of exactly `MIN_RUN=3` consecutive same-side rejection bars is completed. Forward return measured in the representation's own bar units (1/3/5 bars forward).

## 3. Results, all four representations, reported together

**1-minute time bars** (n=8,311 dev / 7,967 val events) — development: no cell significant at any horizon (all p>0.5). Validation: 1m not significant, but **3m (p=0.0067) and 5m (p=0.0040) both SIGNIFICANT, same sign (REVERSAL)** — the dev-insignificant/validation-significant same-sign asymmetry Part I §10 flags for immediate escalation, triggered before any conclusion was drawn.

**Volume bars** (n=842 dev / 915 val) — no cell significant at any horizon in either block; sign inconsistent within and between blocks. Clean NULL.

**Dollar bars** (n=855 dev / 875 val) — no cell significant at any horizon in either block; both blocks lean weakly toward continuation ("climbing the wall") at most horizons, never approaching significance. Clean NULL.

**BVC-imbalance bars** (n=729 dev / 802 val) — development: no cell significant, leans REVERSAL at all 3 horizons. Validation: **1b SIGNIFICANT (p=0.0100) but CONTINUATION** — the opposite sign from development's own lean, not the same-sign asymmetry the escalation rule targets; 3b/5b not significant within the same block, and 5b even reverts back to REVERSAL-leaning. An isolated, unsupported single cell — read as noise, not escalated.

## 4. Year-by-year replication on the time-bar asymmetry (escalation, per Part I §10)

`scripts/mnq_wick_rejection_sequence_timebars_replication_by_year.py`, run immediately, before any conclusion was drawn from the pooled validation-block result.

| Year | 3m mean | 3m p | 5m mean | 5m p |
|---|---|---|---|---|
| 2020 | +0.000019 | 0.4487 | +0.000012 | 0.7533 |
| 2021 | +0.000008 | 0.5827 | +0.000010 | 0.5353 |
| 2022 | −0.000018 | 0.5653 | −0.000041 | 0.2140 |
| 2023 | +0.000021 | 0.2120 | +0.000028 | 0.2467 |
| **2024** | **+0.000042** | **0.0040 (SIG)** | **+0.000055** | **0.0040 (SIG)** |
| 2025 | +0.000024 | 0.3120 | +0.000038 | 0.2527 |

5 of 6 years lean REVERSAL (only 2022 dissents, weakly and non-significantly); but **only 2024 is individually significant, at both horizons, and the pooled validation-block "significance" traces substantially to that one year** — precisely the "pooled significance concentrates in one unusual year" pattern this program has repeatedly calibrated against (the v19.30 placebo diagnostic's own finding that a six-year independent-test sweep has a ~26.5% chance of showing at least one nominally-significant year by pure chance). Not read as a genuinely reproducible per-year effect.

## 5. Classification

**NULL overall for the wick-rejection-sequence price-path mechanism, on all 4 representations.** The one representation with a validation-block pass (time bars) does not survive the mandatory year-by-year check; volume and dollar bars show no signal at any stage; BVC-imbalance bars show only an isolated, opposite-signed, single-block cell with no corroboration. Neither the REVERSAL nor the CONTINUATION ("climbing the wall") account is supported on any representation.

**Economic-materiality note**: no representation cleared a genuine two-gate pass, so no cost-net or MAE/MFE analysis was performed, per this program's own standing discipline.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
