# Phase 5 — Idea #1-Refined: Full Round-Trip Cost Correction (Step 8c)

**This is a correction to `reports/PHASE5_H1_AGGRESSIVE_ENTRY_COST_VIABILITY_RESULTS.md`, found while
building the exit-cost model that document's own §7 recommended as the necessary next step — not a fresh
blind trial.** The underlying markout data is already fully computed and published; nothing here re-runs any
MBO processing or looks at new numbers to reverse-engineer a preferred conclusion. What changes is the **cost
formula**, corrected before re-deriving the verdict, exactly as this project's own discipline requires
(corrections happen before results are read into, not fitted after).

## 1. The error, found and disclosed plainly

The prior document's pre-registration (§4) stated: *"the illustrative LOW level (0.5 points round trip) is
treated as the closest analogue to an actual 1-tick-each-way spread-crossing cost."* **This conflates two
distinct cost components that `reports/PHASE4_H16_COST_VIABILITY_PREREGISTRATION.md` §1 explicitly defines
separately**: LOW/MEDIUM/HIGH ($1.00/$2.00/$4.00 round trip) are stated there to span *"what is plausible for
CME micro-futures **commission-plus-fee** structures"* — commission and exchange fees only. That same
document's own H16/Q28 results (§"What this does NOT establish") explicitly confirms this: *"Does not include
spread-crossing cost or slippage beyond what the passive-fill markout itself already reflects, nor any
aggressive-exit cost."* **Spread-crossing was never part of these illustrative levels — for either entry or
exit.** The prior test therefore compared a *gross* markout (no cost subtracted at all) directly against a
*commission-only* figure, silently treating spread-crossing cost as zero. This understated the true cost bar
for an aggressive-entry strategy, which by construction pays spread-crossing cost that a passive-fill
strategy (H16/Q28's original context) does not pay on entry.

## 2. The corrected cost formula, fixed before recomputing anything

A full round trip for idea #1-refined's aggressive-entry fade strategy pays, in total:

```
total_cost = commission_level (LOW/MEDIUM/HIGH, unchanged from H16/Q28)
           + entry_spread_crossing_cost   (aggressive entry, by construction — Step 8's own finding)
           + exit_spread_crossing_cost    (conservative assumption: aggressive exit, tested as the
                                            bounding case — a passive exit reintroduces the same
                                            non-fill/adverse-selection problem Step 8 found for entry)
```

Per Phase 2's own audit (cited in the prior document, unchanged here), MNQ trades near a 1-tick (0.25-point,
$0.50/contract) spread most of the time — used as the entry- and exit-side spread-crossing cost, each way,
consistent with the prior document's own number, just now added on top of commission instead of substituted
for it:

| Level | Commission (H16/Q28) | + Entry spread | + Exit spread | **Corrected total** |
|---|---|---|---|---|
| LOW | 0.50 pt | 0.25 pt | 0.25 pt | **1.00 pt** |
| MEDIUM | 1.00 pt | 0.25 pt | 0.25 pt | **1.50 pt** |
| HIGH | 2.00 pt | 0.25 pt | 0.25 pt | **2.50 pt** |

## 3. Re-applying the decision rule from the original pre-registration, unchanged, to the same fader_points

No new data. The exact `fader_points` values already computed and published in
`reports/PHASE5_H1_AGGRESSIVE_ENTRY_COST_VIABILITY_RESULTS.md`'s underlying run, re-compared against the
corrected totals above:

| Day | 100ms | 5s | 30s | Horizons clearing corrected LOW (1.00pt) |
|---|---|---|---|---|
| 2020-01-02 | +0.3125 | +0.4375 | +0.5682 | 0 of 3 |
| 2020-04-01 | +0.8333 | +0.8333 | −1.2500 | 0 of 3 |
| 2020-05-01 | +1.6429 | +1.9286 | −0.5179 | **2 of 3** |
| 2020-08-03 | +0.5379 | +0.5379 | −0.0335 | 0 of 3 |
| 2020-09-01 | +0.8611 | +0.9583 | +0.6389 | 0 of 3 |
| 2020-10-01 | +0.4509 | +0.6964 | +0.9911 | 0 of 3 |
| 2020-12-01 | +0.2865 | +0.3698 | +0.1250 | 0 of 3 |

**Only 1 of 7 usable days (2020-05-01) clears the corrected LOW total at a majority of horizons.** The
pre-registered confirmation bar (majority of usable days clearing a majority of horizons) requires at least
4 of 7 — not met, at any of the three corrected levels (MEDIUM and HIGH are strictly harder to clear, so if
LOW already fails this decisively, they fail more decisively still; not tabulated in full for that reason).

## 4. Corrected classification

**NOT SUPPORTED, decisively — not "genuinely open."** Once spread-crossing cost is correctly added on top of
(not substituted for) commission, idea #1-refined's aggressive-entry/aggressive-exit fade strategy fails to
clear even the cheapest illustrative total round-trip cost on 6 of 7 usable days. This converges with, rather
than contradicts, `reports/PHASE4_H16_COST_VIABILITY_RESULTS.md`'s original finding for idea #8's
unconditional case — a second mechanism, tested under a different (aggressive, not passive) execution
assumption specifically designed to route around its own passive-realizability failure, still does not clear
realistic costs once the full round trip is honestly accounted for. **The prior document's "genuinely open,
not resolved" conclusion is superseded by this correction and should be read as resolved: NOT SUPPORTED.**

## 5. What this does NOT establish

- 2020-only (RESEARCH_RULES.md §0.20/§0.8).
- The 0.25pt-per-side spread-crossing assumption is Phase 2's own audit-derived estimate ("near a 1-tick
  spread most of the time"), not a verified, vendor-confirmed figure — RESEARCH_RULES.md §0.8's activation-gating
  requirement (confirm real costs before deployment) remains unaffected and still required, though (as
  H16/Q28 itself found for its own conclusion) the gap here is large enough that the exact spread estimate is
  unlikely to change the qualitative verdict.
- Does not reopen idea #7's separately-closed status.
- A materially different execution design (e.g., a passive exit accepting some non-fill risk, or a shorter,
  cheaper hedged unwind) is not ruled out by this specific corrected calculation — but any such design would
  need its own explicit, pre-registered cost model before being credited, not assumed favorable by default.

## 6. Classification and disposition

**Idea #1-refined: cost viability under an aggressive-entry, aggressive-exit execution assumption is NOT
SUPPORTED.** Combined with idea #7's own now-closed status (`reports/PHASE5_H7C_ROUND_NUMBER_REPLICATION_
RESULTS.md`), **both of this project's identified execution-killed MBO candidates with real, replicated
directional signal have now been re-examined under the open execution-method regime RESEARCH_RULES.md §5 point 5
authorized, and neither survives.** This closes out the "cheaper alternative" path
`reports/MBO_NATIVE_ML_EVALUATION.md` §3 identified — it was worth trying, was tried rigorously, and produced
a genuine, informative negative result, not a wasted effort.

## 7. Multiple-comparisons / variant-budget bookkeeping

A cost-formula correction applied to an existing cost-viability check on an existing trial (idea #1-refined,
trial 12) — same convention as H16/Q28 itself. **No new variant-budget slot consumed.**
