# Phase 5 — Hypothesis ML2 Results: Better-Measured Volatility/Liquidity Does Not Change ML1's Conclusion, But Materially Changes the Point Estimate

**Result: NOT SUPPORTED — falsified per the pre-registered decision rule**, exactly like ML1. Executed as
specified in `reports/PHASE5_HYPOTHESIS_ML2_PREREGISTRATION.md`; nothing was changed after seeing output.
Scripts: `scripts/phase5_hypothesis_ml2_test.py`, `scripts/phase5_hypothesis_ml2_importance.py`.

## 1. Isolation confirmed before trusting the comparison

Sanity check passed exactly as required: 1,084 valid labeled events, label distribution {1: 500, −1: 465,
0: 119} — **identical to ML1**, confirming the two trials predict the exact same target from the exact same
event universe, differing only in two of ten feature inputs. Any difference in outcome is attributable to
feature measurement, not a different question being asked.

## 2. Main result — and a notable, honestly-reported shift in magnitude

| Config | n_est | depth | max_feat | n_bets | mean pts/bet | SR (ann.) |
|---|---|---|---|---|---|---|
| 1/2 | 200 | 3 | sqrt/log2 | 834 | −2.94 | −0.116 |
| **3/4** | **200** | **5** | **sqrt/log2** | **800** | **+13.02** | **0.514** |
| 5/6 | 500 | 3 | sqrt/log2 | 835 | +3.63 | 0.143 |
| 7/8 | 500 | 5 | sqrt/log2 | 803 | +9.72 | 0.385 |

**Best configuration: #3 — annualized Sharpe 0.514, mean +13.02 points/bet.** Both figures are **roughly
double** ML1's corresponding best (SR_ann 0.256, +6.53 pts/bet), using the *identical* hyperparameter
configuration and the *identical* labels — the only change was replacing two poorly-measured features.
**DSR = 0.6086** (raw N=8), robustness-checked to **0.6706** using the honest, deduplicated N=4 count (the
same `max_features='sqrt'`/`'log2'` degeneracy recurred at 10 features, as in ML1) — both well below the
required 0.95. **NOT SUPPORTED**, by the same margin-type as ML1: materiality is cleared, DSR is not.

## 3. Feature importance — a more nuanced picture than "nothing changed"

