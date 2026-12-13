# Phase 5 — Hypothesis ML1 Results: Disciplined Multivariate Regime-Conditioning Model

**Result: NOT SUPPORTED — falsified per the pre-registered decision rule.** Executed exactly as specified in
`reports/PHASE5_HYPOTHESIS_ML1_PREREGISTRATION.md`; no feature, parameter, threshold, or decision rule was
changed after seeing output. Two small, disclosed corrections were made to the pre-registration *before*
running anything (an arithmetic slip — "11" vs. the correct "10" total features — and clarifying that the
Corwin-Schultz feature needed an explicit `.shift(1)` to avoid a genuine lookahead leak, since the underlying
function is indexed at `t` using data from `(t, t+1)`) — both caught during implementation, before any result
was seen, consistent with this project's discipline that corrections belong before results, not after.
Scripts: `scripts/phase5_hypothesis_ml1_test.py`, `scripts/phase5_hypothesis_ml1_importance.py`.

## 1. Data and labels

1,170 session-aware daily bars, 2020–2023. Triple-barrier labeling (10-day vertical barrier, 2.0σ symmetric
horizontal barriers on a causal 20-day volatility estimate) produced 1,084 valid labeled events (6
right-censored, correctly dropped rather than fabricated). Label distribution: 500 upper-barrier (+1), 465
lower-barrier (−1), 119 vertical-barrier/no-touch (0) — a genuinely balanced directional split, not skewed
toward "no bet."

## 2. Main result

| Config | n_est | depth | max_feat | n_bets | mean pts/bet | SR (ann.) |
|---|---|---|---|---|---|---|
| 1/2 | 200 | 3 | sqrt/log2 | 862 | +2.73 | 0.108 |
| **3/4** | **200** | **5** | **sqrt/log2** | **828** | **+6.53** | **0.256** |
| 5/6 | 500 | 3 | sqrt/log2 | 858 | −1.09 | −0.043 |
| 7/8 | 500 | 5 | sqrt/log2 | 831 | +4.22 | 0.166 |

**Best configuration: #3 (200 trees, depth 5, `max_features='sqrt'`)** — annualized Sharpe 0.256, mean
+6.53 points per bet (clears the 2.0-point materiality floor). **DSR = 0.5683**, using the pre-registered
raw 8-trial count for `E[max SR]` — well below the required 0.95. **NOT SUPPORTED**: the materiality
condition is met but the DSR condition is not, and both are required per the pre-registered joint rule.

## 3. A grid-design finding, surfaced honestly, with a robustness check

