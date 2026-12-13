# Phase 5 — Replication of H7c (Round-Number Forward Price Response) — Results

Pre-registration: `reports/PHASE5_H7C_ROUND_NUMBER_REPLICATION_PREREGISTRATION.md`, written and committed
before any number below was computed. Script: `scripts/test_h7c_round_number_replication.py`, reusing
`test_h7c_round_number_response.py`'s `run()` unchanged. All nine pre-registered 2020 days present, full-size,
processed successfully (300,000 events each).

## 1. A correction to the script's own summary line, caught before writing this up

The script's aggregation printed *"Combined across all 13 days: total days with >=1 significant negative
horizon = 2 (pre-registered confirmation bar: >=2)"* — which looks like a pass. **This is a bug in the
summary logic, not in the underlying data**: it counted any day with *at least one* significant horizon,
but the pre-registration's own confirmation criterion (§4) requires significance *"at a majority of their
independent horizons"* — i.e., at least 2 of each day's 3 independent horizons (100ms/collapsed-short, 5s,
30s), matching how the original 2020-03-13 result was read (2 of 3 horizons significant). Re-checked by hand
against the printed per-horizon output before trusting the aggregate figure, per this project's standing
"verify via boundary case" discipline.

## 2. Corrected reading against both pre-registered confirmation legs

**Leg 1 — majority of days showing majority-negative horizons:**

| | Days majority-negative | Total | % |
|---|---|---|---|
| Original 4 | 3 (01-02, 03-13, 03-20) | 4 | 75% |
| New 9 | 3 (05-01, 07-01, 08-03) | 9 | 33% |
| **Combined 13** | **6** | **13** | **46%** |

**Not a majority.** Adding the nine new days reverses the original sample's majority-negative reading —
six of the new nine days point the *positive* (continuation-favoring, opposite-of-predicted) direction at a
majority of their own horizons.

**Leg 2 — at least 2 days significant at a majority of their own independent horizons, predicted direction:**

- 2020-03-13 (original): 2 of 3 horizons significant (100ms p=0.015, 5s p=0.013) — qualifies.
- 2020-08-03 (new): only 1 of 3 horizons significant (5s p=0.005; 30s p=0.0500, not strictly <0.05, tagged
  "not significant" by the tool itself; 100ms p=0.14) — **does not qualify** under the same same-day-majority
  standard the original day was held to.
- No other day (original or new) has more than 1 significant horizon.

**Only 1 day qualifies, not the required 2.**

## 3. Classification

**Both pre-registered confirmation legs fail. H7c does not replicate — reclassified from INCONCLUSIVE to
NOT SUPPORTED on the extended 13-day sample.** The original four-day "directionally suggestive" reading
(3 of 4 days negative) does not hold up: tripling the day count brings the majority-negative share down to
46%, and the one new nominally low-p day (2020-08-03) falls short of the same multi-horizon significance
standard 2020-03-13 met. This is the same pattern already seen twice elsewhere in this cycle — idea #15 and
idea #14/H22 both weakened on additional data — now observed a third time, for idea #7's own directional
sub-test.

**What this changes for idea #7 overall**: H7a (queue-size structural finding) is unaffected — it remains
cleanly validated and is not what this replication tested. But H7c was the one still-open piece of idea #7's
directional case, and a materially cheaper, execution-agnostic replication is not what would have made a
subsequent execution-method re-test (§3 of `reports/MBO_NATIVE_ML_EVALUATION.md`) worthwhile for idea #7
specifically — it needed the underlying direction to actually hold up first, and it did not.
**Idea #7's overall standing is now: H7a VALIDATED (structural fact); H7b INCONCLUSIVE/underpowered; H7c NOT
SUPPORTED on replication; Step 8 (passive realizability) already NOT SUPPORTED.** No leg of idea #7 currently
supports pursuing an execution-method re-test for this specific mechanism — the directional premise itself
is no longer standing on suggestive evidence once tested at scale.

## 4. What this means for the cheaper-alternative plan overall

`reports/MBO_NATIVE_ML_EVALUATION.md` §6 named two execution-killed candidates: idea #7 and idea #1-refined
("trial 12"). This result removes idea #7 from serious consideration for an execution-method re-test — its
own directional signal did not survive the same scrutiny (more data) that this project's discipline already
applied successfully to three sibling results. **Idea #1-refined remains the stronger, still-standing
candidate**: unlike idea #7, its directional pattern was itself REPLICATED (not just originally observed) on
the full nine-day extension in the v14.0 cycle (`reports/PHASE5_H1_POST_TOUCH_REPLICATION_RESULTS.md`) —
the population-level signal has already cleared the same bar idea #7 has now failed. Its Step 8 failure mode
(94%+ non-fill rate, a structural mismatch between what makes the signal real and what a passive order needs
to fill) is also a cleaner, more directly execution-method-relevant failure than idea #7's fill-quality
problem was. **If an execution-method re-test is pursued next, idea #1-refined is now the sole well-evidenced
candidate remaining, not one of two.**

## 5. What this does NOT establish

- 2020-only (RESEARCH_RULES.md §0.20/§0.8); nothing here may calibrate a 2026 threshold.
- Does not reopen or weaken H7a's own, separately validated structural finding.
- Does not itself test idea #1-refined under any execution assumption — that remains a distinct, not-yet-run
  next step.
- The p=0.05-exactly boundary case (2020-08-03's 30s horizon) is reported using the same strict `<0.05`
  convention `run()` itself already applies (tagged "not significant" by the tool) — not a judgment call made
  after seeing the result.

## 6. Multiple-comparisons / variant-budget bookkeeping

Replication of an existing trial (idea #7, trial 3) — no new slot consumed, per the same convention already
applied to the idea #1-refined/idea #15/idea #14/H22 replications.
