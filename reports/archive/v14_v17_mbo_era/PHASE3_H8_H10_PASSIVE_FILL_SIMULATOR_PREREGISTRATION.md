# Phase 3/5 — Idea #8 (Queue-Aware Fill-Quality Infrastructure) + Idea #10 (Imbalance as a Fill-Quality Input) — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.**
`reports/PHASE4_MIDCYCLE_STOCKTAKE.md` flagged both as the recommended next steps after idea #5/#16
(trial 10, REJECTED): idea #8 as Phase 3 execution-quality infrastructure RESEARCH_RULES.md 0.7 requires
regardless of which mechanism eventually clears Phase 5 Step 8, and idea #10 as a cheap, already-scoped
re-confirmation the source document explicitly asks for ("test anyway... measure its value as a passive
fill-quality input"). Built together because idea #10's own operationalization is literally "does
imbalance predict fill quality," which requires idea #8's simulator to exist first.

## 1. Two different kinds of claim, treated differently

**Idea #8 is not a falsifiable directional hypothesis — it is a measurement tool.** RESEARCH_RULES.md 0.7.1 lists
what every fill-dependent result must report (queue position, fill probability, partial fills, missed
fills with a missed-opportunity distribution, both cancel-provenance bounds) but does not itself predict a
direction. This pre-registration therefore does **not** set a confirm/reject bar for idea #8 — it commits
to what will be *measured and reported*, honestly, whatever the numbers turn out to be, exactly as RESEARCH_RULES.md
0.7.1 requires of any future fill-dependent result.

**Idea #10 is a genuine, falsifiable, pre-registered hypothesis**, riding on top of idea #8's
infrastructure: does book imbalance at the moment of joining a queue predict fill probability and/or
post-fill markout quality?

## 2. What is simulated (idea #8)

**A hypothetical passive order joins the back of the queue at every promotion** (reusing the identical,
already-tested best-price-change detection used throughout this cycle), on both sides, unconditionally —
not tied to any specific entry signal, since this is meant to be a general-purpose baseline usable by any
future validated mechanism, not a test of one. `max_tracking_ns = 30s` (matching the longest existing
markout horizon) is the patience limit: an order neither filled nor its level depleted within that window
is treated as an effective miss (timeout), analogous to a real order-lifecycle cancel trigger (RESEARCH_RULES.md
0.7.2).

**Two cancel-provenance bounds, both reported on every fill-dependent number (RESEARCH_RULES.md 0.7.1)**, defined
cleanly rather than via an unobservable participant-identity heuristic (MBO carries no account field):

- **Optimistic bound:** the hypothetical order's queue position improves on *both* a FILL and a CANCEL of
  any order that was resting ahead of it at join time — the standard, permissive reading (a cancelled
  order's slot is genuinely, durably available).
- **Pessimistic bound:** the hypothetical order's queue position improves *only* on a FILL of an
  ahead-of-it order — cancellations of ahead-of-us orders are not trusted to represent real, durable queue
  progress. This is a deliberately simple, causal, non-forward-looking operationalization of "doubt about
  cancel provenance" (no cancel-replace/flicker detection requiring look-ahead, which MBO's lack of
  participant identity cannot support anyway) — the pessimistic bound is a genuine worst case (queue
  position can only be *proven* by real consumption), the optimistic bound a genuine best case (every
  displayed cancellation is trusted at face value). The true answer for any individual order lies somewhere
  between; reporting both, per RESEARCH_RULES.md 0.7.1, is the honest treatment.

**What is measured and reported, under both bounds, unconditionally (this is idea #8's actual output, not
a hypothesis with a pass/fail bar):**

- Fill rate (filled / (filled + missed)).
- Time-to-fill distribution, for filled orders.
- Post-fill markout (`engine.features.markout.MarkoutTracker`, existing convention) for filled orders, at
  the standard horizons.
- Missed-fill markout — what forward price response *would* have applied, computed from the moment of the
  miss (level depletion or timeout) — RESEARCH_RULES.md 0.7.1's explicit requirement: *"a strategy whose non-fills
  are systematically the profitable cases is negatively selected."*

## 3. Hypothesis (H10), riding on idea #8's infrastructure

**Definition:** at the moment a hypothetical order joins a queue, compute the standard order-book-imbalance
ratio on the **same** side being joined: `same_side_share = same_side_total_size / (same_side_total_size +
opposite_side_total_size)`, read from book state at join time (no look-ahead). **High** same-side share
(`>= 0.65`) = **favorable** (our side is the "heavy" side); **low** (`<= 0.35`) = **unfavorable**; excluded
middle (0.35–0.65), the same three-way split pattern used throughout this cycle for genuinely ambiguous
cases.

**H10 (primary):** favorable-imbalance joins show a **higher fill rate** than unfavorable-imbalance joins
(a thicker same-side queue takes longer to fully consume, so this could plausibly go *either* direction —
predicted here as *lower* fill rate for the thick/favorable case, since "favorable" in the classic
imbalance-predicts-direction sense means the level is expected to *hold*, i.e., resist depletion, which
directly implies **worse**, not better, fill probability for a passive order hoping to get filled. Stated
carefully: **favorable imbalance predicts LOWER fill probability but net-favorable post-fill markout among
whichever orders do fill** — combining Lehalle's "imbalance predicts (sub-tick) direction" finding with
RESEARCH_RULES.md 0.7's structural point that a resting order is "a free option written to the market": the cases
you most want filled (thin, about-to-move-away levels) are exactly the ones most likely to fill, and the
cases you're glad to have avoided (thick, resistant levels) are exactly the ones least likely to.

## 4. Falsification criteria for H10 — stated before looking

- **Confirms:** favorable-imbalance fill rate lower than unfavorable's, **and** favorable-imbalance
  post-fill markout (among filled orders) more positive than unfavorable's, both under at least one
  cancel-provenance bound, with the markout difference significant (block bootstrap, p<0.05) on at least 2
  of 4 days.
- **Actively falsifies:** favorable imbalance shows *higher* fill rate (opposite the structural prediction)
  or *worse* post-fill markout among fills, on a majority of days.
- **Null/underpowered:** no consistent pattern, or too few observations in a bucket (a real risk given this
  cycle's repeated experience with threshold-based splits — #4, #1).

## 5. What would NOT count as a fair test

- Treating idea #8's descriptive numbers (fill rate, time-to-fill, markouts) as themselves confirming or
  rejecting anything — they are reported, not scored, per §1.
- Tuning the 0.65/0.35 imbalance thresholds or `max_tracking_ns` after seeing a null H10 result.
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.
- Treating a confirmed H10 as a tradable rule on its own — idea #10 is explicitly repurposed to a passive
  *input*, not a standalone signal (source document, already downgraded).

## 6. Method

- **Data:** same four 2020 days used throughout this cycle (2020-01-02, 2020-03-13, 2020-06-15,
  2020-03-20), first 300,000 events each — discovery/falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
- **New code:** `engine/features/passive_fill.py::PassiveFillSimulator` — reuses the established
  promotion-detection pattern, `order_index`-based true-location attribution (the same lesson used
  throughout this cycle), and `MarkoutTracker` for forward-response measurement. The H10 imbalance slicing
  is done at the script layer over the simulator's retained per-order records, not built into the engine
  class, keeping the simulator itself general-purpose.
- **Significance:** `block_bootstrap_difference`, `block_size=15`, `n_bootstrap=2000` — unchanged.

## 7. Variant-budget bookkeeping

**Idea #8 does not consume a mechanism slot** — it is infrastructure, not a hypothesis, per §1 and per
`reports/PHASE2_SPLIT_AND_BUDGET.md`'s own distinction between tooling and holdout-eligible mechanism
trials. **Idea #10 does consume a slot: trial 11 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea
#7 [H7a/H7b/H7c] = trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial 6, idea #3 = trial 7,
idea #15 = trial 8, idea #1 = trial 9, idea #5/#16 = trial 10, idea #10 = trial 11).
