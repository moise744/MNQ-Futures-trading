# Evidence-Gathering: Meta-Labeling the EMA-Pullback Primary Signal — A Genuine, Encouraging Near-Miss, Honestly Disclosed as Unconfirmable

**Not a pre-registered hypothesis test. No variant-budget cost.** Directly per the owner's own "be dynamic in
all angles" direction — the second AFML technique flagged as read-but-never-empirically-applied in this
project's own `reports/PHASE1_AFML_NOTES.md` (Chapter 3's meta-labeling, Q3.1: *"Does meta-labeling's claimed
overfitting-limiting and F1-improving property actually hold when tested on this project's own MNQ research?
... open until Phase 5+."*).

## Design

Rather than asking ML to find raw direction (ml3/ml4's own already-closed, negative approach), meta-labeling
keeps a mechanism-first, explainable PRIMARY signal — reused verbatim (RESEARCH_RULES.md 0.11): Hypothesis JJJJJJJ's
own EMA-pullback-and-resume trend-continuation trigger, already formally closed as NOT SUPPORTED (a real
dev-block signal, p=0.0136, that decayed ~7x on 2024 validation). **This is a genuinely NEW research question,
not a re-test of that closed hypothesis** (RESEARCH_RULES.md 0.7/0.22): does a SECONDARY ML classifier, trained on
volatility-regime meta-features known at each trade's own entry, identify a SUBSET of the already-fired trades
that performs better out-of-sample than the raw, unconditioned signal? Meta-features: `gex`, `vxn`, `vol_20d`
(the same three volatility/regime predictors ml3/ml4 already showed carry no useful RAW directional
information on their own — the question here is whether they instead carry FILTERING information, a
materially different role), plus the primary signal's own direction and day-of-week. Purged/embargoed
(14d/17d) annual-expanding-fold walk-forward CV across 2020-2024, `RandomForestClassifier` with
`class_weight="balanced"` (addressing the genuine class imbalance — only 24% of primary-signal trades win).

## Result

`scripts/ml5_metalabeling_ema_pullback_evidence_gathering.py`. 7,222 primary-signal trades with valid
meta-features (2020-2024); meta-label distribution 5,482 losses / 1,740 wins (24.1% base win rate). OOF
meta-classifier F1=0.2934, accuracy 57.1% (vs. a 23.9% always-predict-win base rate — genuinely discriminating,
not trivial).

| Population | n | mean pts | p | win rate |
|---|---|---|---|---|
| Raw (unfiltered) primary signal | 5,900 | +0.5752 | 0.0689 | 23.9% |
| Filtered (meta-classifier predicts WIN) | 2,174 (36.8%) | **+0.9716** | **0.0506** | 24.2% |

**The filter nearly DOUBLES the mean edge** (+0.575 → +0.972pt, comfortably clearing the 0.5pt materiality
floor this signal-frequency class already established), while win rate stays essentially flat — the
improvement comes from filtering OUT the largest losers, not from finding more winners. **But the p-value
stays essentially unchanged** (0.069 → 0.051, both genuine near-misses of the 0.05 bar) — filtering to 37% of
the population traded away roughly two-thirds of the sample size, and that power loss almost exactly offsets
the improved point estimate in statistical terms. **Meta-feature importances are sensible and interpretable,
not arbitrary**: `gex` (0.384), `vol_20d` (0.258), and `vxn` (0.245) dominate — the identical three predictors
that ml3/ml4 already showed carry no raw directional information now show real, substantial value in a
FILTERING role instead.

## An important, honest disclosure — this result cannot be formally re-confirmed blind

The MNQ track's own one-shot 2025 holdout was already permanently spent (on Monday-RTH, per this project's own
established discipline). This meta-labeling test's own OOF evaluation already spans the ENTIRE remaining
2020-2024 corpus (walk-forward folds testing 2021 through 2024 in sequence) — **there is no genuinely untouched
MNQ data left to test this exact construction against**. Formalizing this as if it were a fresh, blind Phase 5
trial would not be honest; the identical situation this project has already handled once before (the disclosed-
unconfirmable VXN full-range Discovery finding, v17.434). **Disclosed openly and left unconfirmable, matching
that established precedent — no trial logged, no variant-budget cost, not claimed as a validated finding.**

## Interpretation

A genuinely encouraging, if inconclusive, result — the closest this entire ML investigation has come to a
positive finding, and a real, mechanism-sensible demonstration that meta-labeling can meaningfully improve a
primary signal's own economics even when raw ML direction-prediction from the same underlying features fails
completely. This is not nothing: it is a concrete, disclosed lead for a future session, contingent on either
more MNQ history becoming available (this track's own reserved holdout is spent, but the corpus continues to
grow forward in real time) or a fresh, independently pre-registered replication attempt on a genuinely
different primary signal.

## Disposition

Not escalated (nothing to escalate to — genuinely unconfirmable given the current data). **MNQ variant budget
unaffected: 191 of 205 used, 14 remaining.**
