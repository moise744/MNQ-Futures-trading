# XAU/USD Phase 3 — Research Engine (Feature Library, Statistical Testing, Backtesting Harness)

**Track:** XAU/USD. **Phase:** 3 of 12 (RESEARCH_RULES.md §4). **Status:** infrastructure only — no hypothesis tested, no profitability claim (0.20). Everything below is claim-type 1/3 (§6 — established fact / engineering judgement), not statistical evidence about any candidate mechanism.

## 1. Reuse audit (RESEARCH_RULES.md 0.11 — "reuse where genuinely valid, don't port futures-specific code")

Scanned every module in `engine/features/` for MNQ/futures-specific coupling (grep for MNQ/tick/front-month/roll/Databento/contract references, then checked whether matches were functional imports or just docstring mentions):

**Confirmed genuinely data-agnostic, reused directly, no modification**: `significance.py` (block-bootstrap CI/p-value), `purged_cv.py` (fold generation, purge/embargo primitives), `bar_markout.py` (bar-close forward-return computation — despite one docstring example referencing `engine.corpus`, it has zero functional import dependency on it), `triple_barrier.py` (same), `realized_vol.py`, `rsi.py`, `adx.py`, `structural_breaks.py`, `frac_diff.py`, `corwin_schultz.py`.

**Confirmed NOT reusable, correctly excluded**: `regime.py` — actually imports `engine.book_builder.BookBuilder` and `engine.canonical` (the MBO order-book stack), genuinely MBO-specific, not a docstring-only mention. `session_vwap.py`'s `session_id` function hardcodes a fixed 23:00:00 UTC boundary, justified there as CME's documented daily-maintenance-break reopen instant — a fact about the MNQ corpus, not XAU/USD, and exactly the "hard-coded offset" RESEARCH_RULES.md 0.3 warns against; not reused (its VWAP math itself is generic but wasn't needed by any Phase 1 Tier-1 candidate).

This confirms RESEARCH_RULES.md 0.11's own prediction was accurate: the statistical/event-study layer is genuinely instrument-agnostic; only the MBO-specific and CME-session-specific pieces needed replacing.

## 2. New XAU/USD-specific modules built this phase

- **`engine/xauusd_corpus.py`** (built Phase 2) — Dukascopy loader.
- **`engine/features/xauusd_sessions.py`** — session labeling (Tokyo/London/New York, DST-aware via `zoneinfo`/`America/New_York` etc., never a fixed UTC offset), day-of-week (in session-local time, not raw UTC), month-end/quarter-end flags, and a flag for the bar immediately after the corpus's one verified weekly gap (Phase 2 §1.2). Directly supports Phase 1 Tier-1 candidates #10 (session effects), #11 (day-of-week), #16/#17 (seasonal/month-end).
- **`engine/features/xauusd_cost_model.py`** — bid/ask-crossing cost model (RESEARCH_RULES.md 0.4): `effective_fill_price` (best-case, crosses exactly to the quoted touch) and `worst_case_fill_price` (adds a stated, documented extra-slippage multiple) — the required best-case/worst-case bracket, using each bar's *actual* spread, never an assumed constant. `spread_regime_summary` reports the full distribution (min/p25/median/mean/p75/p95/max) so a cost assumption can be checked against reality rather than a single point estimate. This has no MNQ-track analogue — the MNQ corpus never had real bid/ask data at all.

## 3. Boundary-case verification (this project's own "verify via boundary case" discipline — caught real bugs on the MNQ track before, applied fresh here rather than assumed unnecessary)

Before trusting the reused `bar_markout.py` + `significance.py` pipeline against real XAU/USD data, ran two deliberate boundary cases on 2018 (a single dev-block year, 450,720 bars) via `scripts/xauusd_phase3_engine_smoke_test.py`:

1. **Null case** — signal timestamps chosen uniformly at random (n=3,000), side chosen by a coin flip, no relationship to the future whatsoever. Result: mean 60-bar markout = −0.018 points, p = 0.364 — **correctly not significant.** If this had come back significant, it would mean the pipeline has a lookahead or indexing bug and nothing built on it could be trusted.
2. **Tautological case** — side deliberately set to the sign of the *actual* forward return at the same 60-bar horizon (using future information no real hypothesis would have, on purpose). Result: mean = +0.879 points, p = 0.0000 — **correctly, unmistakably significant.** Confirms the pipeline can detect a real signal when one is definitionally present, not just always return null.

Both passed. This is the same two-sided check this project's own memory of prior sessions flags as valuable (a too-clean or too-null result can both hide a bug) — run fresh for XAU/USD rather than assumed to still hold just because the MNQ-track code once passed its own tests.

## 4. Purged/embargoed CV wired to the XAU/USD development block

`purged_cv.py`'s `generate_annual_expanding_folds` (fully generic — takes any ascending, contiguous list of years) was called with `dev_years = 2003..2018`, producing **15 expanding-window annual folds** (fold 1: train 2003, test 2004; ... fold 15: train 2003–2017, test 2018) — no code change needed, confirming this function was genuinely data-agnostic as RESEARCH_RULES.md 0.11 expected.

**A fresh embargo-days heuristic was computed from XAU/USD's own real trading-day count**, not copied from the MNQ track's figure: the development block (2003-05-05 → 2018-12-31) has **4,903 unique trading days** with data (essentially every calendar day except Saturdays, per Phase 2's gap finding). AFML's ~1% heuristic on this count gives **`embargo_days = 49`** — a materially different, independently-derived number from the MNQ track's 12 (which was sized to MNQ's own, much smaller, 1,243-trading-day development block). A sanity call to `apply_purge_and_embargo` against a synthetic date range confirmed the purge boundary correctly drops training dates whose label window would leak into a test start.

## 5. What Phase 3 deliberately did not do

No hypothesis was tested against real forward returns for any actual candidate mechanism — the null/tautological checks in §3 used a random coin-flip and a deliberately future-peeking signal specifically *because* neither is a real candidate, so running them carries no risk of quietly consuming variant-budget trials or pre-empting Phase 4/5 (0.19, 0.20). Nothing here is Discovery- or Validation-phase research; it is infrastructure verification.

## 6. Config updated

`config/project_config.yaml`'s `xauusd_track` section now records: the reused vs. newly-built module list, the 15 generated dev-block folds, and `embargo_days: 49` (derived above).
