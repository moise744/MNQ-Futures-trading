# Phase 5 — Idea #11 (Verified-Stickiness Defensive Filter) — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.** Idea #7 (round-number
battleground) is now fully tested for this cycle (H7a validated, H7b/H7c inconclusive —
`reports/PHASE5_H7_ROUND_NUMBER_RESULTS.md`, `reports/PHASE5_H7C_ROUND_NUMBER_FORWARD_RESPONSE_RESULTS.md`)
and session 12's own recommended next step was idea #11 or #4. This is idea #11 — **trial 4 of 18**
(`reports/PHASE2_SPLIT_AND_BUDGET.md`), a new mechanism slot, not a sub-trial of an existing one.

## 1. What idea #11 is, and how it differs from H22 (already tested)

Source document (`.../MNQ-MES_Microstructure_Testing_Framework_TWO-BOOK_FINAL.md`, line 123): **"#11 —
Verified-stickiness defensive filter. STATUS: CORE. = the H22 'hold vs. reset' test."** Setup: *"before
leaning on a visible wall (#4/#6/#7), verify it actually holds under pressure rather than being pulled."*
Operationalize: *"require the wall to absorb ≥X aggressor volume without net cancellation before trusting
it."*

**This is related to, but distinct from, idea #14/H22 (already tested in session 6-9,
`reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`).** H22 classifies a promotion's fill/cancel character
**retrospectively, at a fixed window's end** (2s after promotion) — useful as a mechanism diagnostic, but
not directly actionable, because at the moment a live engine would need to decide whether to trust a wall,
the window hasn't elapsed yet and the eventual classification isn't known. **Idea #11 asks a different,
more operational question: can a wall's stickiness be verified in real time, causally, at the earliest
confirmable point (RESEARCH_RULES.md 0.5), and does trusting it *only once verified* actually improve the outcome
compared to trusting an unverified promotion?** This is the gap between a diagnostic classification and a
tradeable defensive filter, and it is the reason idea #11 has its own register entry distinct from #14.

## 2. Hypothesis (H11)

**Definition — "verified" (causally computable, no look-ahead):** a tracked promotion becomes **verified**
at the first moment its cumulative absorbed volume at the promoted (side, price) reaches a pre-specified
threshold **X = 5 contracts** *while cancellation has not caught up* — formally, the first event at which
`fill_volume >= 5 AND cancel_volume < fill_volume`, checked incrementally as fills/cancels are attributed
to the tracked level (reusing `QueuePromotionClassifier.on_before_mutation`'s existing order_index-based
attribution — the same mechanism already used and tested for the sticky/pulled/ambiguous classification).
If a promotion never crosses this threshold within the existing 2s classification window, it is simply
never "verified" (distinct from, but not necessarily disjoint from, ending up classified "pulled" or
"ambiguous" at window end — a promotion could verify early and still see cancels catch up later; this
overlap is reported as a diagnostic, not treated as a contradiction).

**X = 5 contracts is chosen now, before looking at any data this session, as a modest, round, plausible
absolute threshold — not fit to any distribution observed in this or a prior session.** (H7a's queue-size
results are reported only as *differences* between round/non-round groups, not as absolute initial-size
distributions, so there is no prior-session number this threshold could have been reverse-engineered
from). If H11 is pursued further, a sensitivity check at 2x/0.5x this threshold would be a reasonable
robustness note but is explicitly **not** part of this pre-registration and would not be run before this
primary test completes, to avoid threshold-shopping.

**H11 (primary):** Promotions that become **verified** show, from the **moment of verification** (`t_v`),
a more reversionary (more negative, existing sign convention: positive=continuation, negative=reversion)
forward price response than the **unconditional baseline** — all classified promotions (sticky + pulled +
ambiguous pooled, exactly as already computed by the existing classifier), measured from their **moment of
promotion** (`t_0`), at one or more of the horizons 100ms/500ms/1s/5s/30s.

This is the direct test of the defensive-filter claim: **is a just-verified wall a better forward-looking
entry point than an average, unverified promotion?** If yes, verification adds real signal beyond the bare
promotion event, and #11 is supported as a legitimate filter. If no — if the verified cohort's forward
response is no more reversionary (or less) than the unconditional baseline's — then verification does not
earn its keep as a filter, however intuitive the "wait for confirmation" idea sounds.

**Diagnostic, not a scored hypothesis (reported for context, no pass/fail bar):** within the verified
cohort only, the **paired** comparison of markout measured from `t_0` (promotion instant) against markout
measured from `t_v` (verification instant) for the *same* promotions. This isolates the **cost of
waiting** — if `t_v`'s markout is less reversionary than `t_0`'s for the same promotions, part of the move
already happened before verification could confirm it, a concrete illustration of RESEARCH_RULES.md 0.11's
"right-but-early" risk turned into "right but the edge decayed while confirming." This is reported
honestly regardless of what H11 primary finds, but is not itself confirmed/falsified against a bar, since
it is expected almost by construction that *some* decay occurs (t_v > t_0 always) — the question is
magnitude and whether it consumes the entire edge H11 finds, not whether it exists at all.

