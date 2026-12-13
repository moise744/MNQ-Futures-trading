# Phase 5 — Idea #3 (Sweep-Depletion → Absorption/Reversion or Continuation) — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.** Idea #13's
out-of-sample regime-conditioning check closed session 15 as null/inconclusive
(`reports/PHASE6_H13_KYLE_LAMBDA_CONDITIONING_RESULTS.md`), with idea #12 flagged as premature (its own
operationalization requires "regime estimators flip to fade," and this cycle has not yet produced a
validated real-time fade-flip rule — testing #12 now would mean inventing an ad-hoc regime trigger, exactly
the kind of undisciplined shortcut this framework's methodology exists to prevent). **This is idea #3
instead** — a new mechanism slot: **trial 7 of 18** (`reports/PHASE2_SPLIT_AND_BUDGET.md`).

## 1. What idea #3 is, and how it differs from idea #14/H22 (already tested)

Source document, both faces of idea #3 (Group B reversion side, line 109; Group C continuation side, line
160): **a sweep** — an aggressive burst that consumes multiple price levels, not just one tick — is
followed by either **absorption/reversion** (the swept side refills with large, sticky, slow liquidity
that resists) or **continuation** (the promoted queue at the sweep's final level is thin/pulled and signed
flow persists). This is explicitly a **multi-level** phenomenon: *"an aggressive sweep consumes N levels;
the swept side then refills..."* — genuinely distinct from idea #14/H22, which was tested (sessions 6-9)
on **every** best-price promotion regardless of how many levels were consumed in a burst, and whose own
data (`reports/PHASE6_H13_KYLE_LAMBDA_CONDITIONING_RESULTS.md`'s reruns, e.g. 2020-02-19: 77 sticky vs.
25,961 pulled vs. 1,843 ambiguous out of 27,900 total promotions) shows that population is overwhelmingly
**single-tick** promotions, not genuine multi-level sweeps. **Idea #3 asks whether H22's sticky/pulled
prediction holds up — is even stronger, or is no different — specifically among the genuine multi-level
sweeps the theory is actually describing**, as opposed to the general (mostly single-tick) population H22
already tested.

## 2. Hypothesis (H3)

**Definitions (causally computable, no look-ahead, built entirely from the existing, already-tested
best-price-promotion detection in `engine/features/queue_promotion.py`):**

- A **sweep chain** on one side accumulates depth by counting consecutive same-direction promotions on
  that side occurring within **`sweep_gap_ns = 1s`** of each other (a generous, round, pre-specified gap —
  not tuned to this corpus — chosen to be comfortably wider than typical single-promotion classification
  noise while still requiring genuine temporal clustering, the same order of magnitude as the existing 2s
  classification window). A promotion in the opposite direction, or a gap exceeding 1s since the last
  same-direction promotion on that side, resets the chain to depth 1.
- **`sweep_depth`** is recorded on each `TrackedPromotion` at the moment it is created: 1 for a standalone
  promotion, 2, 3, ... for the *n*-th consecutive same-direction promotion in an ongoing chain.
- **Sweep group:** promotions with `sweep_depth >= 3` (genuinely part of a multi-level burst) — a plain
  reading of the source text's "consumes N levels," not tuned to this corpus.
- **Single group:** promotions with `sweep_depth == 1` (an isolated, non-bursting tick move) — the
  comparison population, and also what H22's original test was overwhelmingly composed of.
- **Excluded:** `sweep_depth == 2` — a genuine ambiguous middle ground (two consecutive same-direction
  promotions could be a short chain or coincidence), excluded from both groups exactly as H4's low-volume
  episodes were excluded rather than forced into either bucket.
- Every promotion (in either group) is **still classified sticky/pulled/ambiguous exactly as H22 already
  does** — same 2s classification window, same `sticky_ratio=1.0`, same `order_index`-based true-location
  FILL/CANCEL attribution. Nothing about the classification mechanism changes; only the population it is
  computed over is stratified further, by an orthogonal tag (the same architectural pattern already used
  twice this cycle for H7c's round-number tag and H11's verification tag).

