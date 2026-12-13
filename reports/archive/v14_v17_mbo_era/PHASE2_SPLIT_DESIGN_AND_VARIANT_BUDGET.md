# Phase 2 — Corpus Split Design (Purge/Embargo) and Variant Budget Declaration

Addresses the two remaining named Phase 2 deliverables in RESEARCH_RULES.md §4's pipeline ("Corpus audit +
OHLCV schema/roll validation + split design + variant budget") and items 3-4 of
`PHASE1_SYNTHESIS.md` §7's priority list.

## 1. Split design — purge/embargo mapped onto the walk-forward split

**Implementation**: `engine/features/purged_cv.py`. **Validated against the actual corpus dates**:
`scripts/validate_purged_cv_split.py` (output below).

RESEARCH_RULES.md §0.8's provisional split (2020-2023 development/walk-forward, 2024 validation, 2025
one-shot holdout) is annual-block-shaped. AFML Ch.7's own `PurgedKFold` examples are k-fold-shaped
— this was flagged as an unfinished mapping (`PHASE1_KNOWLEDGE_MAP.md` candidate #19) and is now
resolved:

- **Fold structure**: expanding-window, annual test blocks. Fold 1 trains on 2020, tests on 2021;
  Fold 2 trains on 2020-2021, tests on 2022; Fold 3 trains on 2020-2022, tests on 2023. This
  directly matches the provisional split's own year-block language rather than inventing a new
  shape.
- **Purge and embargo are the same mechanic at every chronological boundary** in the whole split
  — inside the development block's own folds, at the 2023→2024 development-to-validation boundary,
  and at the 2024→2025 validation-to-holdout boundary. `apply_purge_and_embargo` is used
  identically at all three; nothing special-cases the holdout boundary except that, per §0.8, no
  training or model-selection ever happens using 2025 dates at all.
- **`label_horizon_days` (the purge width) is deliberately not defaulted** in the code — it depends
  entirely on whichever labeling scheme Phase 5 eventually validates (e.g. a triple-barrier's max
  holding period). This mirrors `engine/features/significance.py`'s existing "no silent default"
  discipline for `block_size`. The validation script below uses a 7-calendar-day placeholder purely
  to exercise the mechanics; it is not a Phase 5 parameter and must not be read as one.
- **Embargo width**: AFML Ch.7's own heuristic (a small fraction, ~1%, of the relevant sample) applied
  to this project's actual development-block size (1,243 trading days, 2020-2023) gives **12 trading
  days (~17 calendar days)** as a reasoned starting embargo width. This is a starting point to
  refine once real per-fold sample sizes and label horizons exist, not a final figure.
- **AFML's k→T leakage diagnostic** (candidate #18 — does performance stop improving as fold count
  grows/fold size shrinks; if it keeps climbing, that's evidence of residual leakage) is implemented
  as `purge_embargo_diagnostic_k_to_t`, ready to run once real fold-level results exist (Phase 5+).

### Validation run against the actual corpus (2026-08-02)

```
Corpus: 1868 trading days, 2020-01-01 to 2025-12-31
Development (2020-2023): 1243 days
Validation (2024): 313 days
Holdout (2025, untouched until the very end): 312 days

Reasoned starting embargo width (1% of 1243 dev-block trading days): 12 trading days (~17 calendar days)

3 walk-forward folds (development block):
  Fold 1: train [2020-01-01,2021-01-01) test [2021-01-01,2022-01-01) -- 312 raw train days -> 307 after purge+embargo
  Fold 2: train [2020-01-01,2022-01-01) test [2022-01-01,2023-01-01) -- 623 raw train days -> 617 after purge+embargo
  Fold 3: train [2020-01-01,2023-01-01) test [2023-01-01,2024-01-01) -- 933 raw train days -> 928 after purge+embargo

Dev-block -> 2024 validation boundary: 1243 raw dev days -> 1238 after purge
Dev+validation -> 2025 holdout boundary: 1556 raw days -> 1550 after purge (2025 itself untouched)

Mechanics check (no surviving training date falls inside a fold's purge zone or test window): True
```

The mechanics are correct and produce sensible, small purge/embargo drops (0.4-1.6% of each fold's
training data at the placeholder 7-day horizon) — not so aggressive they gut the training set, not
so lax they leave an obvious leakage gap. **This design is ready to use as soon as Phase 5 supplies
a real label horizon**; nothing further needs building for the split mechanics themselves.

## 2. Variant-budget tracker

**Implementation**: `engine/variant_budget.py`. Append-only JSONL log
(`reports/variant_budget_log.jsonl`, not yet created — populated starting Phase 5, currently 0
trials logged) recording each trial's hypothesis ID, parameters, fold, phase, bet count, Sharpe
ratio, and full return series. Storing the full series (not just a summary statistic) is forward
compatible with MLAM Ch.8's ONC-based effective-trial-count method if that proposed RESEARCH_RULES.md edit
is confirmed — but the tracker itself implements only RESEARCH_RULES.md's existing, unconditional §0.5
requirement ("every variant tried ... logged against a cumulative trial count"), so nothing here
depends on that confirmation.

## 3. Variant budget — declared number and reasoning

**Declared budget: 45 trials for the Phase 5-9 research cycle.**

This is stated as **engineering judgement** (RESEARCH_RULES.md §6, category 3 — a reasoned estimate, not a
statistically derived or empirically validated number), grounded in:

- `PHASE1_SYNTHESIS.md` §6 logged **~70 Phase 4/5+ hypothesis-generation candidates** across the
  five books — the concrete, evidence-based count this project actually has to reason from, rather
  than an arbitrary guess or a blind port of v14.0's "18" (a smaller, single-year corpus).
- Many of those ~70 raw candidates are close variants of a small number of distinct mechanism
  families, not 70 independent ideas — e.g. the four regime/volatility-filter candidates (GARCH
  #87, Bayesian SV #81, HMM #94, trend-gate #125) are one research question (which regime signal,
  if any, helps) expressed four ways; several of Davey's ~40 combined entry ideas cluster into a
  handful of recurring themes (momentum/breakout, mean-reversion, seasonal/calendar, pattern-based).
  A rough count of genuinely distinct mechanism families across the catalog is closer to 20-25.
- **Budget = ~20-25 "first look" trials (one per distinct family) + ~10-15 follow-up/refinement
  trials (for families that show a promising but inconclusive first result and warrant one
  parameter or labeling refinement, not unlimited iteration) + a reserve of ~10 for mechanisms not
  yet in the Phase 1 catalog at all**, since RESEARCH_RULES.md §1 explicitly expects research to surface
  ideas the books didn't anticipate ("if the market teaches something unexpected, the framework
  adapts"). Summing to **~45-50**; 45 is declared as the working figure.
- This is a **planning discipline, not a hard technical stop** (`engine/variant_budget.py`'s
  `budget_status` makes this explicit) — every trial is logged and counted honestly whether it's
  the 5th or the 55th; exceeding 45 is a signal to stop and reconsider selectivity (§0.7), not
  something the tooling silently prevents. DSR's own deflation math still applies correctly at any
  actual trial count, logged or not.

**This is a starting figure, not a final one.** Phase 4 (prioritized research questions) has not
yet actually triaged the ~70-item catalog into a concrete testing order — when that happens, this
number should be checked against the real prioritized list and revised with the same reasoning
discipline if the two diverge materially. Recorded in `config/project_config.yaml`.

## 4. What this does and does not resolve

Resolves Phase 2's two remaining named deliverables (split design, variant budget) with concrete,
validated, reusable infrastructure. Does **not** resolve or depend on the 12 proposed RESEARCH_RULES.md
edits from `PHASE1_SYNTHESIS.md` §5, which remain unconfirmed — the split/embargo mechanics and
trial-logging infrastructure are useful under RESEARCH_RULES.md's existing text regardless of whether those
specific methodology refinements (e.g. ONC-based effective trial count) are ultimately adopted.