## 3. Falsification criteria — stated before looking

- **Confirms:** verified-cohort markout (from `t_v`) is more negative than the unconditional baseline
  (from `t_0`) at a majority of the independent horizon measurements (per `reports/
  PHASE5_H7C_ROUND_NUMBER_FORWARD_RESPONSE_RESULTS.md`'s documented finding that 100ms/500ms/1s collapse
  to one effective observation on this corpus — so 3 independent horizons per day: collapsed-short, 5s,
  30s), on a majority of the 4 days, **with at least one horizon significant (block bootstrap, p<0.05) on
  at least 2 of 4 days** in the predicted direction. Same bar shape as H7c's, for consistency across this
  cycle's tests.
- **Actively falsifies:** verified-cohort markout is *less* reversionary (more continuation-like) than the
  unconditional baseline on a majority of days/horizons — meaning verification is actively misleading, a
  genuine and reportable contradiction of the source document's claim.
- **Null/underpowered:** no consistent sign, no significance anywhere, inconsistent across days — read as
  "not established," parallel to H7b/H7c, given that verified promotions are expected to be a small subset
  of an already-small round-number-scale subset of all promotions (i.e., a further power constraint is
  expected going in, and is not itself evidence against the mechanism).

## 4. Method — thin extension of existing, already-tested infrastructure

- **Data:** same four 2020 days used throughout this cycle (2020-01-02, 2020-03-13, 2020-06-15,
  2020-03-20), first 300,000 events each — discovery/falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
- **Detection:** unchanged `QueuePromotionClassifier` promotion detection, unchanged 2s classification
  window, unchanged fill/cancel attribution via `on_before_mutation`'s `order_index` lookup (the same
  lesson from `reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md` about FILL records' own price field being
  unreliable under implied matching — already correctly handled, reused as-is).
- **Extension required:** `QueuePromotionClassifier` gains an opt-in `verification_threshold` constructor
  parameter (`None` by default → byte-identical behavior for every existing caller, verified by a
  regression test, exactly as `round_increment` was added in session 12). When set: a new field
  `TrackedPromotion.verified_at_ts: int | None = None`; a new `MarkoutTracker` (`self.verified`); and, in
  `on_before_mutation`, an incremental check after each FILL/CANCEL update — the *first* time
  `fill_volume >= verification_threshold and cancel_volume < fill_volume` for a given tracked promotion,
  record `verified_at_ts` and immediately call `self.verified.record_fill(ts_event=mutation.ts_event,
  price=tp.price, side=tp.direction, ...)`. No duplicate promotion-detection or attribution logic.
- **Baseline (`t_0`, unconditional):** no new code — the existing `sticky.completed + pulled.completed +
  ambiguous.completed` pools already carry `ts_event=promoted_at_ts` (i.e. `t_0`) for every classified
  promotion; pooling them in the test script gives the unconditional baseline directly.
- **Significance:** `block_bootstrap_difference`, same `block_size=15`, `n_bootstrap=2000` as every prior
  test this cycle, applied per-horizon to (verified-from-`t_v` mean) vs. (baseline-from-`t_0` mean).
- **Right-censoring:** `count_by_horizon` reported alongside every mean, per the project's standing
  effective-sample-size discipline.

## 5. What would NOT count as a fair test of H11

- Tuning `verification_threshold` after seeing a null result to find a value that "works" — 5 contracts is
  fixed for this test; a different value is a different, separately pre-registered trial.
- Treating the diagnostic `t_0`-vs-`t_v` paired comparison as if it were the primary confirmatory test —
  it answers a different question (cost of waiting) and has no pass/fail bar by design.
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.
- Treating a significant result as a tradable strategy — still a signal-level diagnostic (RESEARCH_RULES.md 0.16);
  no fill probability, queue position at entry, execution cost, or window constraint applied here. In
  particular, note that "verification" as defined is itself a **passive-fill-relevant** concept — the
  volume absorbed while *waiting* to verify is exactly the kind of information a real passive order resting
  at that level would also experience, but this test does not yet model whether *our own* hypothetical
  resting order would have been filled, partially filled, or missed during that window (RESEARCH_RULES.md 0.7) —
  that is a materially later research step (Phase 5 Step 8), not this one.

**Addendum (implementation detail, not a change to the hypothesis or method above):** to actually report
the §2 diagnostic ("cost of waiting") rather than merely gesture at it, the classifier gained one further,
equally minimal opt-in tracker, `self.verified_from_promotion`, fed at the *same* trigger instant as
`self.verified` but with `ts_event=tp.promoted_at_ts` (`t_0`) instead of the verification instant (`t_v`)
-- i.e. the identical verified-cohort promotions, anchored at the other timestamp. This changes nothing
about the primary H11 test or its data; it exists solely so the promised diagnostic has a concrete number
behind it rather than being reported qualitatively only.

## 6. Variant-budget bookkeeping

Idea #11 is a new mechanism slot: **trial 4 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7
[H7a/H7b/H7c] = trial 3, idea #11 = trial 4).