**H3 (primary):** **Among the sweep group only**, sticky-classified terminations show a more reversionary
(more negative, existing sign convention) forward price response than pulled-classified terminations —
i.e., H22's original prediction, re-tested on the specific, genuinely-multi-level population idea #3
actually describes.

**Diagnostic, not scored (reported for direct comparison, no separate pass/fail bar):** the identical
sticky-vs-pulled comparison restricted to the **single group**, to see whether the sweep-restricted effect
(if any) is stronger, weaker, or indistinguishable from the effect in ordinary single-tick promotions —
this directly answers whether "being part of a genuine sweep" adds discriminating power beyond what H22's
original, largely single-tick-dominated test already captured.

## 3. Falsification criteria — stated before looking

Same bar shape used for every hypothesis this cycle:

- **Confirms:** sweep-group sticky markout more negative than pulled on a majority of independent
  horizons, on a majority of the 4 days, with at least one horizon significant (block bootstrap, p<0.05)
  on at least 2 of 4 days in the predicted direction.
- **Actively falsifies:** sweep-group sticky markout *less* reversionary (more continuation-like) than
  pulled on a majority of days/horizons — the opposite of the prediction.
- **Null/underpowered:** no consistent sign, no significance anywhere, inconsistent across days.
- **Untestable (the H4 outcome, watched for explicitly given that experience):** if the sweep group
  (`sweep_depth >= 3`) has so few classified promotions per day that the comparison cannot be run at all,
  or can only be run on a degenerate sample (single digits), this is reported honestly as untestable, not
  forced into a confirmed/rejected/null bucket it cannot occupy — exactly as
  `reports/PHASE5_H4_ICEBERG_ABSORPTION_RESULTS.md` handled the same risk.

## 4. What would NOT count as a fair test

- Tuning `sweep_gap_ns` or the depth threshold after seeing a null or underpowered result — both fixed
  now. A different value would be a separately pre-registered trial.
- Treating the single-group diagnostic comparison as if it had its own confirmation bar — it exists only
  to contextualize the sweep-group result, per §2.
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.
- Treating a significant result as a tradable strategy — still a signal-level diagnostic (RESEARCH_RULES.md 0.16);
  no fill probability, queue position at entry, execution cost, or window constraint applied.

## 5. Method

- **Data:** same four 2020 days used throughout this cycle (2020-01-02, 2020-03-13, 2020-06-15,
  2020-03-20), first 300,000 events each — discovery/falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
  (Not the four idea-#13 out-of-sample days — those were drawn specifically to avoid the days already used
  for #18/#14-H22 comparison; this test needs the *original* four precisely because their sticky/pulled
  populations are already characterized, making the sweep-vs-single decomposition directly interpretable
  against known totals.)
- **Extension required:** `QueuePromotionClassifier` gains two more opt-in constructor parameters,
  `sweep_gap_ns: int | None = None` and `sweep_depth_threshold: int = 3` (defaults preserve exact existing
  behavior for every current caller — H7a/b/c, H11 — verified by regression test). When set: `TrackedPromotion`
  gains a `sweep_depth: int` field, computed at promotion-detection time from per-side chain-tracking state;
  and four additional `MarkoutTracker`s (`sweep_sticky`, `sweep_pulled`, `single_sticky`, `single_pulled`),
  populated at classification time (window end, unchanged) by crossing the existing sticky/pulled outcome
  with the sweep/single/excluded depth bucket. No duplicate promotion-detection or attribution logic.
- **Significance:** `block_bootstrap_difference`, `block_size=15`, `n_bootstrap=2000` — unchanged from
  every prior test this cycle.
- **Right-censoring:** `count_by_horizon` reported alongside every mean.

## 6. Variant-budget bookkeeping

Idea #3 is a new mechanism slot: **trial 7 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7
[H7a/H7b/H7c] = trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial 6, idea #3 = trial 7).
