# FX & XAU/USD Track — EUR/USD Phase 2: Corpus Audit and Split Design

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 2. Run 2026-08-17, immediately before Hypothesis A
(`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_A_PREREGISTRATION.md`) was tested.

## 1. Data provenance and acquisition

Same downloader/compiler as USD/JPY and XAU/USD (`xauusd-dukascopy-downloader/`), symbol EURUSD.

- **2008-2018**: already downloaded and compiled in a prior session (the same auxiliary-download batch that
  produced the pre-existing 2008-2018 USD/JPY corpus) — reused as-is.
- **2019-2026-08-17**: downloaded fresh this session. 4,776 requested (bid+ask), 4,749 on the first pass, 25
  failed on transient Dukascopy 503s/connection resets, a second idempotent pass completed all 25 with zero
  failures.

## 2. Independent verification

`xauusd-dukascopy-downloader/independent_verification_eurusd.py`, deliberately re-derived rather than reusing
the compiler's own inspection tool, run against the full compiled corpus (2008-01 → 2026-08, 19 yearly Parquet
files, 8,375,040 total rows):

- **224 of 224 expected calendar months present, zero gaps.**
- **0 duplicate timestamps**, checked per-year and on the full concatenated history.
- Timestamps monotonically increasing within every year file.
- OHLC invariants hold on every row, re-derived independently.
- No null OHLC values.
- All prices within a loose plausible EUR/USD sanity bound (0.5-2.0), covering the full post-1999 euro era.

**Result: NO PROBLEMS FOUND.**

## 3. Split design (RESEARCH_RULES.md 0.8, 0.24 pt.8 — a fresh design for this pair)

**Identical calendar-year boundaries to USD/JPY's own split**, a deliberate consistency choice (a different
split chosen specifically for this pair would itself raise a legitimate multiple-testing concern, RESEARCH_RULES.md
0.19), not inherited from any assumption that the two pairs share regime structure:

| Block | Range | Purpose |
|---|---|---|
| Development | 2008-01-01 → 2021-12-31 | GFC, EU sovereign-debt crisis (2011-2012), ECB negative-rate era, 2015-2018 Fed hiking cycle, 2020 COVID |
| Validation | 2022-01-01 → 2024-12-31 | Genuinely out-of-sample; 2022 aggressive Fed hiking + EUR/USD's own approach to and breach of parity |
| Holdout (reserved) | 2025-01-01 → present | Untouched by any hypothesis until a full assembled strategy is ready |

## 4. Variant budget

**40 trials**, declared fresh for EUR/USD (RESEARCH_RULES.md 0.24 pt.8), tracked via a dedicated, never-pooled ledger
(`engine/fxgold_eurusd_variant_budget.py` → `reports/fxgold_eurusd_variant_budget_log.jsonl`).

## 5. Session/timezone and volume policy

Identical standing rules to USD/JPY and XAU/USD: corpus stays in UTC (convert explicitly, DST-aware, via
`engine/fx_corpus.py`'s `to_session_time()` when needed); volume is **never** permitted as the basis for a
hypothesis on this pair (RESEARCH_RULES.md 0.24 pt.3).

## 6. What this audit does not do

Data-quality and split-design audit only — no claim about any specific hypothesis's own merit.
