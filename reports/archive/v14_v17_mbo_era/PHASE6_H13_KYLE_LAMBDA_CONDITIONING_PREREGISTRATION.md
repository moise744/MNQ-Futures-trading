# Phase 6 — Idea #13 (Regime Master Switch): Kyle's λ as an Out-of-Sample Conditioning Signal — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.** Idea #4 is now closed
for this cycle (untestable/underpowered — `reports/PHASE5_H4_ICEBERG_ABSORPTION_RESULTS.md`). This is a
**new mechanism slot: trial 6 of 18** (`reports/PHASE2_SPLIT_AND_BUDGET.md`) — the first formal test of
**idea #13** (the Group A "permanent/transitory regime filter," the meta-layer the hypothesis register's
own Section 2 says should govern deployment of every other idea).

## 1. What this test is, and the exploratory lead it completes

`reports/PHASE6_REGIME_CONDITIONING_EXPLORATION.md` (session 10) found a **candidate, explicitly-not-
validated** pattern across 5 already-examined days: Kyle's λ (OLS slope of price change on signed flow,
first 500 trades) was negative on every day, and its **magnitude** appeared to track which mechanism
"won" that day — the day idea #18 (continuation) clearly won (2020-01-02) had the smallest |λ| (−0.040);
the days idea #14/H22 (reversion/absorption) won or idea #18 flipped sign had larger |λ| (−0.087, −0.203,
−0.285). That report was explicit about why this is not a finding: **it was never tested out of sample**,
and the "threshold" implicit in the ranking was never separated from the very days used to generate it —
exactly the circularity `reports/PHASE5_REPLICATION_RESULTS.md` had to correct for once already (the
calendar-label story). This pre-registration exists to close that gap **before** picking up the lead
again, per that report's own §"What a real test of this would require."

## 2. Out-of-sample day selection — mechanical, not cherry-picked

**Four new 2020 days, none previously used in any test this cycle** (the four days reused throughout —
2020-01-02, 2020-03-13, 2020-06-15, 2020-03-20 — are excluded by construction). Selected by a **fixed
calendar rule stated before looking at any market data or characteristic of the days**: the third
Wednesday of February, May, August, and November 2020 — one from each remaining quarter, spread across the
year without reference to volatility, volume, or any other data-derived property:

- **2020-02-19**
- **2020-05-20**
- **2020-08-19**
- **2020-11-18**

This rule was chosen for being mechanical and reproducible (not "the calmest-looking day" or "a day I
recall was volatile"), directly avoiding the failure mode already corrected once in this project's history.

## 3. Hypothesis (H13)

**H13:** Across the four new out-of-sample days, the **magnitude** of Kyle's λ (computed identically to
the exploratory report: OLS slope over the first 500 trades) is **rank-concordant** with a **net
continuation-lean score** derived from re-running idea #18 and idea #14/H22's existing, unchanged tests on
the same days — i.e., days with **larger** |λ| lean more reversion-dominant (idea #14/H22-favoring), and
days with **smaller** |λ| lean more continuation-dominant (idea #18-favoring), replicating the *direction*
of the 5-day exploratory pattern on fresh data.

**Net continuation-lean score, defined precisely, before running:** for each day, using the existing
`test_h18_flow_persistence.py::run()` and `test_h22_queue_promotion.py::run()` (unchanged tooling,
unchanged parameters — 10s flow window, 0.5 participation threshold for #18; 2s classification window,
1.0 sticky ratio for #14/H22 — reused exactly as validated in prior sessions) at the **5s horizon**
(chosen because the exploratory table's own qualitative language ("sig. HOLDS at 5s only") repeatedly
centered on this horizon, not chosen now from the new data):

```
continuation_component = +1 if idea #18 significant (p<0.05) with positive diff at 5s
                          -1 if idea #18 significant (p<0.05) with negative diff at 5s
                           0 if idea #18 not significant at 5s
reversion_component    = +1 if idea #14/H22 prediction (sticky<pulled) HOLDS AND significant at 5s
                           0 otherwise
net_continuation_lean   = continuation_component - reversion_component
```

**Confirmation bar (stated in advance, honestly scaled to n=4):** with only 4 out-of-sample days, no
formal significance test is meaningful here — the exploratory report was explicit that "there is no
significance test that makes sense on n=5 hand-picked days," and n=4 fresh days is no different. **This is
therefore scored as a directional replication check, not a statistical test**, using Spearman rank
concordance between |λ| and `net_continuation_lean` across the 4 new days:

- **Confirms (replicates):** the rank correlation is negative (larger |λ| associates with lower
  `net_continuation_lean`, i.e. more reversion-leaning) — reported as the correlation sign and the number
  of concordant vs. discordant pairs among the `4 choose 2 = 6` pairwise comparisons, with a **majority
  (≥4 of 6) concordant** as the stated bar.
- **Falsifies:** a majority of pairs are discordant (≥4 of 6) — the opposite of the exploratory pattern.
- **Null/inconclusive:** roughly even split (3 concordant / 3 discordant), or `net_continuation_lean` is 0
  for most/all days (no discriminating signal from #18/#22 on these particular days) — read as "the
  original 5-day pattern does not clearly replicate," a legitimate and useful negative result given this
  lead was always flagged as fragile.

**Secondary, explicitly exploratory, reported but not scored:** the combined 9-point set (5 original +
4 new) is also reported for completeness, clearly labeled as mixing in-sample-generating days with
out-of-sample days and therefore **not a valid confirmation either way** — included only so a reader
sees the full picture, not to be cited as evidence.

## 4. What would NOT count as a fair test

- Choosing a different horizon than 5s after seeing that horizon's result — 5s is fixed now, matching the
  exploratory report's own emphasis, not selected from the new data.
- Treating a "confirms" result as validating idea #13 as a deployable regime switch — this is a
  directional replication check on 4 days, explicitly underpowered for a real confirmation; a genuine
  validation would need a properly-sized sample and, per RESEARCH_RULES.md 0.20, any calibration would still need
  to happen only on 2026 development-month data, never on 2020.
- Silently dropping this test's negative result if it comes back null/discordant — the exploratory lead
  was flagged as fragile precisely so a null result here would not be surprising and must be reported with
  the same weight as a positive one.
- Using 2026 data — forbidden under RESEARCH_RULES.md 0.20 regardless of outcome.

## 5. Method

- **New code required:** none beyond a small, additive change to `scripts/test_h18_flow_persistence.py`
  and `scripts/test_h22_queue_promotion.py` — both `run()` functions gain a `return {...}` of their
  already-computed, already-printed per-horizon results (diff, p, significance, direction), purely so this
  new script can read structured output instead of re-deriving it. **No existing print statement, logic,
  or parameter changes** — verified backward-compatible with `scripts/test_replication.py`'s existing
  unchanged usage (which calls both functions and discards the return value).
- **Kyle's λ:** `engine.features.regime.KyleLambdaEstimator`, unchanged, `window_trades=500`, identical to
  `scripts/check_regime_agreement.py`'s existing usage.
- **Data:** the four new days listed in §2, first 300,000/500,000 events respectively (matching each
  underlying tool's own existing default) — discovery/falsification only (RESEARCH_RULES.md 0.20). No 2026 data.

## 6. Variant-budget bookkeeping

Idea #13 is a new mechanism slot: **trial 6 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7
[H7a/H7b/H7c] = trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial 6).