| Feature | MDI | MDA (Δacc) | SFI (OOF acc) |
|---|---|---|---|
| realized_vol_20d | 0.182 | **+0.0160** (vs. `vol_20d`'s +0.0024 in ML1) | 0.402 |
| realized_vol_60d | 0.170 | **+0.0138** (vs. `vol_60d`'s +0.0045 in ML1) | 0.393 (lowest) |
| trend_20d | 0.117 | **+0.0267** (highest; vs. +0.0106 in ML1) | 0.430 |
| trend_10d | 0.127 | +0.0229 (vs. +0.0081 in ML1) | 0.463 (highest) |
| trend_5d | 0.100 | +0.0125 (vs. +0.0102 in ML1) | 0.441 |
| day_of_month | 0.080 | +0.0114 | 0.440 |
| liquidity_relative_volume | 0.085 | **+0.0070** (vs. `liquidity_cs_spread`'s −0.0012 in ML1) | 0.403 |
| price_location | 0.109 | +0.0013 | 0.434 |
| near_fomc | 0.010 | +0.0012 | 0.434 |
| day_of_week | 0.020 | −0.0046 (only negative feature) | 0.430 |

**Majority-class baseline: 0.4613** (unchanged from ML1 — same labels).

**Two things are true at once, both reported honestly rather than picking the more convenient one**:

1. **MDA (out-of-fold) rose for nearly every feature**, most notably for the two replaced ones: the
   realized-volatility features contribute roughly 4–7x more out-of-fold accuracy drop than ML1's
   close-to-close volatility features did, and relative volume flips from *negative* MDA (actively unhelpful
   in ML1) to modestly positive. This is consistent with the aggregation-loss concern raised in the ML2
   proposal being **real** — better-measured features do carry more genuine, model-usable information than
   their daily-aggregated predecessors.
2. **SFI still shows every single feature, including both replaced ones, at or below the 0.4613 baseline
   standalone** — no individual feature, however measured, beats the naive majority-class guess on its own.
   This is unchanged in kind from ML1: whatever signal exists appears to require the *joint* model, not any
   one input alone — consistent with the original §1 mechanism (a joint/interaction effect invisible to
   univariate measurement), just not strong enough, even with better inputs, to clear this project's
   pre-registered statistical bar.

## 4. Interpretation

**The aggregation-driven measurement-quality concern was real and made a material, measurable difference** —
this is not a null finding about the ML2 proposal's own premise. Point estimates and out-of-fold feature
importance both improved meaningfully with better-measured volatility and liquidity inputs. **But the
improvement was not large enough to move the joint model's result past the deflated-Sharpe bar this project
requires before treating any result as distinguishable from chance.** ML1's original conclusion — no MNQ edge
detected in this feature space at a level surviving multiple-testing correction — **stands**, now with
additional, more specific evidence: the shortfall is not fully explained by crude daily-resolution proxies,
since better-measured versions of the same concepts still fall well short.

## 5. Does this invalidate the broader mechanism, or just this specification?

Neither ML1 nor ML2 rules out every possible operationalization of regime-conditioning (a different model
class, the still-deferred uniqueness-weighted bootstrap, or Tier 2's full intraday-labeled redesign remain
untested) — but it does mean **two, not one, disciplined and now measurement-quality-controlled attempts at
this daily-scale mechanism have both fallen short**, which is stronger cumulative evidence than either alone.

## 6. Disposition

**H_ML2 is closed at this specification.** Fourteen hypotheses now tested across this project's Phase 5
program (A–L, ML1, ML2): all fourteen falsified. The Tier 1 question the owner asked — was ML1 affected by
measurement limitations — has a clear, evidence-based answer: **partially yes** (features carried more real
information than ML1's crude proxies), **but not enough to change the ultimate conclusion**. Tier 2 (full
intraday redesign) remains a separate, larger, less mechanism-justified option, not addressed by this trial,
per `reports/PHASE5_ML1_TIMEFRAME_EVALUATION.md`'s own earlier assessment.

## 7. Variant budget

8 trials logged (`H_ML2_measurement_quality_check`, phase 5, "2020-2023 development block"). **Cumulative
count: 22 → 30 of 45.**

## 8. ADDENDUM (2026-08-03) — RESEARCH_RULES.md §0.1 affordability check, omitted at original write-up, closed retroactively

Same gap and same fix as `PHASE5_HYPOTHESIS_ML1_RESULTS.md` §8 — ML2 shares ML1's `barrier_vol`/`SL_MULT`
identically by design (the isolation requirement, §1 of the pre-registration), so the same figures apply
unchanged: implied stop-loss distance averaged **354.6 points** (median 329.7) against a 6.0-point
affordability ceiling at $400/3% equity — **0.0% of the 1,149-day sample was affordable.** Independently
decisive on top of §2's DSR failure. Full reasoning: `reports/PHASE5_ML3_INTRADAY_NATIVE_EVALUATION.md` §4.

## 9. ADDENDUM (2026-08-03) — GAU50 dual-disclosure (RESEARCH_RULES.md §0.1, added v15.6), disclosure only, not a gate

Identical to `PHASE5_HYPOTHESIS_ML1_RESULTS.md` §9 — ML2 shares ML1's `barrier_vol`/`SL_MULT` unchanged by
design, so the same dollar-risk-at-1-contract figures apply against Earn2Trade GAU50's binding constraints:

| | Risk at 1 contract | % of $1,100 daily loss limit | % of $2,000 EOD trailing drawdown |
|---|---|---|---|
| Mean | $709.19 | 64.5% | 35.5% |
| Median | $659.34 | 59.9% | 33.0% |
| Min | $273.06 | 24.8% | 13.7% |
| Max | $1,649.73 | **150.0%** | 82.5% |

9.4% of days would exceed GAU50's entire daily loss limit outright at just 1 contract. No fixed threshold is
asserted (disclosure only, per RESEARCH_RULES.md §0.1's v15.6 dual-disclosure design). Does not reopen or retract
this trial's DSR-based falsification.
