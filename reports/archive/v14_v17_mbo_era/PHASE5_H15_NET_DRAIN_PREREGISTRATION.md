# Phase 5 — Idea #15 (Best-Level Net Order Flow — Imminent-Tick-Step Signal) — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.** Idea #3 closed session
16 as REJECTED, with idea #1 and idea #15 flagged as the next candidates. This is **idea #15** — a new
mechanism slot: **trial 8 of 18** (`reports/PHASE2_SPLIT_AND_BUDGET.md`). Idea #15 is chosen over idea #1
first because it is a genuine *leading-indicator* candidate (RESEARCH_RULES.md 0.5's "earliest confirmable point"),
distinct in kind from every test run so far this cycle, all of which characterized what happens *after* a
promotion, never what precedes and might predict one. Idea #1 (thin-book conditioning) remains queued.

## 1. What idea #15 is, and how it differs from everything tested so far

Source document (line 96): **"#15 — Best-level net order flow (the large-tick adverse-selection /
imminent-tick-step signal). STATUS: CORE."** *"On a tick-locked book the spread can't widen to signal
adverse selection, so the signal is the best-queue draining without refill, ending in a discrete tick
step. Whether the step continues or reverts is then governed by #14/H22."* **Every prior test this cycle
(idea #18, #14/H22, #7, #11, #4, #13, #3) is reactive** — it characterizes forward price response
*after* a promotion or other event has already been detected. **Idea #15 is the one candidate leading
indicator**: does the best queue's own net order flow, observed *before* a promotion, look different from
a typical moment — i.e., can a promotion be anticipated, even slightly, from watching the queue drain?

## 2. Hypothesis (H15)

**Definition — net drain (causally computable, no look-ahead):** for the currently-best price on a given
side, maintain a trailing window of `total_size` snapshots (`drain_window_ns = 1s`), reset whenever the
best price changes (a fresh episode, exactly the same episode concept used for idea #4's
`IcebergAbsorptionDetector`, but here tracking the *level itself* rather than fill/cancel attribution).
Once an episode has been resident for at least `drain_window_ns` (**warm**), its **net drain** at any
moment is `total_size_now − total_size_~1s_ago`: negative means the displayed size has been shrinking
(depleting without being refilled), positive means it has been growing.

**Case group:** for every promotion (best-price change, reusing the identical, already-tested detection
in `engine/features/queue_promotion.py`) whose outgoing level was **warm** at the moment it broke, record
the net drain measured over its last full window *immediately before* the promotion — pure history, known
the instant the promotion happens, no forward dependency, no leakage even under live causal constraints.

**Control group:** at a fixed, systematic sampling cadence (every 20th warm event per side, not
conditioned on any drain value or promotion proximity), record the net drain at that moment. This
approximates the **unconditional/typical** drain distribution — most control moments are *not* about to see
a promotion, since promotions are a minority of all events, which is exactly the right comparison for
testing whether pre-promotion drain looks different from a typical moment.

**H15 (primary):** the case group's net drain is **more negative** (more depleted) than the control
group's net drain — i.e., a level is more likely to be visibly draining right before it breaks than at a
randomly chosen moment.

## 3. Falsification criteria — stated before looking

- **Confirms:** case-group mean drain is more negative than control-group mean drain, with block-bootstrap
  significance (p<0.05) on at least 2 of 4 days.
- **Actively falsifies:** case-group mean drain is *less* negative (or positive/growing) relative to
  control on a majority of days — meaning a level is no more likely to be visibly draining before breaking
  than at any other moment, or is actually *growing* right before promotions (a genuine surprise worth
  reporting as such).
- **Null/underpowered:** no consistent sign, no significance anywhere, inconsistent across days.
- **Untestable:** if too few promotions qualify as "warm" (analogous to idea #4/#3's underpowering
  experience — many promotions may occur on freshly-formed levels with under 1s of tenure, which cannot
  be included in the case group), reported honestly rather than forced into a conclusion.

**This is explicitly a Phase 3/5 mechanism diagnostic (RESEARCH_RULES.md Phase 3: "use MBO strictly to investigate
market truth... never to generate trading rules directly at this stage"), not yet a forward-actionable,
real-time predictive-alarm test.** A genuine "does crossing a live drain threshold predict a promotion
within the next H seconds, better than the base rate" test is a natural, harder follow-up (requiring a
live threshold, a firing/cooldown state machine, and forward resolution of hit/miss) — explicitly out of
scope here and flagged for a future trial if this diagnostic supports pursuing it further.

## 4. What would NOT count as a fair test

- Tuning `drain_window_ns` or the control sampling cadence after seeing a null result — both fixed now.
- Treating a confirmed result here as a validated, tradable early-warning signal — this establishes only
  whether the *retrospective* association exists, not whether a real-time threshold rule could act on it
  usefully (that is explicitly the deferred follow-up, §3).
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.

## 5. Method

- **Data:** same four 2020 days used throughout this cycle (2020-01-02, 2020-03-13, 2020-06-15,
  2020-03-20), first 300,000 events each — discovery/falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
- **New code:** `engine/features/net_drain.py::NetDrainTracker` — a new, purpose-built, minimal detector
  (Group A, distinct from the Group B `QueuePromotionClassifier` family): per-side episode/window tracking
  (reusing the identical best-price-change detection pattern used throughout this cycle), a case list and
  a control list of raw drain observations. No `MarkoutTracker` needed here — this test compares a single
  scalar's distribution between two groups, not a forward price-response curve.
- **Significance:** `block_bootstrap_difference`, `block_size=15`, `n_bootstrap=2000` — unchanged from
  every prior test this cycle, applied to the ordered (by timestamp) case and control drain-value series.
- **Reproducibility:** the control sampling cadence is a fixed, deterministic rule (every 20th warm event),
  not a random draw — no seed needed, byte-identical on re-run by construction.

## 6. Variant-budget bookkeeping

Idea #15 is a new mechanism slot: **trial 8 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7
[H7a/H7b/H7c] = trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial 6, idea #3 = trial 7,
idea #15 = trial 8).
