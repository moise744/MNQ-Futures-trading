# Evidence-Gathering: Genuine ML-Driven Feature Discovery (MDI + MDA + SFI + PCA Cross-Check) — Closes an Open Question From This Project's Own AFML Reading

**Not a pre-registered hypothesis test. No variant-budget cost.** Directly follows from ml3's own narrow
4-feature prediction test and the owner's own explicit correction: "Lopez de Prado said we can even use ML to
DISCOVER edges and then ask if they're economically meaningful." That is this project's own already-read (but
not-yet-empirically-applied) organizing maxim from `reports/PHASE1_AFML_NOTES.md` Chapter 8: *"Backtesting is
not a research tool. Feature importance is."* This trial finally answers that chapter's own explicitly-flagged
open question, **Q8.1**: *"Does the MDI/MDA vs. PCA-ranking agreement check actually distinguish real MNQ
signal from overfitting noise on this project's own eventual feature set?"* — never before tested on real
MNQ data.

## Design

Genuinely broader than ml3's own 4-feature model, but still individually reasoned, not a kitchen sink: 9
features (`gex`, `vxn`, `own_range_5d`, `trend_5d`, `trend_10d`, `trend_20d`, `vol_20d`, `day_of_week`,
`price_location`) — matching this project's own archived Hypothesis ML1 feature-naming convention where
applicable, substituting this session's newly-validated GEX/VXN predictors for ML1's own Corwin-Schultz
liquidity/FOMC-proximity features (a different mechanism family, not reused here). Same triple-barrier
labeling and purged/embargoed CV as ml3/ML1.

**Three complementary importance methods, per AFML's own explicit rationale that each fails in a different
way and their disagreement is itself informative**:
- **MDI** (Mean Decrease Impurity) — fast, in-sample, tree-native, computed from a single full-dev-block fit.
- **MDA** (Mean Decrease Accuracy) — via `sklearn.inspection.permutation_importance`, computed on each
  PURGED/EMBARGOED fold's own held-out test set (AFML's own explicit requirement, reused from `engine.
  features.purged_cv`) — the honest, out-of-sample measure that CAN conclude a feature is worthless.
- **SFI** (Single Feature Importance) — each feature's own standalone OOS accuracy, fit alone.
- **PCA-ranking cross-check** — an UNSUPERVISED ranking (absolute loading on the first principal component,
  computed WITHOUT ever seeing the labels) compared against the supervised MDA ranking via Pearson correlation
  and weighted Kendall's tau — AFML's own stated logic: agreement between a label-blind ranking and a
  label-using one is confirmatory evidence of real structure, not overfitting.

## Result

`scripts/ml4_discovery_mdi_mda_sfi_pca_evidence_gathering.py`. 1,001 valid labeled events (same dev-block
sample as ml3).

| Feature | MDI (in-sample) | MDA (OOS, purged) | SFI (OOS acc) | PCA \|loading\| |
|---|---|---|---|---|
| vxn | 0.120 | **0.0120** | 0.410 | 0.330 |
| price_location | 0.075 | 0.0080 | 0.424 | 0.412 |
| gex | 0.092 | 0.0056 | 0.459 | 0.326 |
| vol_20d | **0.231** | 0.0048 | 0.457 | 0.281 |
| trend_10d | 0.167 | 0.0043 | 0.406 | 0.384 |
| own_range_5d | 0.100 | 0.0042 | 0.437 | 0.356 |
| trend_5d | 0.114 | 0.0015 | 0.432 | 0.311 |
| trend_20d | 0.092 | 0.0006 | 0.448 | 0.406 |
| day_of_week | 0.009 | **−0.0036** | 0.450 | 0.004 |

**A textbook illustration of MDI's own known bias, exactly as AFML describes it**: `vol_20d` and `trend_10d`
look important under MDI (0.231 and 0.167, the two highest) but rank near the bottom under MDA (4th- and
5th-from-bottom) — meaning they help the model fit noise IN-SAMPLE without carrying real, permutation-tested,
out-of-sample information. **Under MDA — the honest OOS measure — every single feature's importance is small,
and `day_of_week` is outright NEGATIVE** (permuting it improves OOS accuracy slightly, the specific signature
MDA is designed to reveal: this feature is pure noise the model was overfitting to).

**PCA-vs-MDA agreement (the AFML confirmatory-evidence check)**: Pearson r=+0.5883 (p=**0.0957**), Kendall
tau=+0.2222 (p=**0.4767**) — a directionally positive but statistically WEAK, not significant, agreement.
Per AFML's own stated logic, this does NOT constitute confirmatory evidence that MDA found real structure —
a genuinely honest, disclosed answer to Q8.1: on this project's own real MNQ feature set, this specific
cross-check does not clearly distinguish signal from noise, because there is no strong signal to distinguish.

**Economic significance check, top-2 MDA-ranked features (`vxn`, `price_location`) used alone in a fresh
model**: n=767 bets, mean=**−41.01pt**, well below the 2.0pt materiality floor, SR_ann=−1.363, **t-test
p=0.0065 — actually statistically significant, in the WRONG direction.** Even the two features MDA ranked
highest, when combined into an actual tradable signal via honest OOS CV, produce a decisively negative,
significant result.

## Interpretation — the honest, complete answer to the owner's own question

This is a materially deeper, more rigorous investigation than ml3's own narrow test, and it converges on the
identical conclusion via a genuinely different, more thorough methodology: **none of these 9 features —
individually or in the best-ranked combination — carry robust, out-of-sample directional information for
MNQ.** The MDI-vs-MDA divergence (vol_20d/trend_10d looking important in-sample, worthless out-of-sample) is
itself a valuable, concrete demonstration of exactly the overfitting trap this whole investigation was
designed to catch — a naive analysis using only MDI (or worse, only raw prediction accuracy on a single
train/test split) would have been misled into treating `vol_20d`/`trend_10d` as meaningful features, when the
honest OOS measure shows they are not. The PCA cross-check, run for the first time on this project's own real
data (closing the open Q8.1 question from the AFML reading), found no strong confirmatory agreement — again,
an honest "no," not a forced positive. This is now the **third** independent methodology this session (linear
threshold-conditioning, a narrow 4-feature ML model, and now a full MDI/MDA/SFI/PCA discovery process) to
converge on the same conclusion: this specific set of validated volatility/magnitude predictors, however
combined, does not currently yield a directional MNQ edge.

## Disposition

Closed. **MNQ variant budget unaffected: 191 of 205 used, 14 remaining.**
