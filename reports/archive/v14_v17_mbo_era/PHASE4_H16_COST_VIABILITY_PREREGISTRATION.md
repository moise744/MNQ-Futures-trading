# Phase 4 — H16/Q28 (Cost Viability): Does Any Result This Cycle Clear Realistic Transaction Costs? — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.**
`reports/PHASE4_MIDCYCLE_STOCKTAKE_2.md` found that the hypothesis register's own source document names
**two** questions to test before anything else — cost viability and estimation lag — and that neither had
been tested in 11 trials. Session 22 addressed estimation lag
(`reports/PHASE4_Q23_ESTIMATION_LAG_RESULTS.md`). **This addresses cost viability** — RESEARCH_RULES.md 0.8 / H16 /
Q28: *"does the fade family clear costs on MNQ/MES?"* — the source document's other explicitly-named "test
first" priority, and its own stated primary risk (§7: *"the whole thing may not clear costs... sub-tick
edges and small transitory volatility on liquid futures mean the fade family could net negative after
commissions and adverse selection"*).

**Foundational methodology work, not a fresh mechanism trial — no variant-budget slot consumed. Cumulative
trial count remains 11 of 18.**

## 1. Why exact commission figures are not available, and how this test proceeds honestly anyway

`config/project_config.yaml`'s own `costs:` section leaves `commission_per_side_usd`,
`exchange_fees_per_side_usd`, and `regulatory_fees_per_side_usd` **blank**, and RESEARCH_RULES.md 0.8 requires
these be confirmed with Earn2Trade/Rithmic before real deployment, not assumed. **This test does not invent
a specific verified number.** Instead, it applies a **sensitivity range** of illustrative, clearly-labeled
round-trip cost levels spanning what is plausible for CME micro-futures commission-plus-fee structures
generally (not vendor-specific, not asserted as Earn2Trade's actual schedule):

| Label | Round-trip cost | In MNQ index points (point value = $2.00, established fact) |
|---|---|---|
| LOW | $1.00 | 0.50 points |
| MEDIUM | $2.00 | 1.00 points |
| HIGH | $4.00 | 2.00 points |

**This range is a sensitivity tool, not a claim about Earn2Trade's actual pricing** — the point is to see
whether the conclusion is sensitive to the exact figure (if even the LOW end isn't cleared, the exact
number stops mattering) or genuinely depends on it (if results flip between LOW and HIGH, the real number
must be pinned down before any further conclusion is possible).

## 2. What is tested

**Reuses `engine.features.passive_fill.PassiveFillSimulator` unchanged** (idea #8's already-built,
already-tested infrastructure) — no new simulation, no new mechanism. Re-runs the same unconditional
(every-promotion) configuration already reported in `reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_
RESULTS.md`, adding one new analysis step: for the **filled-order markout** series at each horizon, under
each cancel-provenance bound, test whether the mean markout is significantly **greater than** each cost
threshold (not just greater than zero) — reusing `block_bootstrap_mean`'s existing `null_value` parameter
exactly as designed, no new statistical machinery needed.

**H16/Q28 (the question, not a directional hypothesis with a predicted sign):** does the realized,
already-measured passive-fill markout clear any of the three illustrative cost levels, on any day, under
either bound?

## 3. What counts as informative — stated before looking

- **Clears costs:** filled-order mean markout significantly exceeds a cost threshold (block bootstrap,
  p<0.05) on a given day/bound/horizon.
- **Does not clear costs:** filled-order mean markout does not significantly exceed a cost threshold, or is
  itself negative or non-significant against zero.
- This is reported **per cost level**, since the honest answer may depend on which level turns out to be
  real — not collapsed into a single verdict that hides that dependency.

## 4. What would NOT count as a fair test

- Presenting the illustrative cost range as Earn2Trade's verified schedule — it is explicitly not that,
  and any future real-money decision must use the actual confirmed figures (RESEARCH_RULES.md 0.8's activation-
  gating requirement).
- Applying costs only to the most favorable-looking result and generalizing from it — every day and bound
  already reported for idea #8 is covered, not a cherry-picked subset.
- Treating a "clears costs" result as a validated, tradable strategy — this is still an unconditional,
  every-promotion simulation (idea #8's own stated scope), not a specific mechanism's realizability, and
  still missing window realism, sizing, the equity governor, and single-slot sequencing.
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.

## 5. Method

- **Data:** same four 2020 days used throughout this cycle, first 300,000 events each — discovery/
  falsification only (RESEARCH_RULES.md 0.20). No 2026 data.
- **New code:** none beyond the analysis script itself — reuses `PassiveFillSimulator` and
  `block_bootstrap_mean` exactly as already built and tested, applying the existing `null_value` parameter
  to a cost threshold instead of zero.

## 6. Variant-budget bookkeeping

Foundational methodology work per the source document's own stated priority order — **no slot consumed.
Cumulative trial count remains 11 of 18.**
