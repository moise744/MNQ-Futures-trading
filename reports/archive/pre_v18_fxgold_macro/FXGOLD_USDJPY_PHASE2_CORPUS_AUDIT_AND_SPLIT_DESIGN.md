# FX & XAU/USD Track — USD/JPY Phase 2: Corpus Audit and Split Design

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 2. Run 2026-08-17, immediately before Hypothesis A
(`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_A_PREREGISTRATION.md`) was tested.

## 1. Data provenance and acquisition

USD/JPY 1-minute OHLC (bid-primary, ask also downloaded to derive a real `spread` column, per RESEARCH_RULES.md 0.3's
established Dukascopy compiler convention) via `xauusd-dukascopy-downloader/`, the same generalized downloader
already used for the pre-existing XAU/USD track — confirmed applicable to USD/JPY without modification (the
tool's own `--symbol` CLI flag already lists USDJPY as a "known" instrument).

- **2008-2018**: already downloaded and compiled in a prior session as auxiliary data for the XAU/USD track's
  own Hypothesis H20 (an intraday USD/JPY→gold lead-lag test, `config/project_config.yaml` xauusd_track
  section) — reused here as-is, not re-downloaded.
- **2019-2026-08-17**: downloaded fresh this session, specifically for this track's own USD/JPY research.
  6,002 of 7,280 requested (bid+ask, 2015-01-01 onward for the download command's own range) files fetched on
  the first pass; 37 failed on transient HTTP 503s / connection resets (Dukascopy's own documented per-IP rate
  limiting, RESEARCH_RULES.md-adjacent to the exact same behavior already seen and handled during the original XAU/USD
  download). A second pass re-requested only the missing/failed days (the downloader's own idempotent
  skip-existing-file behavior) and completed all 37 with zero failures.

## 2. Independent verification (deliberately re-derived, not reusing the compiler's own inspection tool — same
discipline as `xauusd-dukascopy-downloader/independent_verification.py`)

`xauusd-dukascopy-downloader/independent_verification_usdjpy.py`, run against the full compiled corpus
(2008-01 → 2026-08, 19 yearly Parquet files):

- **224 of 224 expected calendar months present, zero gaps** (2008-01 through 2026-08).
- **0 duplicate timestamps**, checked both per-year and on the full concatenated 8,364,960-row history.
- Timestamps monotonically increasing within every year file.
- OHLC invariants (`high >= max(open,close,low)`, `low <= min(open,close,high)`, `high >= low`) hold on every
  row, re-derived independently rather than trusting the compiler's own claim.
- No null OHLC values.
- All prices within a loose plausible USD/JPY sanity bound (60-200), covering the full modern floating-rate
  era with generous margin.

**Result: NO PROBLEMS FOUND.** The corpus is judged fit for use.

## 3. Split design (RESEARCH_RULES.md 0.8, 0.24 pt.8 — a fresh design for this pair, not inherited from MNQ, XAU/USD,
or any other FX pair)

Fixed by calendar year, chosen and written into Hypothesis A's own pre-registration **before** this audit's
numeric results were known (§4 of that document), so nothing about the boundaries could have been influenced
by a peek at the data:

| Block | Range | Years | Purpose |
|---|---|---|---|
| Development | 2008-01-01 → 2021-12-31 | 14 | Regime diversity: 2008 GFC/ZIRP, 2015-2018 hiking cycle, 2020 COVID cuts, early 2021 pivot |
| Validation | 2022-01-01 → 2024-12-31 | 3 | Genuinely out-of-sample; includes the 2022 aggressive hiking cycle, a materially different regime |
| Holdout (one-shot, reserved) | 2025-01-01 → present | 1.6+ | Untouched by any hypothesis until a full assembled strategy is ready for its own final check |

Chronological walk-forward, purging/embargo, and the untouched one-shot final holdout are all retained as
non-negotiable methodology (RESEARCH_RULES.md 0.8), exactly as for MNQ and XAU/USD — only the specific date boundaries
are new to this pair, justified above by its own regime structure rather than copied from either existing
track.

## 4. Variant budget

**40 trials**, declared fresh for USD/JPY (RESEARCH_RULES.md 0.24 pt.8), logged in `config/project_config.yaml`
(`fx_gold_track.variant_budget.fxgold_usdjpy_track`) and tracked via a dedicated, never-pooled ledger
(`engine/fxgold_usdjpy_variant_budget.py` → `reports/fxgold_usdjpy_variant_budget_log.jsonl`). See
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_A_PREREGISTRATION.md` §6 for the full justification of the starting
number.

## 5. Session/timezone handling

The compiled corpus stays in UTC, per RESEARCH_RULES.md 0.3. Any future hypothesis needing session-relative timing
(a London/NY/Asia-open effect) must convert explicitly via `engine/fx_corpus.py`'s `to_session_time()` helper
(DST-aware, never a fixed UTC offset), exactly as the XAU/USD track already requires.

## 6. Volume policy (RESEARCH_RULES.md 0.24 pt.3, restated for this pair explicitly)

USD/JPY is OTC/decentralized, exactly like spot XAU/USD — this Dukascopy feed's own `volume` column is
feed-specific and not consolidated market-wide volume. Per this track's own tightened policy, **volume is never
permitted as the basis for a hypothesis on this pair, under any framing or disclosure.**

## 7. What this audit does not do

This is a data-quality and split-design audit only. It makes no claim about any specific hypothesis's own
merit — Hypothesis A's own test (§5 of its pre-registration) is a separate, subsequent step, run only after
this audit passed cleanly.
