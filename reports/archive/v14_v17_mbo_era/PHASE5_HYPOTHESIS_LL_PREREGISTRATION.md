# Phase 5 — Hypothesis LL: Mechanism Development + Pre-Registration
## H_S Same-Day Intraday Harvesting, RTH-Only — Final Variant on This Theme

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Tenth
new MNQ hypothesis under the v17.4-raised 75-trial budget, a single, specifically-motivated variant of
Hypothesis KK (`PHASE5_HYPOTHESIS_KK_RESULTS.md`, NOT SUPPORTED, n=632, p=0.2364) — **explicitly the last
variant to be tested on this specific same-day-harvesting theme this session**, stated upfront to pre-commit
against open-ended entry/exit parameter iteration, exactly the risk RESEARCH_RULES.md 0.2 v17.5's own anti-manufacturing
rule warns against ("if the raw mechanism is not supported, do not attempt to rescue it with technical
filters... an entry filter appears to rescue an otherwise weak or null mechanism [must be] flagged high-risk").

## 0. Why this specific variant, and why it is not an arbitrary parameter search

KK's own construction used the full ~24-hour corrected trading day (Globex-to-Globex) for both crossing
detection and the exit. **This session's own already-established, independent finding** (from the H_S
RTH-characterization diagnostic run earlier this session, `PHASE8_HYPOTHESIS_S_INTRADAY_EXECUTION_LAYER_INVESTIGATION.md`
§2) is that RTH sessions (09:30–16:00 ET) account for **79.5%** of H_S's own net 5-day move — the edge is
day-session-concentrated, not evenly spread across the full 24-hour trading day. This variant tests whether
restricting KK's own construction to RTH-only (both the crossing-detection window and the exit point) — a
single, specific change directly derived from prior evidence already on record, not a blind sweep of
alternative windows — produces a clearer result than KK's full-day version. **This is the only variant tested
on this theme beyond KK itself**; if this also comes back unsupported, this specific research thread (same-day
H_S harvesting via a VAL-crossing entry) is closed for this session, not iterated further.

## 1. Mechanism — unchanged from KK

Identical to `PHASE5_HYPOTHESIS_KK_PREREGISTRATION.md` §1. Not restated in full.

## 2. Construction (frozen) — the one change from KK, stated precisely

- **Crossing detection restricted to RTH bars only** (09:30–16:00 ET): the signal fires at the first RTH
  1-minute bar whose close is below the prior trading day's VAL. A day whose close only dips below VAL during
  overnight/Globex hours, never during RTH, produces no signal under this variant (it would have under KK).
- **Exit restricted to the RTH close** (last RTH bar before 16:00 ET), not the full trading day's final bar.
- Every other element — prior-day VAL reference, one signal per day maximum, `block_bootstrap_mean`
  (block_size=1, n_bootstrap=5000, seed=0), materiality floor 2.0 points, alpha 0.05 — **identical to KK**.

## 3. Decision rule (frozen)

**SUPPORTED** if `p < 0.05` AND `point_estimate > 0` AND `point_estimate > 2.0`. **NOT SUPPORTED** otherwise.

## 4. Variant budget

Tenth trial under the v17.4-raised 75-trial ceiling (62/75 used before this trial, 13 remaining). Logged as
`hypothesis_id="H_LL_hs_intraday_harvesting_rth_only"`, phase 5, once results are computed.
