# Phase 5 — Ideas #5/#16 (Forced-Flow Cascade / Participation-Algo Reflexive Loop, Combined) — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.**
`reports/PHASE4_MIDCYCLE_STOCKTAKE.md` (this session) reviewed all 16 surviving base mechanisms at the
9-of-18 trial mark and identified ideas #5 and #16 as the highest-priority remaining untested CORE
mechanisms. This is **trial 10 of 18**.

## 1. Why #5 and #16 are tested together, as one mechanism

Source document: **#5** (line 165, generalized, structural-limit sub-component excluded per RESEARCH_RULES.md
0.12): *"price-insensitive, self-reinforcing flow into a thinning book... detect F > μ with one-sided
aggressor persistence; measure continuation."* **#16** (line 171, generalized, structural-limit
sub-component excluded): *"a window where volume, signed imbalance, and price velocity all rise together
into a thinning book... a PoV algo trades harder as volume rises; its impact makes volume, which makes it
trade more → self-reinforcing... flag co-acceleration."* **Both describe the identical order-flow-
observable fingerprint** — sustained, self-reinforcing, one-sided aggressive flow into a thinning book,
predicting continuation while active — differing only in narrative framing (forced margin liquidation vs.
a participation-rate execution algorithm), not in what would actually be observed in MBO. Testing them as
one combined mechanism avoids two near-duplicate trials against the same signature.

## 2. How this differs from idea #18 (already tested, WEAK/MOSTLY REJECTED)

Idea #18 tested **plain persistence**: is forward response more continuation-like while a single rolling
window's participation rate exceeds a threshold? That came back weak — significant on some days, wrong-
signed on others (`reports/PHASE5_REPLICATION_RESULTS.md`). **Idea #5/#16's specific, additional
ingredient beyond plain persistence is *acceleration* — flow intensifying relative to its own recent
baseline, the "self-reinforcing... branching ratio → 1" signature idea #16 names explicitly.** This
pre-registration tests whether *that* additional ingredient, not present in #18's test, produces a cleaner
signal than plain persistence did.

## 3. Hypothesis (H5/16)

**Definition (causally computable, no look-ahead, reusing `engine.features.order_flow.RollingSignedFlow`
unchanged, two instances):**

- **Short window** (`5s`) and **long window** (`30s`) rolling signed-flow participation rates, both warmed
  up independently (`RollingSignedFlow.is_warm`).
- An event is **accelerating** when: `abs(short_rate) >= 0.5` (the same threshold idea #18 used, for direct
  comparability) **and** `abs(short_rate) - abs(long_rate) >= 0.15` — the short window is not merely
  one-sided but *more* one-sided than the longer-run baseline by a meaningful, pre-specified margin. No
  same-sign requirement between short and long windows — a fresh acceleration from a near-zero baseline is
  exactly the cleanest case idea #16 describes, and should not be excluded by requiring the (possibly
  near-zero, noise-dominated) long-window sign to agree.
- **New code**: `engine/features/flow_persistence.py::AccelerationConditionedResponse` — architecturally
  identical to the already-tested `BurstConditionedResponse` (idea #18's tool: for every qualifying trade,
  record a forward-response observation signed by the burst's direction), substituting the acceleration
  condition above for #18's plain single-window threshold. Not a new implementation pattern — the same
  composition of already-tested pieces (`RollingSignedFlow`, `MarkoutTracker`) `BurstConditionedResponse`
  already uses.

**H5/16 (primary):** forward price response conditional on being inside an accelerating episode is **more
continuation-like** (more positive, existing sign convention) than the **unconditional** baseline
(`engine.features.regime.PriceResponseEstimator`, the same tool idea #18's own test used as its baseline),
at one or more of the horizons 100ms/500ms/1s/5s/30s.

## 4. Falsification criteria — stated before looking

Same bar shape used for every hypothesis this cycle:

- **Confirms:** acceleration-conditioned response more positive than unconditional on a majority of
  horizons, on a majority of the 4 days, with significance (block bootstrap, p<0.05) on at least 2 of 4
  days in the predicted direction.
- **Actively falsifies:** acceleration-conditioned response *less* positive (or more negative) than
  unconditional on a majority of days/horizons.
- **Null/underpowered:** no consistent sign, no significance anywhere, inconsistent across days — same
  reading idea #18 itself received.
- **Untestable:** if the acceleration condition (a meaningfully rarer, stricter condition than #18's plain
  persistence) leaves too few qualifying trades, reported honestly as such rather than forced into a
  conclusion — a real risk flagged in advance given this cycle's repeated experience with rare-event
  thresholds (#4, #1).

**Diagnostic, not scored (reported for direct comparison, no separate pass/fail bar):** the same
acceleration-conditioned curve compared directly against idea #18's own already-published plain-persistence
curve (`reports/PHASE5_H18_FLOW_PERSISTENCE_RESULTS.md`) on the same days, to see whether acceleration
specifically outperforms plain persistence — this is the direct test of whether #5/#16 add anything beyond
what #18 already established, analogous to how idea #3 compared sweep-restricted against single-tick-
restricted populations.

## 5. What would NOT count as a fair test

- Tuning the short/long windows, the 0.5 threshold, or the 0.15 acceleration margin after seeing a null
  result — all fixed now.
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.
- Treating a significant result as a tradable strategy — still a signal-level diagnostic (RESEARCH_RULES.md 0.16);
  the "sharp reversion at exhaustion" half of both #5's and #16's predictions is explicitly **not** tested
  here (a separate, natural follow-up, deferred to avoid scope creep matching this cycle's established
  discipline of one clean primary claim per trial).

## 6. Method

- **Data:** same four 2020 days used throughout this cycle (2020-01-02, 2020-03-13, 2020-06-15,
  2020-03-20), first 300,000 events each — discovery/falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
- **Significance:** `block_bootstrap_difference`, `block_size=15`, `n_bootstrap=2000` — unchanged.
- **Right-censoring:** `count_by_horizon` reported alongside every mean.

## 7. Variant-budget bookkeeping

Ideas #5/#16, tested jointly as one mechanism signature: **trial 10 of 18** (idea #18 = trial 1, idea
#14/H22 = trial 2, idea #7 [H7a/H7b/H7c] = trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial
6, idea #3 = trial 7, idea #15 = trial 8, idea #1 = trial 9, idea #5/#16 = trial 10).
