# Phase 5 — Idea #4 (Iceberg / Refreshing-Wall Absorption) — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.** Idea #11 (verified-
stickiness) is now closed for this cycle (REJECTED —
`reports/PHASE5_H11_VERIFIED_STICKINESS_RESULTS.md`), and the recommended next step was idea #4. This is a
**new mechanism slot: trial 5 of 18** (`reports/PHASE2_SPLIT_AND_BUDGET.md`).

## 1. What idea #4 is, and why it needs new tooling, not a QueuePromotionClassifier extension

Source document (`.../MNQ-MES_Microstructure_Testing_Framework_TWO-BOOK_FINAL.md`, line 217): **"#4 —
Iceberg / refreshing-wall absorption. STATUS: CORE (structural-ish)."** Setup: *"a level that keeps
absorbing far more volume than its displayed size (hidden/iceberg liquidity)."* Reasoning: *"Lehalle
confirms hidden orders are large and growing; large-tick futures have deep top-of-book but still host
icebergs."* Expected: *"levels absorbing ≫ displayed size behave as durable support/resistance."*
Falsification: *"executed-vs-displayed excess doesn't predict durability."* Operationalize: *"executed
volume ÷ displayed size at a level; test durability conditional on the ratio."*

**Why this needs a new detector.** Every prior test this cycle (`QueuePromotionClassifier`, used for idea
#14/H22, idea #7's H7a/b/c, and idea #11) classifies a promotion over a **fixed, short window** (2s) after
it happens. Iceberg detection is structurally different: it requires watching a price level for its **entire
tenure as best price** — potentially many seconds or minutes, through repeated partial depletions and
refreshes — not a fixed short window. Forcing this into the existing fixed-window machinery would either
truncate genuine iceberg episodes that outlast 2s (undercounting the exact phenomenon being tested) or
require an arbitrarily long fixed window that wastes computation on levels that promote in milliseconds.
**A new, purpose-built `IcebergAbsorptionDetector` is built**, reusing what generalizes cleanly from the
existing code — the same `on_before_mutation`/`on_event` two-hook pattern, the same `order_index`-based
true-resting-location attribution for FILLs (RESEARCH_RULES.md 0.15's implied-matching lesson,
`reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md`), the same CLEAR-triggered reset, and the same `MarkoutTracker`
-based forward-response measurement with the same continuation/reversion sign convention — but with a
genuinely different lifecycle: **an episode runs from the moment a price becomes best until the moment it
stops being best**, not a fixed 2s clock.

**An honest identification caveat, stated before any data is seen:** public MBO data cannot distinguish a
*true* hidden iceberg order (one large reserve order mechanically re-displaying itself) from *many
independent participants* naturally re-quoting at the same popular level (e.g., a round number, price #7)
as it gets consumed. Both produce identical footprints: "executed volume far exceeds any single displayed
snapshot." **This test measures the footprint (which the source document's own operationalization is
built around), not the underlying cause** — a limitation inherited directly from the source material and
worth remembering when interpreting results, not a flaw introduced here. It also means this idea has a
structural, expected connection to idea #7 (round numbers) and idea #11 (verified stickiness, now
rejected) — a level absorbing repeatedly could be a round-number-clustering artifact, a genuine iceberg, or
ordinary competitive queue turnover, and this test cannot separate the three. It measures whether the
*aggregate footprint* — regardless of cause — predicts anything about subsequent price behavior.

## 2. Hypothesis (H4)

**Definitions (causally computable, no look-ahead):**

- An **episode** is the tenure of one exact (side, price) as the best bid or best ask, from the event where
  it first becomes best to the event where a different price becomes best on that side (a **promotion**,
  reusing the exact same best-price-change detection already used and tested in
  `engine/features/queue_promotion.py`). Only top-of-book levels are tracked — a stated scope restriction,
  not an oversight: idea #4's "level" is operationalized here as "whatever price is currently best," not an
  arbitrary support/resistance level deeper in the book.
- **`max_displayed_size`**: the largest `total_size` ever observed at that (side, price) while it is the
  tracked episode, sampled on every event (not just at episode start) — captures genuine refreshing (size
  goes down, then back up, then down again) rather than only the initial display.
- **`cumulative_fill_volume`**: total FILL volume attributed to that exact (side, price) during the
  episode, via the existing `order_index`-based true-location lookup (a FILL's own `price` field is not
  trusted, per the established implied-matching lesson).
- **`ratio = cumulative_fill_volume / max(max_displayed_size, 1)`**, computed once the episode ends (the
  successor promotion occurs).
