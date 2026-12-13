# Phase 5 — Hypothesis MM Results: Idea #1-Refined, Passive-Exit Cost Model — NOT SUPPORTED

**Result: NOT SUPPORTED.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_MM_PREREGISTRATION.md`
— construction, cost model, and decision rule were fixed before this script was run. Full console output and
script: `scripts/test_h1_passive_exit_cost_viability.py`.

## 1. Verification, before trusting any result

Every one of the 7 days' own `n_thick_pulled_signals` count matches `PHASE5_H1_POST_TOUCH_STEP8_RESULTS.md`'s
own already-published table **exactly** (22, 3, 7, 56, 9, 28, 24) — strong, direct confirmation that this
script's reuse of `ThinBookImpactClassifier` correctly reproduces the already-validated entry-signal detection,
not a new, silently-diverging implementation. All 7 days paired with **zero** side-count mismatches between
entries and exit-simulator resolutions. A single-day boundary check was run and verified before the full batch,
per this project's own "verify via boundary case" discipline.

## 2. What was tested

136 paired trades across the 7 usable 2020 days (22 blocked by exit-side occupancy — a second "pulled" signal
firing while the first's own passive exit order was still pending, correctly dropped rather than double-counted).
Entry: aggressive, unchanged from the already-tested, cost-failed combination. Exit: a passive order on the
opposite side, tracked via `PassiveFillSimulator`'s `request_join()` mode (pessimistic fill bound), with a
30-second aggressive fallback for non-fills.

## 3. Result

**Passive-exit fill rate: 4 of 136 (2.9%)** — even lower than Step 8's own passive-*entry* fill rate (5.93%
optimistic / 2.96% pessimistic). Gross mean P&L per trade (before any cost): **+0.2335 pts** — barely positive.

| Cost level | Net mean per trade | Clears? |
|---|---|---|
| LOW | −0.7592 pt | No |
| MEDIUM | −1.2592 pt | No |
| HIGH | −2.2592 pt | No |

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** — does not clear even the LOW cost tier.

## 4. Interpretation

**Established fact**: a passive exit does not rescue this mechanism's cost-viability problem. With a 2.9% fill
rate, 132 of 136 trades exit via the aggressive fallback anyway — meaning the passive-exit design, in practice,
barely differs economically from the already-tested pure-aggressive combination it was meant to improve on.

**A coherent, mechanism-level explanation, not just a statistical outcome**: the same underlying dynamic that
made passive *entry* unfillable (Step 8's own finding — a "pulled" classification requires the book to be
moving fast/cancellation-dominant right at the touch) plausibly extends, in a softer form, to the exit leg too
— a market that just produced a confirmed cancellation-driven liquidity evacuation is not a calm, resting-order-
friendly environment for the following 30 seconds either, even on the opposite side of the book. This is a
genuinely new, if modest, piece of evidence about *why* this mechanism resists cost-effective execution under
essentially every reasonable order-type combination now tested (aggressive/aggressive, passive/n-a, aggressive/
passive) — not merely "one more no."

## 5. Disposition

**Closed as NOT SUPPORTED (RESEARCH_RULES.md 0.17 Category A).** This is the third independent execution-method test of
idea #1-refined's own already-real, already-replicated directional signal, and the third to fail — aggressive/
aggressive (cost), passive entry (realizability), and now aggressive/passive exit (cost, via a near-total
absence of exit fills). Per RESEARCH_RULES.md 0.21, this specific mechanism's execution-viability question is now
considered thoroughly explored under the realistic order-type space this project's own MBO infrastructure can
model; further execution-method variants on this exact signal are deprioritized absent genuinely new evidence
(a materially different confirmation-delay window, a different instrument, or new data) — not declared
impossible, but no longer a priority use of remaining research effort. The underlying directional finding
itself (`PHASE5_H1_POST_TOUCH_REPLICATION_RESULTS.md`) remains valid, replicated research of record, unaffected
by any of these three execution-viability failures — a real signal that has not yet been found tradable under
any tested execution design, an honest, complete characterization per RESEARCH_RULES.md §6.

## 6. Variant budget

Trial logged: `hypothesis_id="H_MM_h1_passive_exit_cost_model"`, trial_id 67, phase 5. Genuine MNQ trial count
now **64 of 75, 11 remaining.**