Every `max_features='sqrt'` / `'log2'` pair produced **byte-identical** results. Checked before writing this
up, not assumed: `sqrt(10) ≈ 3.16` and `log2(10) ≈ 3.32` both round to the same integer (3) for exactly 10
input features — the two settings are numerically degenerate at this specific feature count, so the declared
"8 configurations" grid was only **4 genuinely distinct** configurations. This was not visible until the
results came back (it's a property of the feature count interacting with sklearn's rounding, not something
foreseeable from the pre-registration's design alone) — logged as a lesson for any future grid design in this
project: check whether declared hyperparameter dimensions are actually independent for the specific input
dimensionality in use, not just distinct in name.

**Robustness check, computed and disclosed rather than left unexamined**: recomputing DSR using the honest,
deduplicated 4-configuration effective trial count (`E[max SR]` under N=4 = 0.132, vs. 0.170 under the
declared N=8) gives **DSR = 0.5976** — higher than the original 0.5683, as expected with fewer trials, but
still far short of 0.95. **The conclusion is robust to this grid-design quirk in either direction.**

## 4. Feature importance (RESEARCH_RULES.md §0.5, unconditional requirement) — a coherent, corroborating negative finding

| Feature | MDI (in-sample) | MDA (out-of-fold, Δaccuracy) | SFI (out-of-fold accuracy) |
|---|---|---|---|
| vol_20d | 0.208 (highest) | +0.0024 | 0.465 |
| vol_60d | 0.155 | +0.0045 | 0.406 (lowest) |
| trend_20d | 0.127 | **+0.0106 (highest)** | 0.430 |
| trend_10d | 0.126 | +0.0081 | 0.463 |
| trend_5d | 0.105 | +0.0102 | 0.441 |
| price_location | 0.111 | +0.0046 | 0.434 |
| day_of_month | 0.087 | +0.0023 | 0.440 |
| liquidity_cs_spread | 0.049 | **−0.0012** | 0.436 |
| day_of_week | 0.023 | **−0.0023 (worst)** | 0.430 |
| near_fomc | 0.010 (lowest) | +0.0000 | 0.434 |

**Majority-class baseline accuracy: 0.4613.**

**Interpreted against the §1 mechanism, not just computed**: MDI ranks the volatility and trend features
highest — but MDI is well known to overstate importance for features a tree can easily find in-sample splits
on, without those splits generalizing (exactly the "known substitution-effect caveat" flagged in the
pre-registration). The two out-of-fold measures tell a materially different, more honest story: **MDA's
largest drops are barely above zero (+0.01 accuracy at best), and two features (day-of-week, Corwin-Schultz
liquidity) actually show *negative* MDA — removing them slightly improves out-of-fold accuracy, a textbook
sign of pure noise contribution.** **SFI is the starkest: every single feature's standalone out-of-fold
accuracy sits at or below the 0.4613 majority-class baseline.** Not one of the ten features, alone, does
better than always guessing the majority class.

**This is a coherent, mutually-reinforcing negative finding across three independent methods, not a single
ambiguous number.** The joint model's own DSR failure (§2) and the feature-level MDA/SFI findings (§4) point
the same direction from different angles: there is no real, individually-detectable signal in any of these
ten features, and the model's apparent "best" joint configuration's positive point estimate is consistent
with what 8 (or 4) chance-driven attempts would be expected to produce, not a genuine regime-interaction
effect.

## 5. Does this invalidate the mechanism?

The specific implication tested — that a Random Forest jointly conditioning on trend, volatility, liquidity,
calendar, and price-location features can recover a regime-dependent MNQ edge invisible to A–L's univariate
tests — is not supported, and the feature-importance analysis gives a genuinely informative reason why: none
of the ten input features individually carries out-of-sample signal, so there was little for a joint model to
combine in the first place. This does not rule out every possible multivariate formulation (a different
feature set, a different model class, or the deferred uniqueness-weighted bootstrap refinement could behave
differently), but it does mean this specific, disciplined, non-snooped attempt — Phase 5's first genuinely
different methodology — did not find what the proposal hoped it might.

## 6. Disposition

**H_ML1 is closed at this specification.** Thirteen hypotheses now tested across this project's Phase 5
program (twelve univariate, A–L, plus ML1): all thirteen falsified. Per this project's own reopening
discipline, any further multivariate attempt would need its own new justification (a different feature set
developed independently of this result, a different model class, or the uniqueness-weighting refinement
explicitly deferred in §6 of the pre-registration) — not a retry of this exact specification hoping for a
different draw.

## 7. Variant budget

8 trials logged (`H_ML1_multivariate_regime_conditioning`, one per hyperparameter configuration, phase 5,
"2020-2023 development block"). **Cumulative count: 14 → 22 of 45.**

## 8. ADDENDUM (2026-08-03) — RESEARCH_RULES.md §0.1 affordability check, omitted at original write-up, closed retroactively

RESEARCH_RULES.md §0.1 requires every candidate mechanism's typical stop distance to be reported against the current
$400/3%-equity affordability ceiling (6.0 points for a single MNQ contract). This was not done when this
report was first written — a real process gap, found and closed during
`reports/PHASE5_ML3_INTRADAY_NATIVE_EVALUATION.md`'s review, not at design time.

Computed directly from this trial's own `barrier_vol`/`SL_MULT` (identical definition to the pre-registration,
n=1,149 valid days): implied stop-loss distance averaged **354.6 points** (median 329.7, min 136.5, max
824.9) — **0.0% of days would have produced a stop within the 6.0-point affordability ceiling.** This is
independently decisive, on top of §2's DSR failure: even had this mechanism cleared its statistical bar, it
would have been categorically undeployable at current account size without violating §0.1's rule against
tightening a mechanism-implied stop to fit the risk budget. Full reasoning:
`reports/PHASE5_ML3_INTRADAY_NATIVE_EVALUATION.md` §4.

## 9. ADDENDUM (2026-08-03) — GAU50 dual-disclosure (RESEARCH_RULES.md §0.1, added v15.6), disclosure only, not a gate

Per RESEARCH_RULES.md v15.6's dual-disclosure requirement, the same stop distribution's dollar risk at 1 contract
(points × $2/point) reported against the named Stage 3 candidate's two binding constraints (Earn2Trade
GAU50, pending its own fresh review):

| | Risk at 1 contract | % of $1,100 daily loss limit | % of $2,000 EOD trailing drawdown |
|---|---|---|---|
| Mean | $709.19 | 64.5% | 35.5% |
| Median | $659.34 | 59.9% | 33.0% |
| Min | $273.06 | 24.8% | 13.7% |
| Max | $1,649.73 | **150.0%** | 82.5% |

**9.4% of the 1,149-day sample's stop distance would, at just 1 contract, exceed GAU50's entire daily loss
limit outright** — unaffordable even under a maximally permissive single-trade allocation policy on those
days. On a typical (median) day the stop consumes roughly 60% of the daily limit and a third of the trailing
floor at 1 contract alone, leaving little room for any other trade that day and a materially reduced margin
against the trailing floor across a losing streak. **No fixed threshold is asserted here** (per RESEARCH_RULES.md
§0.1's dual-disclosure design — a prop account's real constraint is a per-day/cumulative budget, not a
single-trade formula), but this is a materially less favorable picture than the illustrative range
(~55–140 affordable points) `reports/CAPITAL_CONSTRAINT_REVIEW_PERSONAL_VS_PROP.md` used before this exact
calculation was run — that illustration is corrected accordingly. Does not reopen or retract this trial's
DSR-based falsification.