- **Classification, both pre-specified now, not fit to any distribution observed this session:**
  - **`min_cumulative_fill = 10` contracts** — episodes absorbing less than this are excluded from *both*
    groups below as too small to classify meaningfully (avoids a tiny denominator like
    `max_displayed_size=1, fill=3` reading as a dramatic "3x iceberg" when it is really just noise).
  - **`ratio_threshold = 3.0`** — an episode with `cumulative_fill_volume >= 10` and `ratio >= 3.0` is
    **iceberg-like**; one with `cumulative_fill_volume >= 10` and `ratio < 3.0` is the **non-iceberg**
    comparison group. 3.0 is chosen as a round, modest multiple comfortably above trivial queue turnover
    (ratio ≈ 1) without being so extreme it never fires.

**H4 (primary):** the successor promotion that ends an **iceberg-like** episode shows a **more
continuation-like** (more positive, existing sign convention: positive = continuation, negative =
reversion) forward price response than the successor promotion ending a **non-iceberg** episode, measured
at horizons 100ms/500ms/1s/5s/30s from the moment of that successor promotion.

**Mechanism rationale — why continuation, not reversion, is predicted here** (this is the opposite
prediction from idea #14/H22's baseline "large promoted queue → reversion," and the difference is the
point): H22's baseline story is about the *promoted* queue after a depletion — a large promoted queue means
more resistance ahead, favoring reversion. Idea #4 is about the *departing* level's own history — a level
that has already absorbed many multiples of anything ever displayed, and *still* eventually gives way, is
a much stronger signal that the level's real (possibly hidden) supply is now genuinely exhausted, not
merely that a passive quote got picked off once. This is closer to idea #3-continuation's "reset" framing
("a sweep where the promoted queue is pulled/consumed... elevated probability of continuation") — an
iceberg finally breaking is a stronger, more informative "reset" than an ordinary shallow level breaking,
and should therefore show *more* continuation once it does break, not less.

## 3. Falsification criteria — stated before looking

Same bar shape used for every hypothesis this cycle, for consistency:

- **Confirms:** iceberg-episode successor markout more positive (continuation) than non-iceberg on a
  majority of horizons, on a majority of the 4 days, with at least one horizon significant (block
  bootstrap, p<0.05) on at least 2 of 4 days in the predicted direction.
- **Actively falsifies:** iceberg-episode successor markout *less* continuation-like (more reversionary)
  than non-iceberg on a majority of days/horizons — the opposite of the prediction, a genuine contradiction
  (as happened with idea #11).
- **Null/underpowered:** no consistent sign, no significance anywhere, inconsistent across days — read as
  "not established," consistent with how every inconclusive result this cycle has been handled.

**Diagnostic, not scored (reported for context only):** episode duration and cumulative-fill distributions
for the iceberg vs. non-iceberg groups, and the fraction of all episodes each group represents — expected,
going in, to show iceberg episodes are both rarer and longer-lived, which is itself informative regardless
of what H4 primary finds.

## 4. Method

- **Data:** same four 2020 days used throughout this cycle (2020-01-02, 2020-03-13, 2020-06-15,
  2020-03-20), first 300,000 events each — discovery/falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
- **New code:** `engine/features/iceberg_absorption.py::IcebergAbsorptionDetector` — a `LevelEpisode`
  dataclass and a detector class following the established two-hook pattern
  (`on_before_mutation`/`on_event`), with two `MarkoutTracker`s (`iceberg`, `non_iceberg`) and a
  `completed_episodes` list (mirroring `QueuePromotionClassifier.classified`) retaining every finalized
  episode's ratio, duration, and classification for the diagnostic reporting above.
- **Significance:** `block_bootstrap_difference`, `block_size=15`, `n_bootstrap=2000` — unchanged from
  every prior test this cycle.
- **Right-censoring:** `count_by_horizon` reported alongside every mean, per the project's standing
  discipline.

## 5. What would NOT count as a fair test of H4

- Tuning `ratio_threshold` or `min_cumulative_fill` after seeing a null or contradicting result — both are
  fixed for this test; different values are separately pre-registered trials.
- Treating this as identifying genuine hidden iceberg orders specifically, as opposed to the aggregate
  "absorbs-much-more-than-displayed" footprint that could have several causes (see §1's identification
  caveat) — the result speaks to the footprint's predictive value, not to iceberg orders' literal existence.
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.
- Treating a significant result as a tradable strategy — still a signal-level diagnostic (RESEARCH_RULES.md 0.16);
  no fill probability, queue position at entry, execution cost, or window constraint applied.
- Extending tracking to non-top-of-book levels without a fresh pre-registration — this test is scoped to
  best-price episodes only, a stated restriction, not silently generalized after the fact.

## 6. Variant-budget bookkeeping

Idea #4 is a new mechanism slot: **trial 5 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7
[H7a/H7b/H7c] = trial 3, idea #11 = trial 4, idea #4 = trial 5).
