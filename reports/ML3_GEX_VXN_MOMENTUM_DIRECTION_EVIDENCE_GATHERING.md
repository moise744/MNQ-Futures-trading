# Evidence-Gathering: Disciplined ML Combination (GEX + VXN + Own-Range + Momentum) for Direction — Clean, Decisive Rejection

**Not a pre-registered hypothesis test. No variant-budget cost.** Owner-directed: "we have found volatility
things in the findings... what if we use machine learning? we remain with direction." A disciplined,
mechanism-first answer to that question, per RESEARCH_RULES.md 0.5's own strict ML standard — NOT a kitchen-sink
combination of every candidate this session has tried, which is exactly the "undirected feature mining"
failure mode RESEARCH_RULES.md 0.5 warns against most forcefully.

## Design

Reused this project's own already-established, disciplined ML infrastructure verbatim (`engine.features.
triple_barrier`, `engine.features.purged_cv`) — the same machinery Hypothesis ML1 (this project's own prior
random-forest triple-barrier test, from the pre-GEX/VXN era) already used successfully. A small, curated,
independently-motivated 4-feature set, not a kitchen sink:
- **`gex`** — dealer Gamma Exposure (RRRRRR's own already-validated magnitude predictor; mechanistically
  directional too — negative gamma forces dealers to trade WITH price direction, amplifying whatever move is
  underway).
- **`vxn`** — CBOE Nasdaq-100 Volatility Index (AAAAAAA's own already-validated magnitude predictor).
- **`own_range_5d`** — MNQ's own trailing 5-day average RTH range, a short causal magnitude measure.
- **`trend_5d`** — MNQ's own 5-day momentum (matching ML1's own feature naming, RESEARCH_RULES.md 0.11 reuse) — the
  feature whose OWN predictive power a genuine interaction with the volatility-regime features would reveal.

Target: the SAME triple-barrier labeling ML1 already used (2.0σ symmetric barriers on a causal 20-day
volatility estimate, 10-day max holding) — reused verbatim, not invented fresh, since this is a genuinely
different feature set on a genuinely different (2020-2023-only, since GEX/VXN data doesn't extend earlier)
sample, not a re-specification of ML1's own already-closed result. Purged (14 calendar days) + embargoed (17
calendar days) annual-expanding-fold walk-forward CV, matching ML1's own exact methodology. A small, disclosed
3-config `RandomForestClassifier` grid (not ML1's own full 8-config grid — a 4-feature model on a shorter
sample warrants a correspondingly smaller hyperparameter search, keeping the multiple-testing footprint modest
for a free screen).

## Result

`scripts/ml3_gex_vxn_momentum_direction_evidence_gathering.py`. 1,001 valid triple-barrier-labeled events
(1,032 daily bars, 6 right-censored/dropped, distribution: 475 upper / 415 lower / 111 vertical/no-touch — a
genuinely balanced directional split, not skewed toward "no bet"). **All 3 hyperparameter configurations
produced a NEGATIVE out-of-fold Sharpe**:

| Config | n_est | depth | max_feat | n_bets | mean pts/bet | SR (ann.) | PSR | t-test p |
|---|---|---|---|---|---|---|---|---|
| 1 | 200 | 3 | sqrt | 754 | -14.74 | -0.486 | 0.1658 | 0.3318 |
| 2 | 200 | 5 | sqrt | 753 | -21.64 | -0.716 | 0.0762 | 0.1527 |
| 3 | 500 | 3 | log2 | 753 | -12.81 | -0.423 | 0.1990 | 0.3981 |

Every PSR is well below any reasonable confidence bar, every t-test p-value is far from significance, and
every config's own mean return is negative — not a near-miss in any configuration. Feature importances (a
full-dev-block descriptive fit, not a separate test) show no single feature dominating (trend_5d 0.328, vxn
0.296, own_range_5d 0.198, gex 0.178) — consistent with the model genuinely failing to find directional signal
rather than being distorted by one dominant, misleading feature.

## Interpretation — a direct, honest answer to the owner's own question

**No, combining this session's validated volatility/magnitude findings via a disciplined machine-learning
model does not produce a directional edge, at least not via this specific, mechanism-motivated feature
combination.** This is a genuinely informative negative, not evasion: the model had every opportunity to find
an interaction effect (a nonlinear combination a simple linear test could miss) between the volatility regime
(GEX, VXN, own-range) and momentum (trend_5d), evaluated honestly via purged out-of-sample folds, and found
none. Combined with this session's own already-established, separate finding that a GEX-regime-conditioned
continuation/fade construction is a decisive dead end (`GEX_ORB_CONTINUATION_FADE_EVIDENCE_GATHERING.md`,
tested via a more targeted linear/threshold approach), this is now the SECOND independent methodology
(threshold-conditioning AND a small ML ensemble) to fail at extracting directional information from these
same validated magnitude predictors — a materially stronger, converging conclusion than either result alone.

**Why this doesn't mean "ML can't work here"**: this tested one small, specific, disciplined feature
combination — not every possible feature set, and deliberately not a kitchen-sink model (which would risk
finding a spurious pattern rather than a real one, exactly the trap this design was built to avoid). A
genuinely different feature set (e.g., the book-derived candidates that showed even weak directional leans —
Breakdown Dead Ahead's own small, real, wrong-signed effect) could be tried in a future round, but per RESEARCH_RULES.md
0.21, this specific combination is closed and should not be re-run with minor tweaks chasing a better number.

## Disposition

Closed. **MNQ variant budget unaffected: 191 of 205 used, 14 remaining.**
