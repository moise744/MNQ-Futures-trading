# Phase 5 — Hypothesis N Results: Long-Horizon Sign-Based Time-Series Momentum

**Result: NEGATIVE. Falsified after full evaluation, including a nominal single-lookback pass that did not
survive either multiple-testing correction or out-of-sample replication.** Executed exactly as pre-registered
in `reports/PHASE5_HYPOTHESIS_N_PREREGISTRATION.md` — no definition, threshold, or
decision rule was changed after seeing output. Scripts: `scripts/phase5_hypothesis_n_test.py`,
`scripts/phase5_hypothesis_n_2024_replication.py`.

## 1. What was tested

Sign-of-trailing-return continuation on MNQ's continuous front-month daily series, three lookbacks
(L=63/126/252 trading days), forward markouts at 5/20/60-trading-day horizons, block-bootstrap significance
(block size 63 days), 2020–2023 development block.

## 2. Dev-block results

| L (days) | Signal-days | Sign-regime changes | Horizon | mean (pts) | p | Sig? |
|---|---|---|---|---|---|---|
| 63 | 1,179 | ~64 | 5d/20d/60d | +16.0 / +23.5 / +165.7 | 0.272 / 0.538 / 0.170 | No / No / No |
| 126 | 1,116 | ~19 | 5d/20d/60d | +41.3 / **+167.3** / **+492.5** | 0.074 / **0.043** / **0.026** | No / **Yes** / **Yes** |
| 252 | 990 | ~17 | 5d/20d/60d | +26.1 / +101.9 / +150.4 | 0.442 / 0.393 / 0.684 | No / No / No |

Applying the pre-registered decision rule (Section 6): **L=63 and L=252 are falsified outright** (fewer than
2 qualifying horizons each). **L=126 nominally meets the rule** — 20d and 60d are both significant, correct-
direction, and well above the 2.0-point materiality floor (167 and 492 points respectively).

## 3. Why this is not accepted at face value — the two checks pre-committed in Section 7

The pre-registration's own §7 stated, before any result was seen, that a positive result "must be treated as
provisional, specifically requiring 2024-validation-block confirmation before being taken seriously," given
the honestly-disclosed low effective bet count (~19 sign-regime changes for L=126). Two checks were run,
neither of which was decided or specified after seeing the dev-block numbers above — both were promised in
advance:

### 3a. Cross-trial Deflated Sharpe Ratio (RESEARCH_RULES.md §0.5)

`scripts/phase5_aggregate_dsr_analysis.py` was re-run with all newly-logged trials included. **Bookkeeping
note, caught and corrected in this same session**: a diagnostic command run to verify this project's
`python -m scripts.<name>` module-invocation syntax (before writing Hypothesis N's own script) accidentally
re-executed `scripts/phase5_hypothesis_a_test.py` in full, which re-logged 3 duplicate entries (trial_ids
33–35) for Hypothesis A's already-closed baseline/expansion/contraction arms — an accidental re-run, not a
genuine new look at the data. Per this project's own append-only, no-undo variant-budget design, these
entries are **not deleted from `reports/variant_budget_log.jsonl`** (the log's integrity as an audit trail
depends on never editing history), but they are excluded from this analysis and from the project's
cumulative genuine-trial count, and the incident is disclosed here rather than silently absorbed. The figures
below use the clean, de-duplicated set (36 genuine trials: the pre-existing 32 + Hypothesis N's 3 lookback
trials + its 1 replication trial).

L=126's 20d trial (trial 37) posts SR_ann=0.509 with an **uncorrected, single-trial PSR of 1.000** — but that
PSR figure uses the raw overlapping signal-day count (n=1096) as if it were 1096 independent observations,
exactly the "bars, not bets" inflation this project's own methodology exists to catch; the honest bet count
is ~19. More decisively: **L=126/20d is not even the best-observed trial in the project's full history** —
Hypothesis D (trial 6, SR_ann=1.028) still holds that position, and Hypothesis D's own Sharpe **still fails
the DSR>0.95 bar** (DSR=0.770, 36 genuine trials) once deflated for the full multiple-testing history.
Hypothesis N's own best trial ranks well below several other already-falsified trials on annualized Sharpe
(0.509, versus D's 1.028, I's 0.893, F's 0.829) and does not change this conclusion in either direction — it
does not lead the pool, and the pool's actual leader still fails.

### 3b. 2024 out-of-sample replication

The identical L=126 signal (no new tuning, no parameter change) was applied to the 2024 validation block —
313 signal-days, only ~5 sign-regime changes (an even thinner effective sample than the dev block, as
expected from a single year at this lookback). **Zero of three horizons were significant** (5d p=0.877, 20d
p=0.420, 60d p=0.112) — the 20d and 60d point estimates are still directionally positive (+195, +538 points)
but with confidence intervals wide enough to comfortably include zero, and neither clears the pre-registered
bar. **L=126 does not replicate out of sample.**

## 4. Disposition: falsified

Combining all three pieces of evidence — the dev-block result, the cross-trial DSR check, and the 2024
replication check, all specified in advance — **Hypothesis N is falsified in its entirety.** L=63 and L=252
were clean nulls on the development block alone. L=126's nominal pass is best characterized as exactly the
kind of false positive the pre-registration's own honest power disclosure anticipated: a low-effective-bet-
count signal that produced a significant-looking result on one of three tested lookbacks, which neither
stood out once placed in the project's full multiple-testing history nor survived a single year of genuinely
new, out-of-sample data.

**Relationship to the elevated-skepticism disclosure in the pre-registration**: this result is consistent
with, not contradicted by, the recent (2026) small-tick trend-decay literature cited in the pre-registration
— it does not confirm that specific mechanism (this test cannot distinguish "MNQ never had this effect
tradeable at retail scale" from "MNQ had it and it has since decayed"), but a null result across all three
lookbacks and both confirmation checks is the outcome that account would predict.

**Does this invalidate the underlying academic finding?** No — this falsifies the specific implication tested
(a sign-of-trailing-return signal, at these three lookbacks, on MNQ specifically, over a 6-year sample with a
handful of independent regimes) on this project's own data and to this project's own evidentiary standard. It
does not and cannot speak to whether time-series momentum works at the asset-class level, across a
diversified multi-market book, or on instruments with a longer or different history — those are different
claims this project is not equipped to test with 6 years of single-instrument data.

## 5. Category 1 (trend/momentum) is now closed

Combined with Hypothesis A and D's own earlier falsifications, **every candidate identified in
`MNQ_EDGE_DISCOVERY_PHASE_SURVEY.md` Category 1 has now been tested and falsified** — short lookback
(discrete breakout, L=20d, A/D) and long lookback (continuous sign-based, L=63/126/252d, N). Per the survey
document's own summary table, Categories 2–7 were already substantially closed or explicitly deprioritized
without a new candidate. **This MNQ Edge Discovery Phase's first full candidate cycle is complete: the one
genuinely novel, well-evidenced candidate the seven-category survey produced did not survive testing.**

## 6. Variant budget

4 genuine trials logged this session (`H_N_long_horizon_momentum`): L=63, L=126, L=252 (dev block) + 1
replication check (2024 block). **Cumulative genuine count: 36/45, 9 remaining.** (The raw log file has 3
additional lines, trial_ids 33–35, from the accidental Hypothesis A re-run documented in §3a above — not
counted against the budget, not deleted from the append-only log, disclosed for audit-trail transparency.)
