# Phase 5 — Idea #1-Refined: Aggressive-Entry Cost Viability — Results

**SUPERSEDED (2026-08-03) by `reports/PHASE5_H1_FULL_ROUND_TRIP_COST_CORRECTION.md`.** This document's cost
comparison omitted spread-crossing cost entirely (compared gross markout directly against H16/Q28's
commission-only LOW/MEDIUM/HIGH levels) — a real error, found while building the exit-cost model this
document's own §7 called for. The correction adds realistic entry- and exit-side spread-crossing cost on top
of commission and finds the mechanism **NOT SUPPORTED, decisively** (6 of 7 usable days fail even the
corrected LOW total) — not "genuinely open" as concluded below. This document is kept unedited as the
record of that intermediate step and how the error was found, not as the standing conclusion.

Pre-registration: `reports/PHASE5_H1_AGGRESSIVE_ENTRY_COST_VIABILITY_PREREGISTRATION.md`, written and
committed before any number below was computed. Script: `scripts/test_h1_aggressive_entry_cost_viability.py`,
reusing `test_h1_post_touch_replenishment.py`'s `run()` unchanged across the same 10 already-established 2020
days (the original trial day plus the 9 replication days). All ten data files present; 3 discounted for
reliability (2020-02-03, 07-01, 11-02 — the same three already discounted in the original replication study,
consistent, not a new gap), leaving **7 usable days**.

## 1. Headline automated result — read carefully, not at face value

The pre-registered decision rule (§5), applied mechanically:

| Cost level | Round trip | Days clearing a majority of horizons | Verdict (mechanical) |
|---|---|---|---|
| LOW | 0.5 pt ($1.00) | 5 of 7 | CONFIRMED |
| MEDIUM | 1.0 pt ($2.00) | 1 of 7 | NOT SUPPORTED |
| HIGH | 2.0 pt ($4.00) | 0 of 7 | NOT SUPPORTED |

**This mechanical result must not be read as "cost-viable," and is not being reported as such.** Two
caveats, both pre-declared in principle (pre-registration §6) but requiring explicit emphasis now that real
numbers exist:

## 2. The decisive caveat: this models entry cost only, not a full round trip

`fader_points = -pulled_mean` measures the value of getting into the fade position **for free** at the
confirmation moment and marking to a future horizon — LOW's 0.5-point cost level was set to approximate a
**single, one-way spread-crossing cost** (Phase 2's own audit: MNQ trades near a 1-tick/0.25pt spread most of
the time; 0.5pt was treated as the nearest illustrative analogue to that entry cost, not a full round trip).
**Realizing this position's value requires a second transaction — the exit — which was not modeled here at
all.** An aggressive exit would add a comparable additional cost; a passive exit reintroduces exactly the
non-fill/adverse-selection problem that made the *entry* side of this mechanism passively unrealizable in the
first place (§1 of the pre-registration). **A genuine, full round-trip cost for this mechanism is therefore
closer to the MEDIUM or HIGH level tested here, not the LOW level** — and at MEDIUM, only 1 of 7 days clears;
at HIGH, zero. **Read this way, the entry-only LOW-level result is not evidence of cost viability; it is, at
most, evidence that the entry side alone is not immediately disqualifying — a materially weaker claim.**

## 3. A second caveat: the edge that exists is short-horizon and partially reverses by 30s

Of the 7 usable days, 3 (2020-04-01, 2020-05-01, 2020-08-03) show `pulled_mean` **flipping sign at the 30s
horizon** relative to the shorter horizons — the fader's favorable position at 100ms–5s partially or fully
erodes, and in two cases reverses, by 30 seconds. This matches the already-known pattern from
`reports/PHASE5_H1_POST_TOUCH_REPLICATION_RESULTS.md` (the same two 30s sign flips were already documented
there). **Whatever edge exists appears concentrated in the first few seconds after confirmation**, meaning a
realistic strategy would need a fast exit — which itself increases realized execution cost relative to a
patient exit, tightening §2's caveat further, not loosening it.

## 4. Sample-size caveat, consistent with this mechanism's already-known constraint

Several usable days have thin `pulled` cohorts (n=3 on 2020-04-01, n=7 on 2020-05-01, n=9 on 2020-09-01) —
the same genuine power constraint already flagged for this mechanism throughout this cycle (rare thick
touches, rarer still with a "pulled" resolution). The LOW-level "5 of 7 days" figure includes these thin-n
days at full weight; a more conservative reading (weighting by `pulled_n`) would give the two thickest days
(2020-08-03, n=56; 2020-10-01, n=28) disproportionate influence — both of which *do* clear LOW at the two
shorter horizons but *fail* LOW at 30s (08-03) or barely clear it (10-01) — a less uniformly positive picture
than the simple 5-of-7 day-count suggests.

## 5. Honest classification

**NOT SUPPORTED as a full cost-viability claim.** The mechanical LOW-level "confirmation" reflects an
entry-cost-only economic picture that omits exit cost entirely; once a realistic full round trip is
considered, the relevant comparison is the MEDIUM/HIGH results (1 of 7, 0 of 7) — both clearly failing, in
the same decisive direction as `reports/PHASE4_H16_COST_VIABILITY_RESULTS.md`'s original finding for idea
#8's unconditional case. **This does narrow, rather than close, the question**: unlike idea #8's unconditional
result (which failed even the most lenient assumed cost by a wide, unambiguous margin), idea #1-refined's
entry-side economics are genuinely closer to viable — the shortfall here is about missing exit-cost modeling,
not about the entry signal being uniformly too small the way idea #8's was. **A dedicated, pre-registered
exit-cost model (a realistic aggressive-exit assumption, or a fast passive-exit-with-adverse-selection model)
would be needed to actually settle cost viability for this mechanism** — not attempted here, to avoid
building and interpreting a new model within the same pre-registered pass that was scoped narrowly to the
entry side alone.

## 6. What this does NOT establish

- 2020-only (RESEARCH_RULES.md §0.20/§0.8); no 2026 calibration claim.
- Does not model exit cost, single-slot occupancy, consecutive-signal handling, or realistic aggressive-entry
  slippage beyond the flat spread-crossing assumption (pre-registration §6, as declared in advance).
- Does not reopen or change idea #7's now-closed status (§ unrelated to this test).
- Does not itself constitute Steps 9–12 (live observability, full evaluation-rule realism) even if a future
  exit-cost model does confirm viability.

## 7. What should happen next, stated as a recommendation, not started here

A dedicated Step 8b, pre-registered before running: apply a realistic **exit** cost model to the same
"pulled" cohort's forward price path (e.g., a fixed fast-exit horizon matching §3's finding that the edge is
front-loaded, priced at the same spread-crossing assumption used for entry here) and re-run the identical
LOW/MEDIUM/HIGH comparison against the resulting *net* round-trip economics. Until that is done, idea
#1-refined's cost viability remains **genuinely open, not resolved either way** — a materially more honest
state than either "confirmed" or "rejected."

## 8. Multiple-comparisons / variant-budget bookkeeping

Cost-viability application to an existing trial (idea #1-refined, trial 12), same convention as H16/Q28
itself. **No new variant-budget slot consumed.**
