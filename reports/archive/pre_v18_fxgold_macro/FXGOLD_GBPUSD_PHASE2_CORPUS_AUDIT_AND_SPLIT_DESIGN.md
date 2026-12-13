# FX & XAU/USD Track — GBP/USD Phase 2: Corpus Audit and Split Design

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 2. Run 2026-08-17, immediately before Hypothesis A
(`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_A_PREREGISTRATION.md`) was tested.

## 1. Data provenance and acquisition

Same downloader/compiler as USD/JPY, EUR/USD, and XAU/USD (`xauusd-dukascopy-downloader/`), symbol GBPUSD.
Unlike the prior two pairs, **no pre-existing 2008-2018 data existed for this pair** — this session downloaded
the full 2008-01-01 → 2026-08-16 history fresh (bid+ask), since no prior auxiliary-download batch had touched
GBP/USD.

**A real construction bug was caught and fixed before verification ran, disclosed here rather than silently
corrected**: the initial `download`+`compile`+`inspect` run (`main.py all --symbol GBPUSD ...`) omitted the
`--format both` flag, defaulting to CSV-only output. `engine/fx_corpus.py` (this track's own generalized
loader) requires Parquet files specifically — the omission would have silently produced zero usable data for
any script that tried to load this pair, discovered immediately when the independent-verification script found
0 Parquet files despite the compile step reporting success. **No re-download was needed** — the raw `.bi5`
files were already on disk and the downloader's own compile step is idempotent from raw data, so a
`compile --format both` re-run (4 minutes) produced both CSV and Parquet output from the already-downloaded
raw files. This is recorded as a genuine process error caught by this project's own "verify before trusting"
discipline (RESEARCH_RULES.md 0.7's boundary-case-verification standard), not glossed over.

## 2. Independent verification

`xauusd-dukascopy-downloader/independent_verification_gbpusd.py`, deliberately re-derived rather than reusing
the compiler's own inspection tool, run against the full compiled corpus (2008-01 → 2026-08, 19 yearly Parquet
files, 8,336,160 total rows):

- **224 of 224 expected calendar months present, zero gaps.**
- **0 duplicate timestamps**, checked per-year and on the full concatenated history.
- Timestamps monotonically increasing within every year file.
- OHLC invariants hold on every row, re-derived independently.
- No null OHLC values.
- All prices within a loose plausible GBP/USD sanity bound (1.0-2.2), covering the full modern floating-rate
  range (the September 2022 crisis low near 1.035 down to the November 2007 high near 2.11).

**Result: NO PROBLEMS FOUND.** This independently confirms the compiler's own `inspect` step, which separately
reported 0 duplicates and 0 OHLC-invariant violations across all 19 years during the original compile run.

## 3. Split design (RESEARCH_RULES.md 0.8, 0.24 pt.8 — a fresh design for this pair)

**Identical calendar-year boundaries to USD/JPY's and EUR/USD's own splits**, a deliberate consistency choice
(a different split chosen specifically for this pair would itself raise a legitimate multiple-testing concern,
RESEARCH_RULES.md 0.19), not inherited from any assumption that all three pairs share regime structure:

| Block | Range | Purpose |
|---|---|---|
| Development | 2008-01-01 → 2021-12-31 | GFC, the UK's own 2010s austerity/low-rate era, the 2016 Brexit referendum shock, 2020 COVID |
| Validation | 2022-01-01 → 2024-12-31 | Genuinely out-of-sample; includes the September 2022 UK mini-budget/gilt crisis and sterling's own record low, and — per the now-confirmed USD/JPY finding (`reports/FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`) — a period independently established as a genuine dollar-strength/volatility outlier |
| Holdout (reserved) | 2025-01-01 → present | Untouched by any hypothesis until a full assembled strategy is ready |

**A standing caution carried into this pair's own hypothesis testing, stated explicitly here**: since the
2022-2024 validation block is now independently confirmed as a statistical outlier for USD/JPY specifically
(elevated trend/volatility relative to its own history), any GBP/USD hypothesis whose evidentiary case rests
mainly on this window should be read with the same elevated default skepticism already adopted for USD/JPY,
pending its own pair-specific confirmation of whether the same outlier status holds for GBP/USD (not yet
checked).

## 4. Variant budget

**40 trials**, declared fresh for GBP/USD (RESEARCH_RULES.md 0.24 pt.8), tracked via a dedicated, never-pooled ledger
(`engine/fxgold_gbpusd_variant_budget.py` → `reports/fxgold_gbpusd_variant_budget_log.jsonl`).

## 5. Session/timezone and volume policy

Identical standing rules to USD/JPY, EUR/USD, and XAU/USD: corpus stays in UTC (convert explicitly, DST-aware,
via `engine/fx_corpus.py`'s `to_session_time()` when needed); volume is **never** permitted as the basis for a
hypothesis on this pair (RESEARCH_RULES.md 0.24 pt.3).

## 6. What this audit does not do

Data-quality and split-design audit only — no claim about any specific hypothesis's own merit.
