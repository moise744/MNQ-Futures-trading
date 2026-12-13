# MNQ — Phase 5 — Hypothesis JJJJ Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the first hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25,
v17.211). MNQ variant budget: 112 of 115 used before this trial, 3 remaining — **2 remaining after this one**,
regardless of outcome.

---

## 1. Mechanism and motivation

**MBO large-trade CLUSTER continuation** — does a short run of multiple large trades on the same side, in
close succession, predict continuation in that shared direction more robustly than a single large trade does?

**Directly, honestly motivated by this project's own already-disclosed prior finding, not a blind guess**:
Hypothesis HHHH (single large-trade continuation) found a correctly-signed, economically material near-miss
(mean=+0.9463pt, p=0.168, n=456) — but a mandatory budget-free CPCV/outlier-sensitivity follow-up
(`reports/PHASE10_HYPOTHESIS_HHHH_CPCV_ROBUSTNESS.md`) found this result was **substantially outlier-driven**:
dropping just the single largest-magnitude trade roughly halved the mean; dropping the top three collapsed it
toward zero. A follow-up isolating the stop-width variable (Hypothesis IIII) then made the fragility worse,
not better (mean collapsed to ~0, p=0.969) — the opposite of the WWW→XXX pattern this same family had
established for a different signal. **This hypothesis addresses the specific, disclosed weakness directly**:
if a single large trade's own predictive content is genuinely noisy/outlier-sensitive, a signal requiring
*multiple, independent, mutually-reconfirming* large trades before triggering should be structurally more
robust to any single outlier event, by construction — a principled extension of an already-disclosed finding,
not a repeat of the same test with a different stop (which IIII already tried and which failed).

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: the Kathy Lien Research Foundation corpus
repeatedly emphasizes reconfirmation as a distinct conviction-raising signal — "double zip" (two confirming
candles as a stronger-conviction variant of a single-candle signal), pyramiding specifically because a setup
keeps independently reconfirming (seed #91, explicitly distinguished in the corpus itself from loss-based
sizing escalation), and a first-occurrence-vs-later-occurrence signal-reliability grading family found
repeatedly throughout the corpus. **None of this is copied or reimplemented as-is** — this hypothesis is built
as an original, independently-specified quantified rule (a same-side large-trade run within a fixed time
window, on MNQ's own MBO trade tape), not a reproduction of any named BK system (Big, Scalper, Zip, BFF,
Bounce, BK dots, or any other) — none of which is a multi-trade-clustering construction per this project's own
already-cataloged seed descriptions.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: a single large trade could reflect noise (a large order that
happens to be liquidity-motivated, hedging-related, or otherwise uninformative about near-term direction) —
the CPCV diagnostic's own outlier-sensitivity finding is consistent with this. A genuine RUN of several large
trades on the same side in quick succession is a materially different, structurally less noisy signal:
consistent with either a single large participant working an order in pieces (a persistent, directional
execution algorithm), or several independent aggressive participants converging on the same side within a
short window (genuine urgency/informed flow) — either story implies a stronger, more genuine directional
pressure than one isolated print, with slower, uninformed counterparties on the other side of each individual
trade the structural losers once the cluster's own direction plays out.

**Data**: reuses this project's own already-verified MBO infrastructure exactly, no re-derivation (RESEARCH_RULES.md
0.11): `extract_trade_tape_with_side` and `dominant_outright_instrument` (from
`scripts/mbo_order_flow_imbalance_evidence_gathering.py`, already-verified trade-tape extraction and
aggressor-side mapping), `files_for_range` (from `scripts/phase5_hypothesis_uuu_mbo_short_horizon_ofi.py`,
already-verified MBO file discovery), and HHHH's own frozen 99th-percentile-of-dev-block-RTH-trade-size
threshold convention (recomputed fresh on this hypothesis's own dev-block trade population, per HHHH's own
established methodology — not literally re-borrowing HHHH's own numeric threshold, since the qualifying
population differs).

## 2. Construction, fixed in advance

- **Trade tape**: RTH (09:30–16:00 ET) trades only, dominant outright MBO instrument, side-mapped
  (BID=buy-initiated, ASK=sell-initiated — the already-verified mapping).
- **Large-trade threshold**: the 99th percentile of the dev-block's own RTH trade-size distribution (frozen
  from dev-block data only, applied unchanged to validation — matching HHHH's, AAAA's, and every other
  frozen-threshold precedent in this family).
- **Cluster definition, fixed in advance**: scanning only the sequence of *large* trades (size ≥ threshold) in
  chronological order per day, a **cluster** is a maximal run of consecutive same-side large trades where each
  trade occurs within **3 minutes** of the immediately preceding large trade in the run. A large trade on the
  opposite side, or a gap exceeding 3 minutes, ends the current cluster and starts a fresh one.
- **Signal**: the moment a cluster reaches **3 or more** large trades on the same side (the timestamp of the
  3rd — or, for a longer run, only the 3rd — qualifying trade is the signal event, avoiding redundant
  re-triggering on the 4th, 5th, etc. trade of the same cluster).
- **Direction**: the cluster's own shared side (continuation predicted in that direction).
- **Entry**: the next 1-minute bar's own open (matching HHHH's convention).
- **Stop**: the signal (3rd trade's own containing) bar's own opposite extreme — a small, bar-derived, tight
  stop, matching this family's own standing small-stop/1-minute direction (RESEARCH_RULES.md v17.20).
- **Hold**: 10 minutes maximum, time-exit at the close of the 10th bar if neither stop nor target is hit
  first (matching every other trial in this family).
- **Sequential construction**: genuinely sequential from the start (no overlapping positions) — a fresh
  cluster cannot begin accumulating until the prior triggered trade's own exit, matching HHHH's own
  `last_exit_ts` gating discipline.
- **Sample/split**: development block = full-year 2020 MBO; validation block = 2026 January–May MBO (this
  project's own only two available MBO windows, matching HHHH/IIII/UUU's own established split).

## 3. Decision rule (matching HHHH's own three-gate structure exactly)

**Gate 1 (dev, statistical)**: mean trade return significantly positive (`block_bootstrap_mean`, p<0.05).

**Gate 2 (dev, materiality)**: mean trade return exceeds the family's own standing 0.5-point materiality
floor.

**Gate 3 (validation, only reached if Gates 1 and 2 both pass)**: mean trade return on the frozen construction,
applied unchanged to the 2026 Jan–May validation block, significantly positive (p<0.05).

**SUPPORTED requires all three gates to pass.** Any single failure means NOT SUPPORTED, and validation is not
touched if either dev gate fails (matching HHHH's own exact convention).

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The cluster size (3), the maximum inter-trade gap within a
cluster (3 minutes), the large-trade threshold (99th percentile, dev-frozen), the stop construction, the hold
period, and the sample/split are all frozen as of this document. **2 trials will remain in the MNQ variant
budget after this one, regardless of outcome.**
