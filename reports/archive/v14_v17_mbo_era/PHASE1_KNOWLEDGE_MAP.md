# Phase 1 — Cross-Book Knowledge Map (v15.0)

Living document. Accumulates across all five books: a concept glossary (to catch the same idea named
differently, or the same name meaning different things, across authors), a disagreements log
(documented objectively, not resolved on the spot per the owner's explicit instruction), and a running
list of candidate RESEARCH_RULES.md refinements to be evaluated — collectively, not piecemeal — at the
end-of-Phase-1 synthesis. Nothing here has yet caused a framework change; per instruction, framework
changes require cumulative evidence across the whole corpus plus sound statistical reasoning plus this
project's own empirical research, not a single author's recommendation.

---

## Concept glossary (built incrementally)

| Term | First seen | Definition as used | Notes |
|---|---|---|---|
| Meta-strategy paradigm | AFML Ch.1 | Organizing financial ML research as a specialized production chain (data curation → feature analysis → strategy → backtesting → deployment → oversight), not individual researchers working in silos | Organizational prescription; see disagreement/tension log below re: solo applicability |
| Meta-labeling | AFML Ch.1 (named only; detailed Ch.3) | A secondary ML layer that decides bet size / whether to act on a primary directional signal | Not yet detailed — full definition pending Ch.3 |
| Microscopic alpha | AFML Ch.1 | The claim that remaining tradable edge today is small-per-observation and requires industrial-scale methods to find, vs. "macroscopic" alpha found historically with simple tools | Rhetorical/analogical, not a formally defined quantity |
| "White box" strategy vs. "black box" features | AFML Ch.1 | Features may come from an unexplainable model; the strategy built on top of them must be an explainable, falsifiable theory | Directly parallels RESEARCH_RULES.md §0.6 "name the loser" |

**MLAM Appendices A & B — MLAM now COMPLETE.** Appendix A gives a clean taxonomy of synthetic-data
generation (resampling vs. Monte Carlo, both branches explicitly cross-referenced to AFML Ch.4/12/13) plus
three newly-named nonparametric techniques (variational autoencoders, self-organizing maps, generative
adversarial networks) introduced only at the concept level, not detailed — logged as far-future, currently
unactionable candidates only if a parametric approach (AFML Ch.13-style) ever proves insufficient for this
project's own synthetic-data needs. Appendix B gives the full, rigorous proof of Chapter 8's "False
Strategy" theorem via extreme value theory (Fisher-Tippet-Gnedenko, properly cited to Embrechts et al. 2003
and Resnick 1987) — pure confirmatory mathematics, raising confidence in Chapter 8's already-logged,
already-actionable findings without adding new action items. **A full MLAM book-level synthesis has been
written** in `PHASE1_MLAM_NOTES.md`, establishing: ONC (Ch.4) as this book's single most-reused piece of
infrastructure (four distinct validated applications — correlation clustering, clustered feature
importance, NCO, and DSR effective-trial-count estimation — directly mirroring AFML's own Ch.4 concurrency-
machinery pattern); a full accounting of what MLAM delivers beyond AFML per chapter; and, most importantly,
a now-fully-explained "structural mismatch" pattern (5 instances across both books, occurring precisely and
only in genuinely multi-asset chapters) that should be carried forward as a reliable triage heuristic for
Halls-Moore and the two Kevin Dave books. No new tensions arose anywhere in MLAM — Tensions #1 and #3
(both from AFML) remain the only two genuine tensions found across both books read so far.

**MLAM Chapter 8 (Testing Set Overfitting) — directly, completely resolves AFML's previously-open Q14.1.**
Gives a precise precision/recall decomposition showing why financial "discoveries" are usually false (a
worked example: at a 1-in-100 true-strategy base rate, 1,000 trials at standard thresholds yield an 86.09%
false discovery rate despite a respectable-looking α=0.05); formalizes the Sharpe ratio's asymptotic
distribution under non-Normal (skewed, fat-tailed) returns (Mertens 2002, later shown to hold under the
weaker stationary-ergodic assumption by Christie 2005/Opdyke 2007); and states the "False Strategy" theorem
(a formally proven, appendix-backed closed form for the expected maximum Sharpe ratio across K correlated
trials, validated via a large, self-critical Monte Carlo across trial counts from 2 to 1 million).
**Most concretely important**: applies ONC (Ch.4) directly to the correlation matrix of many backtested
trials' own return series, using the resulting cluster count as a conservative, computable estimate of the
*effective* number of independent trials E[K] — a complete, previously-missing answer to how this
project's own variant-budget tracker should actually supply DSR's required trial-count and trial-variance
inputs (AFML's own Q14.1, logged in session 16, is now resolved: record each trial's full return series,
not just a summary statistic, then cluster at the end). A real cited example (6,385 actual backtested
trials clustering into just 4 genuinely distinct strategies) makes concrete how drastically raw trial count
can overstate true search effort. A full worked numerical example shows a seemingly-significant single
trial (α≈0.0062) inflating to α_K≈0.0608 after correcting for both effective trial count (10, via ONC) and
actual skewness/kurtosis — with the two sources of inflation explicitly decomposed and shown to compound
independently, a level of rigor exceeding AFML's own DSR treatment. This is the fourth distinct validated
ONC application (after Ch.4's correlation clustering, Ch.6's clustered feature importance, Ch.7's NCO),
reinforcing ONC as the single most versatile technique across MLAM. No new tension.

**MLAM Chapter 7 (Portfolio Construction) — a fifth "structural mismatch" instance, but one that sharpens
AFML's own diagnosis and reveals ONC's third distinct application.** Re-derives Markowitz's curse in closed
form (2x2 eigenvalue/condition-number proof) and precisely distinguishes two independent sources of
covariance instability: noise (Ch.2's domain, reducible via more data) versus **signal** (caused by
dominant correlation clusters, structural and NOT reducible by collecting more observations) — a sharper
mechanism than AFML Ch.16's own verbal diagnosis, with a concrete demonstration that lowering correlation
in only one of two clusters does NOT reduce the overall condition number, since the extreme eigenvalues
track whichever cluster is most dominant. Introduces the Nested Clustered Optimization (NCO) algorithm — a
three-step "wrapper" (cluster via ONC → optimize within each cluster → optimize across the resulting
near-diagonal reduced problem) that is agnostic to the underlying allocation method. Quantified Monte Carlo
(same experimental design as Ch.2): NCO cuts minimum-variance/maximum-Sharpe RMSE by 47.02%/54.83% versus
raw Markowitz, compared to only 11.81%/~0% from Ledoit-Wolf shrinkage — independently replicating, via a
different technique, the same "shrinkage underperforms targeted structural treatment" finding already seen
in Chapter 2. **Structural mismatch**: like AFML Ch.10/16/21 and MLAM Ch.2, NCO's entire premise requires a
multi-asset covariance matrix this single-instrument project doesn't have, and unlike ONC/CFI, there is no
plausible single-instrument reinterpretation (no meaningful analogue of "portfolio weight" for one
instrument). Notably, this confirms ONC (Ch.4) now has three distinct validated applications across MLAM's
own chapters (correlation clustering, clustered feature importance, and NCO's correlation clustering step)
— the single most-reused technique in this book, mirroring AFML's own Ch.4 concurrency machinery pattern.
This is the fifth structural-mismatch instance across both books, and the pattern is now stable and
predictable: it occurs specifically in portfolio-construction/allocation chapters, never in clustering,
feature-importance, or labeling chapters. No new tension.

**MLAM Chapter 6 (Feature Importance Analysis) — the single clearest, most complete pipeline-integration
moment found across either book.** Gives Clustered Feature Importance (CFI): cluster features (via
correlation or, preferably, Chapter 3's variation of information, which uniquely catches nonlinear
redundancy) using Chapter 4's ONC algorithm, then compute MDI as the sum of a cluster's feature MDIs and
MDA by shuffling an entire cluster at once — directly resolving the substitution-effects problem that
plagues raw MDI/MDA (already logged from AFML Ch.8) more completely than AFML's own PCA-orthogonalization
fix (which doesn't handle nonlinear redundancy and produces uninterpretable components). Demonstrated on
the same 40-feature ground-truth synthetic dataset used for a damning quantitative demonstration of
p-values' failure under multicollinearity (only 4 of 35 non-noise features flagged significant; 5 noise
features outranked 14 genuine ones) — clustered MDI/MDA produced a materially cleaner noise-vs-signal
separation than raw MDI/MDA on the identical data, even with Chapter 2's denoising step deliberately
skipped (the author's own robustness test; results are expected to improve further with denoising). This
completes the Ch.2 (denoise) → Ch.3 (distance metric) → Ch.4 (cluster) → Ch.6 (clustered importance)
pipeline explicitly, extending AFML Ch.8's MDI/MDA/SFI toolkit with methodology AFML itself never had
access to. Also introduces probability-weighted accuracy (PWA), a new scoring function (credited as
original joint work, same co-authors as Ch.5's trend-scanning) positioned as a middle ground between
accuracy and log-loss. Explicitly ties back to Chapter 5: feature importance should be tested across
multiple labeling schemes, not committed to one in advance. No new tension.

**MLAM Chapter 5 (Financial Labels) — trend-scanning, a genuinely new labeling method not present anywhere
in AFML.** Sharpens AFML Ch.3's fixed-horizon critique into three precise points (heteroscedastic time-bar
returns transfer seasonality into labels; path information is discarded; the framing itself is impractical
— investors care about the side of the next threshold-exceeding move, not a fixed future point). Recaps
the triple-barrier method with one added precision (barriers must be symmetric when position side is
unknown). **Introduces trend-scanning**: fit a linear trend over a range of look-forward windows L, label
by the sign of whichever L maximizes the trend's t-statistic — avoiding the need to specify a fixed horizon
or barrier levels at all, and preserving trend *strength* (not just direction) as a usable regression
target or sample weight. Explicitly credited as original joint work (Lee Cohn, Michael Lock, Yaxiong Zeng),
demonstrated on an adversarial synthetic test (a sine-wave-perturbed random walk) that correctly recovers
four distinct trend segments. **A gap flagged, not resolved by the source**: the search over L values is a
form of multiple comparisons the chapter does not address or correct for — this project's own variant-
budget discipline should account for it explicitly if trend-scanning is ever adopted (Q_MLAM5.2). Also
gives a Sharpe-ratio-framed bet-sizing derivation that is algebraically identical to AFML Ch.10's own
hypothesis-test formula (an independent confirming re-derivation, not new risk) and a genuinely new
ensemble bet-sizing formula (t-statistic across n independent meta-labeling classifiers' predictions,
via the de Moivre-Laplace/Lindeberg-Lévy CLT) for combining multiple classifiers' outputs into one bet
size. No new tension.

**MLAM Chapter 4 (Optimal Clustering) — upgrades a previously speculative single-instrument reinterpretation
to a source-endorsed one.** Gives the ONC (Optimal Number of Clusters) algorithm: a modified k-means with
(a) a silhouette-score-based objective function to select K automatically, (b) repeated re-initialization
to fix k-means' random-seed sensitivity, and (c) a recursive "higher-level" pass that reclusters only
below-average-quality clusters, keeping the improvement only if it actually helps. Validated via a
large-scale Monte Carlo (4 values of N, multiple K/N ratios, 1,000 trials each) against known block-diagonal
ground truth, with full boxplot reporting of the estimated-K/true-K distribution. **Most significant
finding**: the chapter explicitly states, in its own words, that "nothing in the method prevents its
application to other kinds of matrices... the observations matrix can be defined in terms of correlation-
based metrics, variation of information, or some other function" — directly naming Chapter 3's variation of
information as an alternative input. This confirms (rather than merely speculates, as this project had
logged for MLAM Ch.2/#63) that ONC could cluster MNQ's own engineered features via their pairwise variation
of information, with zero multi-asset structural mismatch — the first "portfolio/clustering-flavored"
technique across both books to be explicitly, directly source-endorsed for single-instrument use. Not
itself empirically tested by the chapter for the non-correlation case (Q_MLAM4.1, open). Also directly
integrates Chapter 2 (PCA/Marcenko-Pastur dimensionality reduction before clustering) and reuses AFML
Ch.16's exact HRP distance formula (√(½(1−ρ))), confirming Sections 2-4 are a deliberately composable
pipeline. No new tension.

**MLAM Chapter 3 (Distance Metrics) — directly, immediately applicable to this project's single-instrument
scope, unlike Chapter 2.** Gives a full information-theoretic toolkit (marginal/joint/conditional entropy,
KL divergence, cross-entropy — explicitly cross-referenced to AFML Ch.9 §9.4's classifier-scoring material
— mutual information, and variation of information, the last proven a true metric unlike correlation,
mutual information, or KL divergence). The chapter's own concrete numbered experiment is the clearest
demonstration yet in the corpus of correlation's core failure mode: for a symmetric nonlinear relationship
(y=100|x|+ε), correlation collapses to ≈0 while normalized mutual information correctly reports 0.64 shared
information. Also gives two cited, closed-form optimal-binning formulas for discretizing continuous
variables (Hacine-Gharbi et al. 2012/2018) — a concrete, non-arbitrary answer to a question AFML Ch.18's
own entropy-encoding discussion left unresolved (directly relevant to the still-open Q18.2). **Unlike
Chapter 2's structural mismatch**, this entire toolkit applies to any two random variables — including two
engineered features on MNQ alone — so it is directly usable for Phase 3+ feature engineering/selection
without any multi-asset precondition. Also two true-metric correlation-distance constructions (signed vs.
absolute) whose correct choice depends on portfolio context (long-only vs. long-short), a design nuance not
previously encountered. Sets up Chapter 4's optimal-clustering algorithm directly via its partition-distance
machinery. No new tension.

**MLAM Chapter 2 (Denoising and Detoning) — genuinely new methodology, the book's first chapter to deliver
on its own outline's promise.** Gives the Marcenko-Pastur theorem (a rigorous, mathematically derived
criterion for separating noise-consistent eigenvalues from genuine-signal eigenvalues in a covariance/
correlation matrix) and two denoising methods that preserve signal while correcting noise, plus a detoning
procedure to remove a dominant market component before clustering. A decisive, quantified Monte Carlo
result is reported directly in the chapter: denoising reduced minimum-variance/maximum-Sharpe portfolio
RMSE by 59.85%/94.44%, versus only 30.22%/70.77% from Ledoit-Wolf shrinkage alone, with combining the two
adding negligible further benefit. **Structural mismatch (a fourth instance of the pattern first seen in
AFML Ch.10/16/21)**: this entire chapter addresses a multi-asset covariance matrix this single-instrument
project does not have. **One genuinely novel, single-instrument-compatible reinterpretation logged as a
candidate (Q_MLAM2.1)**: if this project ever builds a large, collinear feature set on MNQ's own data
(Phase 3+), Marcenko-Pastur denoising of the resulting *feature*-correlation matrix (not an asset-returns
matrix) could plausibly improve downstream feature-importance analysis or PCA — a reinterpretation the
source material itself does not propose, since Marcenko-Pastur only requires a generic TxN matrix, not
specifically asset returns. Directly extends AFML Ch.8's PCA/eigendecomposition machinery and AFML Ch.16's
"Markowitz's curse" diagnosis with the missing repair technique. No new tension.

## Cross-book notes (AFML vs. MLAM)

**MLAM Chapter 1 is substantially a condensed restatement of AFML's own Ch.1/8/11/14 material**, not new
methodology — the theory-over-backtesting thesis, the flash-crash/VPIN anecdote (now the third telling of
this event across the corpus: AFML Ch.19's microstructural-information proposal, AFML Ch.22's applied VPIN/
HDF5 case study, and now MLAM Ch.1's personal narrative), and the FWER/CPCV/synthetic-data anti-overfitting
toolkit are all already logged from AFML. **One genuinely useful addition**: MLAM's Figure 1.1 organizes
the same AFML toolkit along a new, complementary axis — train-set overfitting (cross-validation,
regularization, ensembles) vs. test-set overfitting (FWER/DSR, CPCV, synthetic-data Monte Carlo) — a
cleaner two-axis summary than AFML's own scattered treatment, worth adopting directly in this project's own
methodology documentation. Also notable: a sharp, explicit argument for classifiers over regression in
finance (sign-wrong = actual loss, size-wrong-only = opportunity loss, asymmetrically penalized), directly
reinforcing AFML's meta-labeling architecture without changing it. No new tension or structural mismatch —
this chapter is purely reinforcing. **Open tracking question for the rest of MLAM**: does it deliver
genuinely new content in its remaining sections (denoising, distance metrics, optimal clustering — all
areas AFML did not cover), or does the reinforcement pattern continue? To be assessed cumulatively.

## Disagreements and tensions log (documented, not resolved)

**Tension #1 — AFML's own central data-structuring thesis vs. RESEARCH_RULES.md §0.3's OHLCV-as-default choice.**
Source: AFML Ch.2 (full detail in `PHASE1_AFML_NOTES.md`). AFML argues, with real citations (Mandelbrot
& Taylor 1967; Clark 1973 on cotton futures; Ané & Geman 2000; Easley/López de Prado/O'Hara 2011/2012),
that **time bars** — sampling at fixed intervals, e.g. 1 minute — have documented poor statistical
properties (serial correlation, heteroscedasticity, non-normal returns) relative to volume, dollar, or
information-driven bars, because markets do not process information at a constant rate. **This project's
primary, default, "no justification needed" dataset (`data/ohlcv-1m`) is exactly a time-bar series** —
the specific structure this source directly critiques.

*Status: RESOLVED (2026-08-02, Phase 2) — see `reports/PHASE2_TENSION1_BAR_CONSTRUCTION.md` for the full
bounded empirical test.* A 20-day, regime-diverse (calm/COVID-crash/recovery/calm) sample from 2020 (the
only year both the OHLCV and MBO corpora overlap) found **mixed, partial support**: volume/dollar bars
showed materially better normality (Jarque-Bera rejects at 5% on 100% of days for time bars vs. 40-45%
for volume/dollar bars) but essentially no improvement in serial correlation or variance stability
(volume bars marginally better, dollar bars marginally worse than time bars on both), and on the single
most extreme day in the sample (2020-03-09, the start of the COVID crash) volume/dollar bars showed
*higher* autocorrelation than time bars — the opposite of AFML's claimed pattern, on exactly the regime
where it would matter most. **Disposition: OHLCV remains the default per RESEARCH_RULES.md §0.3** — the evidence
found does not clear 0.3's own "demonstrated value" bar for a default change. Building volume/dollar bars
for a *specific* future mechanism that depends on approximately-normal returns remains available as a
documented, now evidence-backed exception under 0.3's existing case-by-case standard.

**Convergence #1 (not a tension — a confidence-raising cross-check)**: AFML Ch.3's triple-barrier method,
in its most realistic [1,1,1] configuration (volatility-scaled profit target + volatility-scaled
stop-loss + maximum holding period, with the fixed-time-horizon-only version explicitly downgraded as
"less realistic"), independently formalizes exactly the exit structure RESEARCH_RULES.md §0.1 ("the market
determines the stop") and §0.2 ("trade management discovered per mechanism, not assumed") already
require. Source: AFML Ch.3. This raises confidence in §0.1/§0.2 without requiring any change to them.

**Concrete design requirement surfaced (not yet a tension, a to-do)**: applying the triple-barrier method
to `data/ohlcv-1m` will regularly hit a genuine ambiguity — if both the stop and the target fall inside
one 1-minute bar's High-Low range, OHLCV cannot reveal which was struck first. RESEARCH_RULES.md §0.4 already
requires a best/worst-case fill bracket for exactly this class of problem in the abstract; this is the
first concrete instance requiring it to actually be designed, logged as a Phase 7 task (see
research-opportunity log).

**Convergence #2 — a general-purpose tool for an existing RESEARCH_RULES.md principle, not ML-specific.** AFML
Ch.4's concurrency-count / average-uniqueness machinery gives a concrete, implementable method for
computing an *effective sample size* under overlapping, path-dependent trade outcomes. RESEARCH_RULES.md §0.5
already states the principle ("effective, not raw, sample size... autocorrelated trades overstate
evidence") but previously had no attached method. This applies to *any* significance test this project
runs (Phase 5), regardless of whether the eventual strategy is ML-based, statistical, or rule-based —
logged as a high-value, technique-agnostic finding, not an ML-only footnote.

**Tension #2 (lower stakes) — AFML Ch.1's multi-person organizational model vs. this project's solo
structure.** See `PHASE1_AFML_NOTES.md` Chapter 1 §"Assumptions" — the specific organizational
prescription doesn't transfer, but the underlying discipline it protects (preventing undisciplined
strategy-design/backtest iteration) already has a substitute in RESEARCH_RULES.md's pre-registration + variant-
budget + one-shot-holdout discipline.

**Convergence #3 (Ch.6) — Chapter 4's machinery is directly consumed by Chapter 6, not just conceptually
related.** AFML Ch.6 gives a derived proof that bagging/Random Forest variance reduction is capped by the
average correlation (ρ̄) among base estimators' forecasts, and that redundant/overlapping (non-IID)
observations drive ρ̄→1, defeating the ensemble. The chapter's own remedy is to set `max_samples` to
Chapter 4's average uniqueness (`avgU`) or replace standard bootstrap with Chapter 4's sequential bootstrap
— i.e., Part 1's uniqueness/concurrency output is a required *input* to Part 2's ensemble methods, not a
parallel, independently optional technique. Reinforces the Part 1 interim synthesis's "composable pipeline"
reading with a second, concrete instance (the first was Ch.5's Exercise 5.6).

**Convergence #4 (Ch.7) — the clearest, most literal case of cross-chapter reuse so far, and a direct
substantiation of an existing RESEARCH_RULES.md rule.** AFML Ch.7's purging/embargo CV framework defines
"informational overlap" between two observations using exactly Chapter 4's concurrency definition (shared
information windows [t_i,0, t_i,1]), applied to train/test splitting rather than sample weighting. This
directly substantiates RESEARCH_RULES.md §0.5's existing "purged, embargoed cross-validation" requirement — which
had been written into RESEARCH_RULES.md from general knowledge of AFML's reputation before this project had read
the chapter itself. Reading it confirms the existing language is faithful to the source, and surfaces one
genuinely new, previously-missing operational detail worth adopting: a falsifiable diagnostic for whether
purge/embargo actually eliminated leakage (performance should stop improving as the number of CV folds
k→T; if it keeps climbing, that is itself evidence of residual leakage).

**Convergence #16 (Ch.22, closes AFML) — a real-world, large-scale application of VPIN directly extending
the Ch.18/19 thread, plus a reusable robustness-check pattern.** AFML Ch.22 (guest chapter, LBNL's CIFT
project) reports a real, applied VPIN calibration across 100 futures contracts: a single, non-per-contract-
fit parameter set (median-price volume bars, 200 buckets/day, 30 bars/bucket, Student-t bulk classification
ν=0.1, 0.99 CDF threshold) reduced false-positive rates from 20% to 7%, and a Flash Crash illustration
(Apple, May 6 2010) plots VPIN/HHI values directly against price — a genuine real-market demonstration of
exactly the early-warning application already flagged as a v14.0 re-scoping opportunity (Q18.3/Q19.3). Also
introduces a directly reusable validation pattern: testing whether a detected signal's *event frequency* is
robust to threshold perturbation (tightening a CDF threshold 0.9→0.99 should cut random-noise event counts
~10×; VPIN's events did not shrink proportionally, taken as evidence of genuine, non-artifactual structure)
— a candidate, general-purpose addition to RESEARCH_RULES.md's overfitting-bias checklist, applicable to any
threshold-based feature, not just VPIN (Q22.2). A non-uniform FFT analysis of natural gas futures also
independently corroborates Ch.19's TWAP-detection concept with real data. No new tension; this closes AFML
with its two genuine tensions (#1, #3) still unresolved after all 22 chapters.

**Structural mismatch #3 (Ch.21) — the third instance of this category, alongside Ch.10 and Ch.16.** AFML
Ch.21 (Brute Force and Quantum Computers) reformulates a non-convex, multi-asset, multi-horizon dynamic
portfolio-trajectory problem as a combinatorial optimization amenable to brute-force search and, ultimately,
quantum annealing (grounded in a real, co-authored publication, Rosenberg et al. 2016, that solved this
exact problem on real quantum hardware). Well-evidenced and correct, but structurally requires a multi-asset
allocation problem this single-instrument project does not have — the same structural precondition as
Chapter 16's HRP. Not a tension (nothing conflicts with RESEARCH_RULES.md) and not a convergence — simply a chapter
operating one level of abstraction above this project's current scope. No near-term or foreseeable
relevance under this project's current single-instrument design (Q21.1, purely speculative).

**Convergence #15 (Ch.20) — directly resolves the Q17.2 compute-cost concern.** AFML Ch.20 (opening Part 5)
delivers exactly what Chapter 17 promised four chapters earlier: a parallelization strategy for O(T²)-cost
features like SADF, via a closed-form two-nested-loop partitioning scheme that splits triangular workloads
into equal-total-work molecules despite wildly uneven per-atom cost, plus a full reusable multiprocessing
engine (`mpPandasObj`/`mpJobList`, used silently throughout the book until finally defined here). This is
pure engineering infrastructure with no financial content of its own — correctly scoped as conditional,
per RESEARCH_RULES.md §0.11/§0.13's own stance that Python's performance is "unlikely" to bottleneck this project
at 1-minute-bar frequency and that complexity should be added only when a specific, measured need arises
(most plausibly if SADF-style features are ever adopted at full corpus scale). No new tension; this chapter
operates in a domain neither open tension concerns.

**Convergence #14 (Ch.19) — the clearest, most direct point of continuity between the archived v14.0
research cycle and the new v15.0 book-reading corpus, plus an immediately actionable OHLCV-native
technique.** AFML Ch.19 (closing Part 4) derives Kyle's Lambda, Amihud's Lambda, and Hasbrouck's Lambda
from first principles — tools this project's own archived v14.0 MBO-microstructure cycle already built and
extensively relied upon (`KyleLambdaEstimator`, load-bearing across multiple v14.0 trials including the
session-28 real-time-lag test that closed idea #12). This is the first time in Phase 1 that a chapter's
content has directly intersected with this project's own prior empirical work, not just its theoretical
framework. Also gives the full PIN/VPIN derivation (extending Ch.18's partial treatment) along with an
unusually balanced presentation of VPIN's genuinely disputed predictive validity in the literature — a
model instance of the intellectual honesty RESEARCH_RULES.md §6 asks this project to practice itself. Most
immediately actionable: the Corwin-Schultz bid-ask spread/high-low volatility estimator requires only
High/Low columns already present in `data/ohlcv-1m` — a rare Part 4 technique with zero MBO dependency,
ready for near-term Phase 2/3 testing without needing RESEARCH_RULES.md §0.3's "genuine research reason"
justification. Also supplies four new named-loser/predator mechanisms (quote stuffers, quote danglers,
liquidity squeezers, pack hunters) for Phase 4/5, conditional on re-engaging the MBO corpus. **This is also
the most extensively cross-referencing chapter in the entire book** — explicit callbacks to Chapters 2, 3,
5, 9, 17, and 18 within a single chapter, the clearest demonstration yet that AFML forms one deeply
integrated system rather than independent topics.

**Convergence #13 (Ch.18) — two new falsifiable hypotheses, plus the most concretely actionable connection
yet to the archived v14.0 MBO research.** AFML Ch.18 (Entropy Features) supplies two candidate, mechanism-
grounded hypotheses for Phase 4/5: (1) price-series entropy conditioning whether momentum or mean-reversion
performs better (low entropy = compressed/predictable market favoring momentum; high entropy =
decompressed/efficient market favoring mean-reversion), and (2) the maximum-entropy/"black swan" hypothesis
(Fiedor 2014a-c, explicitly a cited hypothesis, not an established finding) that the least-predictable
outcome may be the most profitable because it triggers a stop-loss cascade. Most concretely: the chapter's
VPIN-based adverse-selection application (Easley/López de Prado/O'Hara's own microstructure literature)
gives this project a genuine, source-grounded way to revisit the v14.0 cycle's decisive passive-fill
adverse-selection finding under RESEARCH_RULES.md's new, open execution-method regime (§0.4) and its still-available
MBO corpus (§0.3) — a concrete instance of RESEARCH_RULES.md §5's "permissive re-scoping" principle becoming
actionable (Q18.3), strictly conditional on Phase 7 ever revisiting execution method. Also reinforces
Tension #1 from a new angle: binary sign-encoding of returns "arises naturally" for price bars but discards
information for time bars specifically due to heteroscedasticity from inhomogeneous tick arrival — a third
independent chapter (after Ch.2 and implicitly Ch.5) flagging the same time-bar weakness, this time via
encoding efficiency rather than serial correlation. **Also flags a real, unaddressed methodological choice**:
binary vs. quantile vs. sigma encoding have opposing entropy biases (inflating vs. deflating), and this
project would need to treat the encoding choice itself as a logged variant, not an arbitrary default, to
avoid a subtle curve-fitting risk the chapter itself doesn't explicitly connect to RESEARCH_RULES.md's own
curve-fitting bias check (Q18.2).

**Convergence #12 (Ch.17) — a concrete, real-data-validated toolset for making RESEARCH_RULES.md's multi-regime
corpus claim empirically precise, and a fresh, well-articulated named-loser mechanism.** AFML Ch.17
(opening Part 4) gives structural-break detection tools (CUSUM tests; explosiveness tests including SADF,
with its own robustness refinements QADF/CADF) illustrated directly on real E-mini S&P 500 data (Figures
17.1-17.3) — a notable return to real-market evidentiary style after a long, mostly-synthetic stretch since
Chapter 6. The chapter's opening mechanism — traders slow to recognize a regime transition (e.g.,
mean-reversion giving way to momentum) act irrationally, hold or add to losing positions in denial, and are
eventually forced to stop out — is a clean, well-articulated candidate "name the loser" mechanism (RESEARCH_RULES.md
§0.6), logged as a Phase 4/5 hypothesis-generation candidate. Most concretely: SADF/QADF/CADF/CUSUM give
this project actual tools to empirically map regime boundaries within its own 2020-2025 corpus, rather than
relying on the currently narrative/calendar-based regime labels in RESEARCH_RULES.md §0.8 (2020 COVID crash, 2021
trend, 2022 bear, 2023-24 recovery) — a candidate way to make that existing corpus-design language
empirically precise. **A concrete engineering warning, not to be glossed over**: SADF is O(T²), with a
demonstrated 242-petaFLOP cost for a full series on a real ~357K-observation dataset — this would need
explicit Phase 3 compute budgeting, not casual adoption, at this project's own 72-month, 1-minute-bar scale.

**Structural mismatch #2 (Ch.16) — the clearest, most complete instance of the category first identified in
Ch.10.** AFML Ch.16 introduces Hierarchical Risk Parity (HRP), a well-evidenced (both a direct numerical
example and a 10,000-run Monte Carlo, plus independent third-party corroboration from Kolanovic et al. 2017
and Raffinot 2017) robust alternative to Markowitz's CLA for multi-asset portfolio construction. This has
essentially no direct applicability to this project's current single-instrument (MNQ-only) scope — there is
no covariance matrix to stabilize when there is only one instrument. Not a tension (nothing conflicts with
RESEARCH_RULES.md) and not a convergence (nothing here confirms an existing principle) — simply an entire chapter's
core technique operating one level of abstraction above this project's current scope, exactly like Ch.10's
continuous-sizing methods. **Explicitly does not bear on Tension #3** (single-instrument validity) despite
surface adjacency — HRP addresses combining multiple already-existing assets/strategies robustly, a
different question from whether one instrument's own validation generalizes. Logged as a candidate future
tool (Q16.1) only if this project ever reaches a multi-mechanism combination stage — not an active concern
now.

**Convergence #11 (Ch.15) — arguably the single most directly actionable chapter for RESEARCH_RULES.md §0.1 found
so far.** AFML Ch.15's "strategy risk ≠ portfolio risk" framework models bet outcomes as a binomial process
and derives closed-form relationships between precision (p), betting frequency (n), payout asymmetry
(π−, π+), and the resulting annualized Sharpe ratio — including `binHR`, a function that computes the
minimum precision a strategy needs to hit a target Sharpe ratio given its exit thresholds and bet
frequency. Since RESEARCH_RULES.md's own affordability-ceiling arithmetic (§0.1: $12 max risk at $400 capital = 24
ticks = 6.0 points) already fixes the stop distance (π−) as a hard external constraint at this account
size, `binHR` directly answers a question RESEARCH_RULES.md doesn't yet answer for itself: **given that fixed stop
distance, what precision would a specific candidate entry mechanism need to deliver, at whatever bet
frequency it actually produces, to be viable at all?** A concrete, ready-to-use Phase 4/5 screening tool.
The chapter also gives a bootstrap-based probability-of-strategy-failure calculation (P[p < p_θ*], with a
stated practitioner default of disregarding strategies where this exceeds 5%) — a forward-looking
complement to RESEARCH_RULES.md's existing worst-historical-consecutive-loss reporting requirement (§0.1). **Gap
worth flagging**: the entire framework assumes IID bet outcomes, and does not reconcile this with the
non-IID/overlapping-label concerns raised repeatedly elsewhere in the book (Ch.4, Ch.7) — this project
would need to resolve that reconciliation itself (likely via Ch.4's uniqueness weighting) before trusting a
computed failure probability at face value (Q15.1). The chapter explicitly invites pairing with Chapter 13
(Exercise 15.6: derive optimal exit thresholds, then stress-test their fragility to precision) — the
clearest direct cross-chapter exercise-level linkage found in Part 3 so far.

**Convergence #10 (Ch.14) — fully grounds RESEARCH_RULES.md's DSR citation, and supplies the most direct
mathematical argument yet for the variant-budget discipline.** AFML Ch.14 gives the Probabilistic Sharpe
Ratio (PSR — corrects for non-Normal returns/short samples) and the Deflated Sharpe Ratio (DSR — PSR with
the benchmark itself derived from the expected-maximum-Sharpe-ratio-under-selection-bias, directly reusing
Ch.12's expected-maximum-of-IID-Normal-samples formula) in full, closing the loop on a citation this
project has carried since early sessions. The chapter's "Third Law of Backtesting" ("every backtest result
must be reported in conjunction with all the trials involved in its production... absent that information,
it is impossible to assess the backtest's false discovery probability") makes explicit that RESEARCH_RULES.md's
variant-budget/trial-logging requirement is not just prudent process discipline (Ch.11's framing) but a
literal mathematical precondition for computing DSR at all — the trial count and the *variance* across
trials' Sharpe ratios are direct numerical inputs to DSR's formula, not just things to track for their own
sake. Also gives the HHI-based return-concentration metrics (h+, h−, h[t]) as a precise, computable
implementation of RESEARCH_RULES.md §0.7's "outlier-driven strategies" bias check, and a definitional precision
(a "bet" — an uninterrupted same-side sequence — is distinct from and always fewer than a "trade") that
sharpens RESEARCH_RULES.md §0.5's existing effective-sample-size principle with a second concrete correction
alongside Ch.4's concurrency machinery. **Note**: the First Law (Ch.8, "backtesting is not a research
tool"), Second Law (Ch.11, "drinking and driving"), and now Third Law (Ch.14, report all trials) form a
deliberate, escalating three-part argument built across three separate chapters — worth synthesizing
together explicitly at the end of Phase 1, alongside the three complementary anti-overfitting tools
(PBO/CPCV/synthetic-data OTR) as a second, related thread.

**Convergence #9 (Ch.13) — a third, genuinely distinct anti-overfitting tool, and a directly relevant
(but not substitutable) complement to RESEARCH_RULES.md's stop/target methodology.** AFML Ch.13 derives optimal
exit thresholds (the same horizontal barriers as Ch.3's triple-barrier method) directly from an assumed
underlying stochastic process (worked example: discrete Ornstein-Uhlenbeck) rather than from historical
backtesting — avoiding one specific source of overfitting at its root, rather than detecting it after the
fact (PBO, Ch.11) or reducing estimate variance (CPCV, Ch.12). These three tools (avoid / reduce-variance-
of / detect) are complementary, not overlapping alternatives — worth stating explicitly in the end-of-
Phase-1 synthesis. **Important scoping caveat, not to be glossed over**: this method is a statistically-
derived stop/target, distinct from RESEARCH_RULES.md §0.1's structurally-derived stop ("the market determines the
stop" via a swing point, level, or invalidation condition) — the two are compatible in principle (a specific
mechanism's post-entry price behavior could genuinely be mean-reverting), but this project must not treat
the numerical-OTR machinery as a *replacement* for a structurally-grounded invalidation stop; it would only
apply once a specific mechanism's price behavior is independently shown to fit the assumed process (logged
as Q13.1), and any fitted parameters would need regime-stability testing across this project's multi-regime
corpus before being trusted (Q13.2, directly prompted by the chapter's own Exercise 13.4). Also notable:
this is the most epistemically candid chapter in the book so far — its central claim is explicitly labeled
an unproven "conjecture," with the author giving a reasoned argument for why a formal proof isn't worth
pursuing given cheap numerical verification. A clean example of the source material itself modeling
RESEARCH_RULES.md §6's five-kinds-of-claim discipline (this is flagged as "reasonable hypothesis," not "established
fact").

**Convergence #8 (Ch.12) — resolves Q11.2, and gives RESEARCH_RULES.md's provisional walk-forward corpus split a
concrete, source-recommended upgrade path.** AFML Ch.12 fully develops the walk-forward critique previewed
in Ch.11 (a concrete 2007-2017 S&P 500 illustration of sequence-dependence) and introduces Combinatorial
Purged Cross-Validation (CPCV) — the author's own new method, explicitly reusing Ch.7's `PurgedKFold` —
which generates a whole *distribution* of Sharpe ratios across many purged combinatorial paths instead of
one single-path point estimate, provably reducing selection-bias-driven variance (σ²[μ] = φ⁻¹σ²(1+(φ−1)ρ̄)
≤ σ²). This is a candidate, evidence-backed refinement to RESEARCH_RULES.md §0.8's provisional 2020-23 dev / 2024
validation / 2025 holdout split: CPCV could generate a path distribution *within* the 2020-23 development
block while leaving the 2025 one-shot holdout completely untouched as already designed. **Important
caution, not to be blurred**: CPCV (path-distribution variance for one candidate strategy) and Ch.11's
PBO/CSCV (selection bias across many candidate strategies) are complementary, not substitutable — this
project's methodology should use both, not treat one as covering the other. CPCV does **not** resolve
Tension #3 (single-instrument vs. cross-universe validation) — multiple paths through the same MNQ-only
corpus is a different robustness axis than cross-instrument robustness; that tension remains fully open.

**Tension #3 (Ch.11) — this project's MNQ-only scope vs. AFML's own stated view that single-security
strategies are likely false discoveries.** Ch.11 states directly: "develop models for entire asset classes
or investment universes, rather than for specific securities... if you find mistake X only on security Y,
no matter how apparently profitable, it is likely a false discovery." This project is, by design and by
RESEARCH_RULES.md's own scope, MNQ-only. *Status: not resolved, flagged as genuinely higher-priority than Tension
#1* because it bears directly on Phase 9-10 validation design, not a Phase 2/3 data-construction choice.
Two live candidate responses, neither yet adopted: (1) treat this project's cross-regime corpus diversity
(2020-2025 spans COVID crash, 2021 trend, 2022 bear, 2023-24 recovery — RESEARCH_RULES.md §0.8) as a substitute
axis of diversity for a single-instrument strategy, since regime-robustness and instrument-robustness both
guard against the same fitted-to-one-narrow-context failure mode; (2) accept this as a known, honest
limitation of the project's scope and say so explicitly in any final validation report, rather than silently
ignoring the tension. Logged as Q11.1 below — this needs an explicit, reasoned position before Phase 9-10,
not a silent pass.

**Structural mismatch #1 (Ch.10) — not a tension, a scoping note.** AFML Ch.10's bet-sizing methods
(Gaussian-mixture-on-concurrency, budgeting, probability-derived sizing via a hypothesis-test z-statistic,
dynamic sigmoid sizing with limit prices) all assume continuous or near-continuous position sizing
(m ∈ [−1,1] scaled by a maximum position Q). RESEARCH_RULES.md §0.1's actual current sizing reality is binary and
affordability-gated: 1 MNQ contract (the smallest tradable unit) either clears the 3%-of-equity stop-
affordability test or the trade is rejected outright — there is no graduated sizing available at $400
capital. This is not a disagreement about what's correct (unlike Tension #1); it's that the book's methods
are built for a different, larger-capital regime and become directly actionable only once the account has
compounded enough for multi-contract sizing, or if repurposed for a binary accept/reject decision (see
Q10.2). Logged as a new category — "structural mismatch," distinct from both tensions and convergences —
since neither label quite fits: the material isn't wrong, and it isn't yet applicable either.

**Convergence #7 (Ch.11) — the strongest source-level argument yet for RESEARCH_RULES.md's variant-budget
discipline, and the full grounding of the deflated-Sharpe/PBO citation.** AFML Ch.11's central claim —
"even a flawless backtest is probably wrong," because expertise itself implies a large, usually untracked
history of prior backtests, and false-discovery risk compounds with every additional test on the same
dataset — is a direct, powerful validation of why RESEARCH_RULES.md §0.5/§0.7/§0.8's variant-budget/trial-logging
requirement is necessary, not just prudent. The chapter also supplies the full probability-of-backtest-
overfitting (PBO) mechanics via combinatorially symmetric cross-validation (CSCV, Bailey et al. 2017a) —
RESEARCH_RULES.md's existing "deflated Sharpe ratio and/or PBO" language (§0.5) is now grounded in a concrete,
implementable procedure rather than a citation by name only. "Backtesting is not a research tool" (Ch.8)
and "researching under the influence of a backtest is like drinking and driving" (Ch.11) are recognized as
the same principle stated twice from complementary angles (the ex-ante/ex-post reason, and the process
discipline), not two separate findings.

**Convergence #6 (Ch.9) — closes Part 2's four-chapter dependency chain, and gives a precise mechanism
behind an existing RESEARCH_RULES.md research-discipline gate.** AFML Ch.9 requires `PurgedKFold` (Ch.7) for
hyperparameter search itself, not just final evaluation — extending RESEARCH_RULES.md §0.5's purged/embargoed-CV
requirement to a scope not previously made explicit. It also gives a first-principles argument for
`neg_log_loss` over `accuracy` as a tuning objective (a confident wrong prediction costs more in a sized
position than accuracy alone reflects) and combines this directly with Chapter 4's sample weights to
produce a PnL-consistent scoring function — the third instance of Ch.4's machinery being a load-bearing
input elsewhere (after Ch.6's `max_samples=avgU` and Ch.7's overlap definition). Separately, the chapter's
`f1`-for-meta-labeling argument (correcting for class imbalance under a highly selective strategy) is the
clearest concrete mechanism found so far for RESEARCH_RULES.md §0.7's existing "selectivity is the real comparative
advantage" gate.

**Convergence #5 (Ch.8) — directly substantiates RESEARCH_RULES.md §0.5's MDI/MDA feature-importance requirement,
and supplies a genuinely new statistical (not just qualitative) overfitting check.** AFML Ch.8 confirms
MDI and MDA exist and behave as RESEARCH_RULES.md's existing text already describes, adds the detail that MDA
specifically requires purged/embargoed CV (Ch.7's `PurgedKFold`, reused directly by name), and introduces a
third method (SFI) plus a PCA-ranking cross-validation trick: an unsupervised feature ranking (PCA
eigenvalues, never sees labels) that, when it agrees with a supervised importance ranking (MDI/MDA/SFI,
which does see labels), is quantitative confirmatory evidence the supervised result reflects real structure
rather than overfitting (worked synthetic example: Pearson 0.8491, weighted Kendall's tau 0.8206). This is
a *statistical* complement to RESEARCH_RULES.md §0.6's *qualitative* "name the loser" check — logged as a candidate
addition to Phase 5 methodology, not a replacement. The chapter's own stated "~20 iterations to a false
discovery at 5% significance" is also a concrete, independently-checkable (via basic binomial reasoning,
1-0.95^20≈64%) argument reinforcing RESEARCH_RULES.md's existing variant-budget discipline.

**Tension #4 (Halls-Moore Ch.20) — a source demonstrating the exact leakage failure mode it itself correctly
warns against.** Ch.20's §20.2.3 explicitly and correctly names time-series serial correlation as a reason
random validation-set splitting is invalid for financial data — in substance the same leakage concern behind
AFML Ch.7's purging/embargo requirement and RESEARCH_RULES.md §0.5's existing hard rule against naive random k-fold.
But the very next section (§20.2.4-20.2.7) implements k-fold cross-validation via Scikit-Learn's plain
`KFold`, with no purging or embargo, on serially-correlated, lagged-feature AMZN return data — exactly the
practice the chapter had just, correctly, flagged as invalid one section earlier, without acknowledging the
inconsistency. *Status: does not change or weaken RESEARCH_RULES.md §0.5's already-established purged/embargoed-CV
requirement* — if anything it strengthens the case for treating that rule as a mandatory code-review checklist
item (candidate #99), not a background assumption. Logged as a Tension rather than a simple candidate because
it is the first instance in the five-book corpus of a source *stating the correct principle and then violating
it within the same chapter* — a sharper, more concrete cautionary pattern than any prior single-book omission,
worth remembering specifically when evaluating any future source's example code, including this book's own
remaining chapters and Part V's QSTrader-based strategies.

**Tension #5 (Entry and Exit's Exit #3 vs. Cheat Codes Ch.8) — a same-author internal contradiction on
time-based exits.** Cheat Codes Ch.8's large-scale (567,000-backtest) empirical study found time-based exits
consistently underperformed stop-and-reverse across every tested market/bar-size/entry. Entry and Exit's Exit
#3 calls a simple fixed-bar-count time-based exit the author's own "absolute favorite," corroborated by two
other named traders, reporting it performs well "in a variety of markets and timeframes." Same author, two
different books, directly contradictory claims about the same general exit category. *Status: not resolved,
not resolvable from either source alone* — both are rank-6, unverified claims requiring independent MNQ-
specific testing. The clearest demonstration yet in Phase 1 that no source earns blanket trust across its own
body of work, even a source this project has read two full books from.

## Candidate RESEARCH_RULES.md refinements (evaluate cumulatively at end of Phase 1 — not applied yet)

1. **Frame the existing pre-registration/variant-budget/holdout discipline explicitly as this
   project's substitute for AFML's strategist/backtester organizational separation**, not just as a
   generic anti-p-hacking rule. Source: AFML Ch.1. Status: candidate only.
2. **Possibly qualify RESEARCH_RULES.md §0.3's OHLCV default with an explicit note that time-bar statistical
   weaknesses documented in the literature (AFML Ch.2) should be empirically checked on MNQ (via the MBO
   corpus) at some point in Phase 2/3**, rather than left as a silent, unexamined assumption. Source:
   AFML Ch.2 (Tension #1 above). Status: candidate only — this is a call to *test*, not a call to switch
   the default away from OHLCV.

## Research-opportunity log (compiled across all books, not implemented during Phase 1)

1. Re-instantiate a features log tied to originating mechanism for OHLCV feature work when Phase 3
   begins (continuity from v14.0 practice, reinforced by AFML Ch.1's "white box strategy" principle).
2. ~~When Phase 2 begins, read AFML Ch.2's futures-roll-adjustment material specifically before
   attempting to resolve RESEARCH_RULES.md §0.3's open contract-roll/multi-month-per-file question.~~ **Done**
   (this session) — AFML Ch.2 supplies a ready, evidence-backed algorithm (`rollGaps`/single-future-roll:
   cumulative gap between old contract's close and new contract's open at each switch, subtracted from
   the price series; work in returns off *raw* prices to keep the series non-negative). Apply this when
   Phase 2's corpus audit inspects the OHLCV file structure.
3. **Bounded empirical test of AFML's time-bar critique (Tension #1 above)**: construct volume and/or
   dollar bars from the MBO corpus (which has genuine trade-level granularity, unlike OHLCV) for a
   subset of days, and test — on MNQ itself — whether the claimed statistical advantages (lower serial
   correlation, more stable variance, closer-to-normal returns) actually hold. A direct test of RESEARCH_RULES.md
   §0.3's own "increase complexity only with demonstrated value" standard, not a default change.
4. Reuse AFML Ch.2's own suggested bar-quality validation battery (serial correlation, variance-of-
   variances across monthly subsets, Jarque-Bera normality) as a ready-made template for Phase 3/9.
5. The CUSUM filter as a candidate, technique-agnostic entry-trigger mechanism for Phase 5–7 — to be
   tested like any other hypothesis.
6. **Meta-labeling** (mechanism-first primary signal + ML-based secondary accept/size filter) as a
   candidate Phase 5–9 strategy architecture — bridges RESEARCH_RULES.md §0.5 (no ML default either way) and
   §0.6 (name the loser) naturally. Source: AFML Ch.3.
7. **Design the same-bar barrier-collision resolution convention** (best/worst-case bracket, per
   RESEARCH_RULES.md §0.4) before any Phase 7/9 backtest uses the triple-barrier method on OHLCV data. Source:
   AFML Ch.3.
8. Consider the triple-barrier method as a candidate default labeling scheme for Phase 5 hypothesis
   testing generally (identifying "what a good entry looks like" historically), independent of whether
   the eventual live strategy uses ML. Source: AFML Ch.3.
9. **Adapt the concurrency-count / average-uniqueness machinery as a general effective-sample-size
   correction for any Phase 5 significance test** — not an ML-only tool. Directly operationalizes
   RESEARCH_RULES.md §0.5's existing "effective, not raw, sample size" principle with concrete code. Source:
   AFML Ch.4.
10. Consider decaying historical weight by cumulative uniqueness (not raw chronological time) in any
    Phase 8/10 walk-forward or recency-weighting design. Source: AFML Ch.4.
11. Explicitly examine rare/tail scenarios rather than averaging them away in Phase 6/9, in the spirit of
    Ch.4's class-weight concern, even for non-ML approaches. Source: AFML Ch.4.
12. **Run the FFD(d)/ADF-test procedure on MNQ's own OHLCV close-price series** (Phase 2/3) — a cheap,
    concrete test of whether Ch.5's broad 87-instrument finding (stationarity at d≈0.3-0.6 while
    preserving ~99.5% memory, vs. near-total memory loss at standard d=1) transfers to this project's own
    instrument. Source: AFML Ch.5.
13. Prefer the fixed-width window (FFD) fracdiff implementation over the expanding-window version
    (documented negative-drift artifact) if fractional differentiation is used. Source: AFML Ch.5.
14. Evaluate AFML's own chained reference pipeline (event sampling → path-dependent labeling → uniqueness-
    weighted sampling → fractionally-differentiated features, per Ch.5 Exercise 5.6) as a candidate Phase 3
    template, adapted for OHLCV-bar granularity.
15. **If/when this project ever trains a tree-ensemble classifier** (e.g., meta-labeling per opportunity
    #6 above), default to bagging/RF over boosting per Ch.6's low-signal-to-noise reasoning, set
    `max_samples` to the OHLCV-bar analogue of Ch.4's average uniqueness, and validate OOB accuracy against
    a non-shuffled stratified k-fold rather than trusting it directly — a fully specified, ready-to-apply
    recipe once any ML modeling task exists. Source: AFML Ch.6. Currently hypothetical — no ML model has
    been proposed by this project yet.
16. **Empirically test whether bagging or boosting performs better on this project's own MNQ data**
    (Q6.2) before defaulting to Ch.6's general bagging preference, consistent with RESEARCH_RULES.md's authority
    hierarchy (this project's own evidence outranks established FML methodology when untested on this
    specific instrument). Source: AFML Ch.6.
17. **Adopt purging + embargo (or an OHLCV-bar-adapted equivalent) as a standard step in any train/test
    split this project performs**, for significance testing or model validation alike — the leakage problem
    purging/embargo solves is present for any CV-style validation of overlapping-label data, not gated on
    using ML. Source: AFML Ch.7.
18. **Adopt the "does performance stop improving as k→T" diagnostic as a concrete, checkable verification**
    that a purge/embargo implementation actually eliminated leakage, rather than trusting the implementation
    by construction alone. Source: AFML Ch.7.
19. **Design how purge/embargo logic maps onto this project's already-provisional walk-forward corpus
    split** (2020-23 dev / 2024 validation / 2025 holdout) before Phase 5 hypothesis testing begins — Ch.7's
    own examples are k-fold-shaped, not walk-forward-shaped, so this needs explicit Phase 2/3 design work,
    not a direct port. Source: AFML Ch.7.
20. **Adopt MDI + MDA + SFI as a complementary triad, not a single-method choice**, whenever this project
    evaluates a feature set's importance in Phase 5+ — each method fails in a different, documented way, and
    their disagreement is itself informative. Source: AFML Ch.8.
21. **Adopt the PCA-ranking cross-check (unsupervised ranking vs. supervised feature-importance ranking
    agreement, via Pearson/weighted Kendall's tau) as a quantitative complement to the existing qualitative
    "name the loser"/curve-fitting checks** — a concrete, numerically reportable overfitting-plausibility
    test for any Phase 5 feature set. Source: AFML Ch.8.
22. **Make explicit that RESEARCH_RULES.md §0.5's purged/embargoed-CV requirement covers hyperparameter search,
    not only final performance evaluation** — currently implicit; Ch.9 treats this as a hard requirement,
    not an afterthought. Source: AFML Ch.9.
23. **If a probability-outputting classifier is ever fit and its confidence feeds directly into position
    sizing, prefer `neg_log_loss` over `accuracy` for hyperparameter tuning**, per Ch.9's PnL-consistency
    argument — but first resolve Q9.2 (does this project's actual sizing design, structure-driven per
    RESEARCH_RULES.md §0.1 rather than confidence-driven, even meet the assumption this argument depends on?).
    Source: AFML Ch.9.
24. **Use `f1` scoring for any meta-labeling-style classifier**, per Ch.9's class-imbalance argument —
    directly operationalizes RESEARCH_RULES.md §0.7's selectivity principle in a concrete scoring choice. Source:
    AFML Ch.9.
25. **Build the t1/overlap-interval bookkeeping (bet start/end times, concurrency counts) as shared, early
    Phase 3 infrastructure**, given it is now confirmed load-bearing for five distinct downstream uses
    (sample weighting and sequential bootstrap in Ch.4 itself, RF overfitting control in Ch.6, purged CV in
    Ch.7, MDA in Ch.8, and bet sizing in Ch.10). Source: AFML Ch.4/Ch.10, cumulative.
26. **If a meta-labeling classifier is ever built and the account has compounded enough for graduated
    sizing to matter, revisit Ch.10's probability-to-bet-size hypothesis-test derivation** (z-statistic on
    predicted probability, mapped through the normal CDF) — a statistically principled alternative to ad hoc
    sizing heuristics. Not actionable now given RESEARCH_RULES.md §0.1's binary, single-contract sizing reality.
    Source: AFML Ch.10.
27. **Explore whether a z-statistic-thresholded version of Ch.10's probability-to-bet-size logic could serve
    as a principled binary accept/reject rule** compatible with this project's current single-contract
    capital constraint, as an alternative to a plain probability cutoff — speculative, tied to Q10.2. Source:
    AFML Ch.10.
28. **State the "flawless backtest is probably wrong because of cumulative expertise" argument explicitly as
    the justification for why the variant budget must be declared and tracked before any backtesting
    begins** — currently implicit as good practice; Ch.11 gives it a precise causal mechanism worth citing
    directly. Source: AFML Ch.11.
29. **Implement the PBO/CSCV procedure (Bailey et al. 2017a) as this project's concrete Phase 10 method**
    for RESEARCH_RULES.md §0.5's existing "probability of backtest overfitting" requirement, now that its full
    mechanics (matrix partitioning, combinatorial IS/OOS pairing, logit-rank distribution) are available.
    Source: AFML Ch.11.
30. **Explicitly resolve Tension #3 / Q11.1 before Phase 9-10 begins**: state this project's reasoned
    position on single-instrument (MNQ-only) vs. cross-universe validation — e.g., whether cross-regime
    corpus diversity (2020-2025) is treated as a substitute robustness axis, or whether this is accepted as
    a known scope limitation to be reported honestly. Source: AFML Ch.11.
31. **Apply the "does bagging hurt performance" check as an overfitting diagnostic** (not just a variance-
    reduction technique) for any ensemble-based strategy component this project ever tests in Phase 6/9 —
    if bagging deteriorates performance, the un-bagged result was likely fit to a small/outlier-driven
    sample. Source: AFML Ch.11.
32. **Evaluate replacing or supplementing the single walk-forward path through the 2020-23 development
    block with Combinatorial Purged Cross-Validation (CPCV)**, generating an empirical Sharpe-ratio
    distribution rather than a single point estimate, while keeping the 2025 one-shot holdout completely
    untouched exactly as already designed. High-value candidate for Phase 2/10 methodology. Source: AFML
    Ch.12.
33. **Use PBO/CSCV (Ch.11) and CPCV (Ch.12) as complementary, not substitutable, Phase 10 validation
    tools** — PBO addresses selection bias across many candidate strategies; CPCV addresses estimation
    variance for one candidate strategy given only one historical path exists. Do not treat one as covering
    the other. Source: AFML Ch.11/Ch.12, cumulative.
34. **If/when a validated entry mechanism's post-entry price behavior is plausibly mean-reverting, apply
    Ch.13's synthetic-data OTR procedure to derive a statistically-optimal exit-threshold pair**, as a
    complement to (never a replacement for) a structurally-grounded invalidation stop per RESEARCH_RULES.md
    §0.1/§0.6 — strictly conditional on first having a validated mechanism and independently testing Q13.1.
    Source: AFML Ch.13.
35. **Before trusting any Ch.13-derived OTR across the full 2020-2025 corpus, explicitly test parameter
    stability across the corpus's distinct regimes** (per Exercise 13.4's own pre/post-regime-split
    prompt) rather than fitting once to the whole corpus and assuming stability. Source: AFML Ch.13.
36. **Log PBO (Ch.11), CPCV (Ch.12), and synthetic-data OTR derivation (Ch.13) explicitly as three
    distinct, complementary anti-overfitting tools** (detect / reduce estimate variance / avoid at the
    source) in the end-of-Phase-1 synthesis, rather than treating them as overlapping alternatives. Source:
    AFML Ch.11-13, cumulative.
37. **Design the variant-budget/trial-logging mechanism (Phase 2) to capture each trial's estimated Sharpe
    ratio, not just a trial count**, so that DSR's benchmark SR* (which requires the *variance* across
    trials' Sharpe ratios) can actually be computed at the end of Phase 10. Source: AFML Ch.14.
38. **Adopt PSR as a mandatory intermediate step before DSR, not DSR alone** — PSR corrects for non-
    Normality/short samples, DSR corrects for multiple testing on top of that; reporting DSR without PSR
    would obscure which correction is doing the work. Source: AFML Ch.14.
39. **Adopt the HHI-based return-concentration metrics (h+, h−, h[t]) as a standard, quantitative
    implementation of RESEARCH_RULES.md §0.7's "outlier-driven strategies" bias check**, and adopt "bets" (not
    "trades") as the standard unit for sample-size/frequency reporting in any Phase 5+ significance test.
    Source: AFML Ch.14.
40. **Synthesize the First/Second/Third Laws of Backtesting (Ch.8, Ch.11, Ch.14) as a deliberate,
    escalating three-part argument** in the end-of-Phase-1 synthesis document. Source: AFML Ch.8/11/14,
    cumulative.
41. **Adopt `binHR` (implied precision given exit thresholds and bet frequency) as a standard Phase 4/5
    early screening step for any candidate entry mechanism**, using RESEARCH_RULES.md's own affordability-capped
    stop distance as the fixed input — a concrete, ready-to-use viability check. Source: AFML Ch.15.
42. **Adopt P[p < p_θ*] (probability of strategy failure) as a standard Phase 9 reporting statistic
    alongside the existing worst-historical-consecutive-loss check** (RESEARCH_RULES.md §0.1) — a forward-looking,
    model-based complement to that backward-looking check. Source: AFML Ch.15.
43. **Resolve Q15.1 (reconcile the IID-bets assumption with this project's non-IID/overlapping-label
    concerns) before trusting any computed failure probability at face value** — likely via Chapter 4's
    uniqueness weighting applied to the bootstrap resampling step, not addressed in the source material.
    Source: AFML Ch.4/Ch.15, cumulative.
44. **Treat Chapter 13 (OTR derivation) and Chapter 15 (fragility analysis of a given OTR) as a paired,
    sequential unit in the end-of-Phase-1 synthesis** — derive optimal exit thresholds, then stress-test
    their fragility to the one uncontrollable parameter (precision), per the author's own explicit
    invitation (Exercise 15.6). Source: AFML Ch.13/Ch.15, cumulative.
45. **If this project ever validates multiple distinct trading mechanisms and needs to combine or allocate
    capital between them, evaluate Hierarchical Risk Parity (HRP) as a candidate combination method** —
    well-evidenced (direct numerical example, 10,000-run Monte Carlo, independent third-party
    corroboration), robust to estimation error, and requires no matrix inversion. Not applicable at this
    project's current single-instrument, single-mechanism-at-a-time stage. Source: AFML Ch.16.
46. **Apply CUSUM and/or SADF-family structural-break tests to this project's own 2020-2025 corpus to
    empirically identify regime-transition points**, replacing or supplementing the currently narrative/
    calendar-based regime labeling in RESEARCH_RULES.md §0.8 with an empirically-derived one. Source: AFML Ch.17.
47. **Treat "regime-transition-slow trader" as a candidate named-loser mechanism for Phase 4/5 hypothesis
    generation** — a structural-break-based entry signal, to be tested like any other hypothesis, not
    assumed to work. Source: AFML Ch.17.
48. **Budget explicitly for SADF-style features' O(T²) computational cost in Phase 3 engineering if
    adopted**, given the demonstrated 242-PFLOP full-series cost on a comparably-sized real dataset. Source:
    AFML Ch.17.
49. **Use log prices, not raw prices, for any structural-break or stationarity-related test applied to this
    project's multi-regime corpus** — raw-price tests implicitly assume level-invariant returns volatility
    across regimes, likely incorrect across this project's own regime range. Source: AFML Ch.17.
50. **Test whether price-series entropy conditions momentum-vs-mean-reversion performance on MNQ** — a
    falsifiable, mechanism-grounded Phase 4/5 hypothesis, not yet tested. Source: AFML Ch.18.
51. **Test the maximum-entropy/black-swan/stop-loss-cascade hypothesis (Fiedor 2014a-c)** as a Phase 4/5
    candidate — treated as a hypothesis-generating source per the authority hierarchy, requiring this
    project's own independent validation, not adopted on the book's authority alone. Source: AFML Ch.18.
52. **If entropy features are ever pursued, explicitly test multiple encoding schemes (binary/quantile/
    sigma) and log the choice itself under the variant-budget discipline**, rather than defaulting to one —
    the three schemes have opposing biases (inflating vs. deflating entropy readings). Source: AFML Ch.18.
53. **If Phase 7 ever revisits passive-limit execution, build a VPIN-style entropy-based adverse-selection
    feature from the existing MBO corpus** as a source-grounded way to re-examine the v14.0 cycle's decisive
    passive-fill adverse-selection finding under the new execution-method-open regime. Strictly conditional
    on Phase 7 revisiting execution method at all. Source: AFML Ch.18.
54. **Explore the unconnected conceptual link between entropy-based market-efficiency measurement (Ch.18)
    and SADF/QADF/CADF explosiveness detection (Ch.17)** as a candidate combined feature for Phase 4/5 —
    both target bubble/regime detection via different mathematical lenses; neither source chapter connects
    them explicitly. Source: AFML Ch.17/Ch.18, cumulative.
55. **Implement and test the Corwin-Schultz bid-ask spread/high-low volatility estimator directly on
    `data/ohlcv-1m`'s existing High/Low columns** — the single most readily actionable microstructural
    technique in the book, requiring no MBO data at all. High-value, low-cost Phase 2/3 candidate. Source:
    AFML Ch.19.
56. **Cross-check this project's own archived v14.0 `KyleLambdaEstimator` implementation against Ch.19's
    full theoretical derivation** — a concrete, low-cost instance of RESEARCH_RULES.md §5's "re-scope prior
    conclusions" discipline applied to existing infrastructure rather than findings. Source: AFML Ch.19.
57. **Test VPIN's actual predictive power on MNQ independently**, given the genuinely disputed literature
    (Andersen & Bondarenko 2013 against; multiple other studies for) — do not adopt either side's
    conclusion by citation count. Source: AFML Ch.19.
58. **Treat the four predatory-algorithm archetypes (quote stuffers, danglers, liquidity squeezers, pack
    hunters) as candidate named-loser mechanisms for Phase 4/5**, conditional on the MBO corpus being
    re-engaged for a specific, justified research question per RESEARCH_RULES.md §0.3. Source: AFML Ch.19.
59. **If this project ever builds a market-making-style decision model (ambitious, long-horizon, not
    currently planned), consider Ch.19's novel cross-entropy-loss-based definition of microstructural
    information** as an advanced research direction. Source: AFML Ch.19.
60. **If SADF-style or other computationally expensive features are ever adopted, implement Ch.20's
    triangular-partition scheme and `mpPandasObj`-style engine** rather than a naive single-threaded
    implementation — directly resolves Q17.2/Q20.1 when and if that need arises. Not a near-term action
    item, per RESEARCH_RULES.md §0.13's discipline against premature complexity. Source: AFML Ch.20.
61. **If VPIN is independently tested on MNQ, use Ch.22's reported parameter set as a starting reference
    point** (median-price volume bars, 200 buckets/day, 30 bars/bucket, Student-t ν=0.1, 0.99 CDF
    threshold) — reportedly tuned across 100 diverse futures contracts without per-contract fitting, but
    still to be independently validated, not adopted uncritically. Source: AFML Ch.22.
62. **Adopt the "intrinsic event" threshold-robustness check as a general-purpose overfitting/artifact
    diagnostic for any threshold-based feature this project builds** — test whether detected-event
    frequency stays roughly stable under reasonable threshold perturbation, not just for VPIN. A candidate
    addition to RESEARCH_RULES.md's named-bias checklist. Source: AFML Ch.22.
63. **If this project ever builds a large, collinear feature set on MNQ's own data (Phase 3+), evaluate
    Marcenko-Pastur-based denoising of the resulting feature-correlation matrix** as a preprocessing step
    before feature-importance analysis or PCA — a single-instrument-compatible reinterpretation of MLAM
    Ch.2's technique (Marcenko-Pastur requires only a generic TxN matrix, not specifically asset returns),
    not proposed by the source material itself. Speculative, not yet validated even in concept. Source:
    MLAM Ch.2.
64. **Adopt normalized variation of information as a standard tool for measuring nonlinear codependence
    between any two MNQ features, or between a feature and a label** — directly usable now, no multi-asset
    dependency, and provably a true metric unlike correlation or mutual information. Source: MLAM Ch.3.
65. **Use the Hacine-Gharbi et al. (2012)/Hacine-Gharbi & Ravier (2018) optimal-binning formulas for any
    entropy-based feature this project builds**, rather than an arbitrary bin count — directly resolves
    part of AFML's still-open Q18.2 (which encoding scheme is most reliable). Source: MLAM Ch.3.
66. **Evaluate mutual information's grouping property as a forward-feature-selection tool for Phase 5**,
    alongside (not instead of) AFML's MDI/MDA/SFI triad. Source: MLAM Ch.3.
67. **Apply ONC to a variation-of-information-based observations matrix of MNQ's own engineered features**
    (Phase 3+, once a feature set of sufficient size exists) to identify redundant/substitutable feature
    groups before or alongside feature-importance analysis — explicitly endorsed by the source material's
    own generality claim, though not itself empirically tested for the non-correlation case. Source: MLAM
    Ch.4.
68. **If ONC is used, follow the source's own recommended pipeline**: denoise (Ch.2's Marcenko-Pastur
    treatment) → construct a distance/observations matrix (Ch.3's variation of information or correlation-
    based metrics) → cluster (Ch.4's ONC) — rather than applying clustering to a raw, untreated feature set.
    Source: MLAM Ch.2-4, cumulative.
69. **Evaluate trend-scanning as an alternative or complement to the triple-barrier method for Phase 5
    labeling**, particularly where a fixed holding period or barrier geometry feels arbitrary relative to a
    mechanism's own natural time scale. Source: MLAM Ch.5.
70. **If trend-scanning is used, explicitly design a multiple-testing correction or a pre-registered,
    bounded set of look-forward periods (L) to search**, rather than adopting the method's own silence on
    this point — the L-search is itself a form of multiple comparisons. Source: MLAM Ch.5.
71. **If multiple meta-labeling classifiers are ever built, use the ensemble bet-sizing formula (t-statistic
    across n classifiers' predictions) to combine their outputs into a single bet size**, while checking the
    independence assumption it requires. Source: MLAM Ch.5.
72. **Adopt Clustered Feature Importance as the default feature-importance methodology once this project
    has a feature set of sufficient size to warrant clustering** — follow the full pipeline: denoise (Ch.2)
    → variation-of-information distance (Ch.3) → ONC clustering (Ch.4) → clustered MDI/MDA (Ch.6) — a more
    complete, integrated methodology than AFML's raw MDI/MDA/SFI triad alone, and more robust to nonlinear
    substitution effects than AFML's PCA-orthogonalization fix. Source: MLAM Ch.2/3/4/6, cumulative.
73. **Evaluate probability-weighted accuracy (PWA) as a classifier scoring function** alongside AFML's own
    accuracy/log-loss/F1 options, particularly for any future meta-labeling classifier. Source: MLAM Ch.6.
74. **Systematically test feature importance across all candidate labeling schemes (fixed-horizon, triple-
    barrier, trend-scanning) for any given feature set**, rather than committing to one labeling scheme in
    advance of that comparison. Source: MLAM Ch.6.
75. **If this project ever expands to a genuinely multi-instrument or multi-strategy setting, evaluate NCO
    (Nested Clustered Optimization) alongside HRP (AFML Ch.16) as candidate combination methods**, testing
    both head-to-head rather than assuming either is superior. Far-future, not currently planned. Source:
    MLAM Ch.7.
76. **Design the variant-budget tracking infrastructure (Phase 2) to record each trial's full return
    series, not just summary statistics**, so that ONC-based clustering can be applied at the end of Phase
    10 to compute an honest, conservative effective trial count E[K] and trial-variance for the final
    deflated Sharpe ratio — directly resolves AFML's Q14.1. Source: MLAM Ch.8.
77. **When reporting any final DSR or FWER result, explicitly decompose and report both sources of
    inflation separately**: effective multiple-testing count (via ONC clustering) and non-Normality (via
    estimated skewness/kurtosis) — the two compound independently and should not be conflated into one
    combined figure. Source: MLAM Ch.8.
78. **Always estimate and incorporate actual return skewness/kurtosis in any Sharpe-ratio-based
    significance test for a candidate MNQ strategy**, rather than assuming Normal returns — financial
    (especially hedge-fund-like) returns are typically negatively skewed and fat-tailed, and assuming
    Normality systematically understates true false-positive risk. Source: MLAM Ch.8.

**AFML (all 22 chapters) is now complete.** A full-book synthesis has been written in
`PHASE1_AFML_NOTES.md` (after the Chapter 22 notes), covering: the book's overall pipeline shape across
its five parts; the confirmed throughlines (Ch.4's machinery as the most-reused infrastructure; the three
complementary anti-overfitting tools; the three "Laws of Backtesting"; the "structural mismatch" category;
the v14.0-continuity point via Kyle's Lambda/VPIN); what AFML validates in RESEARCH_RULES.md without requiring
change vs. what it refines with new specificity (62 candidate refinements logged above, none yet applied);
and the two genuine tensions (#1, #3) that survived all 22 chapters unresolved. Per the owner's explicit
instruction, no RESEARCH_RULES.md changes have been made from this single book — the full candidate-refinement list
is preserved for cumulative evaluation once all five books are read.

## Part 1 (Chapters 2-5) interim synthesis

Part 1 of AFML ("Data Analysis") is now complete. Two things worth holding at this level rather than only
in per-chapter notes: (1) **Tension #1** (bar-construction techniques assume tick data; this project
defaults to OHLCV time bars) is the one finding serious enough to warrant an actual bounded empirical test
before Phase 3 commits to a feature-construction approach; (2) three independent convergences with
RESEARCH_RULES.md's existing principles (name-the-loser, the triple-barrier exit structure, effective-sample-size)
were found without needing any framework change — the pattern so far is that AFML *validates* decisions
already made under v14.0/v15.0 more often than it *contradicts* them, with Tension #1 as the one clear
exception requiring real, bounded, empirical follow-up.

## Open questions requiring future validation (compiled across all books)

See each book's own notes file for the full per-chapter list. Carried at top level here only once an
open question either (a) gets resolved by a later chapter/book, or (b) survives to the end-of-Phase-1
synthesis unresolved.

- **Q1.1** (AFML Ch.1): Do the book's later chapters' proposed overfitting-mitigation techniques
  constitute a rigorous solution or a partial mitigation? — open, pending Ch. 11–16.
- **Q1.2** (AFML Ch.1): Does "features first via ML, theory after" sit comfortably with RESEARCH_RULES.md
  §0.6's theory-before-testing discipline, or is there a real tension? — open, pending Ch. 6–9.
- **Q2.1** (AFML Ch.2): Does the tick/volume/dollar-bar statistical advantage over time bars actually
  hold for MNQ specifically? — open, high priority, requires MBO tick data to test, deferred to Phase 2/3.
- **Q2.2** (AFML Ch.2): How much of AFML's downstream machinery (labeling, sample weights, CV) is
  bar-type-agnostic vs. implicitly assuming non-time bars? — open, track while reading Ch. 3–9.
- **Q2.3** (AFML Ch.2): Does the OHLCV corpus need roll-adjustment, or does Databento already deliver a
  continuous front-month series? — open, RESEARCH_RULES.md §0.3's own flagged Phase 2 blocking question, now
  with a concrete candidate method (§Research-opportunity log #2) ready to apply.
- **Q3.1** (AFML Ch.3): Does meta-labeling's claimed overfitting-limiting/F1-improving property hold on
  this project's own MNQ research? — open, pending Phase 5+.
- **Q3.2** (AFML Ch.3): How should the same-bar barrier-collision ambiguity be resolved for this
  project's OHLCV data? — open, concrete Phase 7 design question.
- **Q4.1** (AFML Ch.4): Is "future information as a training-time sample weight is not leakage" fully
  sound for this project's use? — open, re-derive independently before Phase 5+ relies on it.
- **Q4.2** (AFML Ch.4): How exactly should effective-sample-size correction be applied to this project's
  own Phase 5 significance testing? — open, concrete design question.
- **Q5.1 — RESOLVED (2026-08-02, Phase 2)**: yes, qualitatively, with a frequency-dependent magnitude
  difference. At native 1-minute resolution, d=0.2 achieves stationarity while retaining 99.92%
  correlation with the original series (stronger than AFML's own ~99.5% headline figure); at daily
  resolution, d=0.4 is needed and only 64.67% correlation is retained. See
  `reports/PHASE2_FFD_CORWINSCHULTZ_REGIME.md` Section 1.
- **Q5.2** (AFML Ch.5): Is "minimum d passing an ADF test" the right selection criterion, or should d be
  chosen to optimize downstream predictive performance instead? — open design question.
- **Q6.1** (AFML Ch.6): Does setting `max_samples` to OHLCV-bar-level average uniqueness measurably close
  the OOB-vs.-true-out-of-sample accuracy gap on this project's own data? — open, hypothetical pending any
  ML model proposal.
- **Q6.2** (AFML Ch.6): Is bagging actually preferable to boosting for MNQ 1-minute OHLCV specifically, or
  is this an untested general claim? — open, to be tested empirically if/when ML modeling begins.
- **Q7.1** (AFML Ch.7): How should purging and embargo be adapted for this project's walk-forward,
  multi-year corpus split rather than the k-fold structure the chapter's examples assume? — open Phase 2/3
  design question.
- **Q7.2** (AFML Ch.7): Does RESEARCH_RULES.md's existing variant-budget discipline (this project's current answer
  to the *second* CV failure mode, multiple testing/selection bias, which Ch.7 explicitly defers to
  Ch.11-13) hold up once those chapters are read, or does the book propose refinements it should
  incorporate? — open, pending Ch.11-13.
- **Q8.1** (AFML Ch.8): Does the MDI/MDA-vs-PCA-ranking agreement check actually distinguish real MNQ
  signal from overfitting noise on this project's own eventual feature set? — open, concrete Phase 5 test
  once real features exist.
- **Q8.2** (AFML Ch.8): Should Chapter 4's uniqueness-based sample weighting enter the feature-importance
  calculation itself, not just the CV split? — open, not addressed explicitly in the source, needs
  independent derivation or a later chapter's treatment before Phase 5+ relies on any of MDI/MDA/SFI.
- **Q9.1** (AFML Ch.9): Does `neg_log_loss`-tuned hyperparameter selection actually produce a higher
  realized Sharpe ratio than `accuracy`-tuned selection on this project's own eventual MNQ classifier? —
  open; the author himself defers this exact verification to the reader rather than reporting it.
- **Q9.2** (AFML Ch.9): For a strategy that does not scale position size by model confidence (plausible for
  this project, given RESEARCH_RULES.md §0.1's stop-distance-driven, not confidence-driven, sizing) — is `accuracy`
  actually the more appropriate tuning score instead of `neg_log_loss`? — open, needs resolution before
  naively adopting Ch.9's general recommendation.
- **Q10.1** (AFML Ch.10): Do any of Ch.10's continuous position-sizing methods become relevant before this
  project's account compounds well beyond $400, or should they be treated as entirely deferred? — open
  scoping question, not urgent.
- **Q10.2** (AFML Ch.10): Could the probability-to-bet-size hypothesis-test derivation be repurposed as a
  binary accept/reject rule (z-statistic clears a threshold) rather than continuous sizing, making it usable
  at this project's current single-contract capital constraint? — open, speculative.
- **Q11.1** (AFML Ch.11): Does this project's MNQ-only scope conflict with AFML's own stated view that
  single-security strategies are likely false discoveries? — open, HIGH PRIORITY (see Tension #3 above),
  needs an explicit reasoned position before Phase 9-10.
- **Q11.2** (AFML Ch.11): Is the claim that walk-forward and walk-backward backtests are equally overfittable
  actually well-supported, or an assertion awaiting Chapter 12's fuller treatment? — **RESOLVED by Ch.12**:
  grounded in the sequence-dependence disadvantage, illustrated concretely with the 2007-2017 S&P 500
  example.
- **Q12.1** (AFML Ch.12): Is CPCV computationally tractable at this project's actual corpus scale (72 months
  of 1-minute OHLCV bars), and what N/k combination would be practical given available compute? — open,
  concrete Phase 2/3 design question if CPCV is adopted.
- **Q12.2** (AFML Ch.12): Should this project replace or supplement its provisional walk-forward corpus
  split with a CPCV-style path distribution within the 2020-23 development block? — open, high-value
  candidate for the end-of-Phase-1 synthesis.
- **Q13.1** (AFML Ch.13): Is MNQ's price/return behavior, following a future validated entry mechanism's
  signal specifically (not MNQ prices in general), plausibly well-described by a mean-reverting process? —
  open, concrete Phase 5+ test, strictly conditional on first having a validated mechanism.
- **Q13.2** (AFML Ch.13): If a mean-reverting process does fit, are the fitted parameters (and therefore the
  derived OTR) stable across this project's 2020-2025 corpus's distinct regimes? — open, Phase 5-8 design
  question, conditional on Q13.1.
- **Q14.1** (AFML Ch.14): Will this project's variant-budget log actually supply an accurate trial count
  *and* trial-variance estimate for DSR, or does the tracking mechanism need explicit redesign around DSR's
  specific input requirements? — **RESOLVED by MLAM Ch.8**: record each trial's full return series, then
  apply ONC clustering to the trials' correlation matrix at the end of Phase 10 to get a conservative,
  computable effective trial count E[K] and trial-variance V[{ŜR_k}] (annualized, minimum-variance-weighted
  per cluster). See MLAM Ch.8 notes for the complete procedure.
- **Q14.2** (AFML Ch.14): Should Phase 5+ significance testing adopt "bets" (not "trades") as its unit of
  sample-size counting from the outset? — open, low-uncertainty, likely yes, not yet formally adopted.
- **Q15.1** (AFML Ch.15): How should the IID-bets assumption underlying the entire strategy-risk framework
  be reconciled with this project's own non-IID/overlapping-label concerns (Ch.4, Ch.7)? — open, needs
  resolution before Phase 5+ trusts a computed P[p<p_θ*] at face value.
- **Q15.2** (AFML Ch.15): For any future candidate entry mechanism, what precision does it need to deliver
  — given RESEARCH_RULES.md's affordability-capped stop distance and the mechanism's realized bet frequency — to
  clear a reasonable target Sharpe ratio? — directly answerable via `binHR` once any specific mechanism and
  its bet frequency are known; not yet applicable since no mechanism has reached that stage.
- **Q16.1** (AFML Ch.16): If this project ever validates multiple distinct trading mechanisms, would HRP be
  an appropriate method for allocating capital or combining their signals? — open, entirely conditional on
  reaching a multi-mechanism stage not yet reached and possibly never reached given this project's scope.
- **Q17.1 — RESOLVED (2026-08-02, Phase 2), and surfaced a genuine gap**: yes. A CUSUM filter + a
  bounded rolling-ADF diagnostic (explicitly not the full SADF/QADF/CADF machinery — see Q17.2)
  confirm the COVID crash as the corpus's most extreme structural-break period, matching the
  existing narrative label. But 6 of the top-15 most-explosive dates and 107/301 CUSUM events fall
  OUTSIDE all four of RESEARCH_RULES.md §0.8's named regime windows, which don't cover 2025 at all — a real,
  statistically notable Q1 2025 instability episode has no current label or explanation. See
  `reports/PHASE2_FFD_CORWINSCHULTZ_REGIME.md` Section 3. Flagged as a follow-up item, not resolved.
- **Q17.2** (AFML Ch.17): Is the computational cost of SADF-style features tractable at this project's
  actual corpus scale (72 months of 1-minute bars) without dedicated HPC/parallelization work? — open,
  concrete design question if these features are adopted.
- **Q18.1** (AFML Ch.18): Does price-series entropy actually distinguish periods where momentum outperforms
  from periods where mean-reversion outperforms, on MNQ specifically? — open, concrete Phase 4/5 hypothesis.
- **Q18.2** (AFML Ch.18): Which encoding scheme produces the most reliable entropy estimate for MNQ's own
  return series, and does the choice materially change downstream feature predictive power? — open, Phase 3
  methodology question if entropy features are pursued.
- **Q18.3** (AFML Ch.18): Would a VPIN-style, entropy-based adverse-selection feature meaningfully predict
  the adverse selection the v14.0 cycle found decisively present, if Phase 7 ever revisits passive-limit
  execution? — open, strictly conditional on Phase 7 revisiting execution method at all.
- **Q19.1 — RESOLVED (2026-08-02, Phase 2)**: not cleanly. At daily resolution the estimator produces
  implausibly large spread estimates (median ~16.5 points, ~65 ticks) — the daily high-low range for
  a highly liquid instrument like MNQ is dominated by genuine intraday movement, not bid-ask bounce,
  breaking the estimator's core assumption. At 1-minute resolution results are more plausible in
  magnitude (~2.9 ticks median) but 39.0% of bars have exactly zero range (bar-emission sparsity,
  `PHASE2_OHLCV_CORPUS_AUDIT.md` Section 4), making many estimates degenerate. Not adopted as a
  reliable standalone feature from this check alone. See `PHASE2_FFD_CORWINSCHULTZ_REGIME.md` Section 2.
- **Q19.2** (AFML Ch.19): Does this project's archived v14.0 `KyleLambdaEstimator` match Ch.19's
  theoretical derivation, and does revisiting it suggest any refinement? — open, low-cost verification task.
- **Q19.3** (AFML Ch.19): Is VPIN actually predictive of anything relevant to this project's own MNQ
  research, tested independently? — open, directly extends Q18.3.
- **Q19.4** (AFML Ch.19): Would any of the four predatory-algorithm signatures be detectable and relevant
  on MNQ specifically, if the MBO corpus is re-engaged for a specific, justified question? — open,
  conditional on RESEARCH_RULES.md §0.3's standard being met.
- **Q20.1** (AFML Ch.20): If/when this project computes SADF-style or other O(N²)-or-worse features at full
  corpus scale, does Ch.20's triangular-partition + `mpPandasObj` pattern actually deliver tractable
  runtimes on this project's own hardware? — open, entirely conditional on Q17.2's features being adopted.
- **Q21.1** (AFML Ch.21): Would this project ever have a genuinely non-convex, analytically intractable
  decision problem that would benefit from a brute-force/quantum-computing-style reformulation? — open,
  currently speculative; no such problem has arisen under this project's single-instrument scope.
- **Q22.1** (AFML Ch.22): Should Ch.22's reported VPIN parameter set be used as a starting reference point
  if this project independently tests VPIN on MNQ? — open, directly extends Q18.3/Q19.3.
- **Q22.2** (AFML Ch.22): Would the "intrinsic event" threshold-robustness check generalize usefully to
  this project's own Phase 5+ overfitting-bias checklist for any threshold-based feature? — open, low-cost
  methodological candidate.
- **Q_MLAM2.1** (MLAM Ch.2): If this project ever builds a large, collinear feature set on MNQ's own OHLCV
  data, would Marcenko-Pastur-based denoising of the resulting feature-correlation matrix improve downstream
  feature-importance analysis or PCA-based dimensionality reduction? — open, speculative, a novel
  reinterpretation not proposed by the source itself.
- **Q_MLAM2.2** (MLAM Ch.2): Would this project's own corpus ever produce a TxN matrix with a comparable
  N/T ratio to what Marcenko-Pastur's asymptotic convergence assumes, if Q_MLAM2.1 is pursued? — open,
  conditional on Q_MLAM2.1.
- **Q_MLAM3.1** (MLAM Ch.3): Would normalized variation of information reveal meaningful nonlinear
  codependence between candidate MNQ features (or a feature and a label) that correlation would miss? —
  open, directly testable once any specific feature set exists.
- **Q_MLAM3.2** (MLAM Ch.3): Should this project adopt the cited optimal-binning formulas as the default
  discretization method for any entropy-based feature? — open, low-cost, likely yes.
- **Q_MLAM4.1** (MLAM Ch.4): Does ONC, applied to a variation-of-information-based observations matrix of
  MNQ's own engineered features, actually recover sensible, useful feature groupings? — open, directly
  plausible per the source's own generality claim but not itself empirically tested there.
- **Q_MLAM4.2** (MLAM Ch.4): What is ONC's computational cost at a realistic Phase 3+ feature-set scale,
  given its recursive higher-level reclustering step? — open, not addressed in the source material.
- **Q_MLAM5.1** (MLAM Ch.5): Does trend-scanning applied to MNQ's own price series produce more useful
  labels than triple-barrier labels for the same underlying signal? — open, a concrete head-to-head Phase 5
  comparison once any candidate mechanism exists.
- **Q_MLAM5.2** (MLAM Ch.5): Does the search over look-forward periods L in trend-scanning need an explicit
  multiple-testing correction? — open, needs independent resolution before adoption; not addressed by the
  source.
- **Q_MLAM5.3** (MLAM Ch.5): Would the ensemble bet-sizing formula perform as expected on real (possibly
  correlated, not IID) classifier outputs? — open, conditional on a multi-classifier stage not yet reached.
- **Q_MLAM6.1** (MLAM Ch.6): Does Clustered Feature Importance produce a materially cleaner signal than raw
  MDI/MDA/SFI on this project's own eventual MNQ feature set? — open, concrete Phase 3+ test.
- **Q_MLAM6.2** (MLAM Ch.6): Does probability-weighted accuracy provide a more useful scoring signal than
  accuracy/log-loss/F1 for any future classifier? — open, conditional on reaching a classifier-building
  stage.
- **Q_MLAM7.1** (MLAM Ch.7): If this project ever expands to multi-instrument/multi-strategy, would NCO or
  HRP be the more appropriate combination method? — open, entirely conditional on a scope expansion not
  currently planned.
- **Q_MLAM7.2** (MLAM Ch.7): Does adding detoning to NCO's clustering stage improve its RMSE reduction
  further, as the source's own Exercise 1 asks but does not answer? — open, low priority given current
  inapplicability.
- **Q_MLAM8.1** (MLAM Ch.8): When this project's own Phase 10 backtesting produces a set of completed
  trials, does clustering their return series via ONC produce a sensible, meaningfully-smaller-than-raw
  effective trial count E[K]? — open, directly testable once Phase 10 trials exist; this is now the planned
  procedure, not merely a hypothesis.
- **Q_MLAM8.2** (MLAM Ch.8): Are this project's own eventual candidate strategies' returns likely to exhibit
  meaningful skewness/kurtosis, such that assuming Normal returns would materially understate true false-
  positive risk? — open, empirically checkable once any candidate strategy's return series exists.
- **Q_HM2.1** (Halls-Moore Ch.2): would formalizing RESEARCH_RULES.md §0.13's qualitative evidence-review discipline
  as an explicit Bayesian updating procedure over mechanism-confidence add rigor? — open, speculative, low
  priority.
- **Q_HM3.1** (Halls-Moore Ch.3): does a Bayesian Beta-Binomial win-rate estimate offer a practical advantage
  over a frequentist win-rate-plus-CI for Phase 11's small-sample live/paper validation? — open, candidate
  for Phase 11 methodology.
- **Q_HM6.1** (Halls-Moore Ch.6): which volatility-estimation technique should back any future Phase 6
  regime/volatility filter — this chapter's Bayesian stochastic-volatility model, a simpler rolling realized-
  vol/EWMA estimate, or GARCH? — open, must be resolved via head-to-head empirical comparison; revisit once
  Part III's GARCH chapter (Ch.9-11) is read.
- **Q_HM6.2** (Halls-Moore Ch.6): is 2000-sample NUTS fitting (15-20 min per fit on daily data, per the
  author's own disclosure) computationally tractable at this project's actual data frequency (1-minute OHLCV)
  or live-trading cadence? — open, a concrete scaling concern independent of the model's statistical merit.
- **Q_HM9.1** (Halls-Moore Ch.9): does MNQ (1-minute and/or daily) exhibit a lag-1 or other short-lag
  autocorrelation analogous to the S&P 500 daily-close example, and if so is it a genuine tradeable effect or
  a known microstructure/data-construction artifact? — open, Phase 2/3 empirical test; treat any positive
  finding with staleness-gate suspicion (RESEARCH_RULES.md §0.7) given how well-known this class of effect is.
- **Q_HM9.2** (Halls-Moore Ch.9): what does the random walk's linearly-growing-variance property imply
  concretely for the reliability decay of any future MNQ trend-following mechanism as projection horizon
  lengthens? — open, conceptual framing question, not yet a concrete test.
- **Q_HM6.1 update (Halls-Moore Ch.11)**: now substantially narrowed, not fully resolved. Ch.11's GARCH is
  provisionally favored over Ch.6's Bayesian stochastic volatility model as the first Phase 6 candidate to
  benchmark, on two literature-grounded grounds — compute cost (GARCH fitting is near-instantaneous vs. the
  Bayesian model's 15-20 minute NUTS fit) and maturity/track record (GARCH is the standard, battle-tested
  industry tool). The Bayesian model's genuine advantage (a full posterior distribution over volatility,
  not just a point estimate) remains a reason to keep it as a secondary comparison candidate, conditional on
  a downstream use case that actually needs full posterior uncertainty. Still requires empirical validation
  on MNQ's own return series before being treated as a decision — a reasoned literature comparison, not yet
  evidence.
- **Q_HM12.1 — RESOLVED by owner (2026-08-02)**: the framework stays centered on **outright MNQ trading only**.
  No multi-instrument pairs trading or portfolio-style cointegration research is in scope, full stop — this
  rules out the cross-instrument variant (e.g., against NQ) entirely, regardless of capital constraints. A
  calendar-spread/contract-roll-structure variant (both legs remaining MNQ) *may* be considered as a future
  research hypothesis only if it directly relates to MNQ-specific structures — but this is not a standing
  green light: any such candidate still requires its own separate empirical validation and explicit owner
  approval during a future research phase (Phase 5+), exactly like any other candidate mechanism. Candidate
  #92 (calendar-spread cointegration) is downgraded from "speculative, scope-conditional" to "speculative,
  narrowly in-scope pending future validation and approval" — not a decision to pursue it, just confirmation
  it is not categorically excluded the way cross-instrument pairs trading now explicitly is.
- **Q_HM12.2** (Halls-Moore Ch.12): if the calendar-spread variant is judged in-scope, does RESEARCH_RULES.md §0.3's
  already-flagged Phase 2 contract-roll/multi-month-per-file audit surface the needed data directly, or does
  it require separate acquisition? Connects to an existing open Phase 2 blocking question.
- **Q_HM12.3** (Halls-Moore Ch.12): does the demonstrated R-vs-MATLAB Johansen-test discrepancy on identical
  data generalize into a standing project practice — cross-checking borderline-significant results against a
  second implementation? Open, general methodology question.
- **Q_HM13.1** (Halls-Moore Ch.13, speculative/low priority): could the Kalman Filter's general state-space
  machinery be reinterpreted for a single-instrument use case (e.g., a time-varying AR(1)/momentum coefficient
  for MNQ's own returns) rather than the book's own cross-asset hedge-ratio application? Not discussed in the
  book — this project's own extrapolation, unvalidated, and not to be prioritized over evidenced candidates.
- **Q_HM14.1** (Halls-Moore Ch.14): does an HMM fit to MNQ's own return series independently discover a
  regime segmentation resembling this project's own theory-driven 2020-2025 corpus-split regimes (COVID
  crash, 2021 trend, 2022 bear, 2023-2024 recovery)? A concrete, falsifiable Phase 2/3 cross-check.
- **Q_HM14.2** (Halls-Moore Ch.14): for a future Phase 6 regime/volatility mechanism, does the actual need
  call for a continuous risk-scaling signal (GARCH/Bayesian SV) or discrete regime-conditional veto/switch
  (HMM)? Should be decided before, not after, any head-to-head empirical benchmark among the three candidates.
- **Q_HM14.3** (Halls-Moore Ch.14): how should the number of HMM regime states (K) be chosen for MNQ, given
  the book's own admission this is asset-class/timeframe-dependent with no default rule?
- **Q_HM22.1** (Halls-Moore Ch.22, speculative): does clustering MNQ's own normalized bar shapes (via ONC,
  not plain K-Means) reveal a follow-on-matrix structure that survives an honest, out-of-sample, significance-
  tested check, unlike the book's own in-sample-only demonstration? Requires a stated mechanism (RESEARCH_RULES.md
  §0.6) before being pursued — the book provides no "name the loser" story for this pattern.
- **Q_HM26.1** (Halls-Moore Ch.26, speculative, staleness-gated): does a rolling ARMA+GARCH directional
  forecast applied to MNQ show similarly regime-concentrated performance (strong only in high-volatility/
  high-serial-correlation periods) as the book's own S&P 500 example (strong in the 1970s and 2008-2009, weak
  otherwise)? If so, any aggregate backtest Sharpe must be treated with suspicion until reported regime-by-
  regime (RESEARCH_RULES.md §0.8). A candidate Phase 5 question, but ARIMA+GARCH directional forecasting is a
  well-known technique warranting extra staleness-gate scrutiny (§0.7).
- **Q_HM27.1** (Halls-Moore Ch.27, speculative, staleness-gated): is a Bollinger-Band/z-score mean-reversion
  entry-exit mechanism, applied to MNQ's own price relative to its own rolling mean (not a cross-instrument
  spread), worth testing as a candidate Phase 5 mechanism? An extremely well-known retail technique requiring
  particular staleness-gate scrutiny (RESEARCH_RULES.md §0.7) before being taken seriously.
- **Q_HM29.1** (Halls-Moore Ch.29, speculative): does a classifier trained on MNQ's own short-lag returns
  predict next-bar direction out-of-sample, and is there a stated, falsifiable mechanism (RESEARCH_RULES.md §0.6) for
  why — not just an empirical pattern found by a classifier? The book's own AREX demonstration does not meet
  this project's validation standard (no significance testing, no variant-budget accounting, single-asset
  only) and should not be treated as evidence, only as a structural template.
- **Q_HM14.2 update (Algo Trading Cheat Codes Ch.7)**: further refined, not contradicted. Unlike Ch.6's risk
  overlays and Halls-Moore Ch.31's HMM filter (both drawdown-only, no reliable profit gain), Ch.7's directional
  trend-alignment filters improved both profit and drawdown together, fairly consistently across 8 base
  strategies. The likely reason: a directional filter removes structurally-likely-wrong counter-trend trades,
  not just risky ones — a different mechanism than a volatility/loss-triggered risk overlay. This project's
  own future regime-filter evaluation should distinguish filter *type* (directional-alignment vs. risk-
  avoidance) when setting expectations, rather than assuming a uniform benefit profile. Also adds a fourth,
  structurally distinct regime/filter candidate (a plain trend/momentum-direction gate, candidate #125) to the
  existing GARCH/Bayesian-SV/HMM menu.
- **Q_HM14.2 update (Halls-Moore Ch.31)**: refined further. This chapter's own SPY result (an HMM regime
  filter cut max drawdown from ~56% to ~24% while leaving Sharpe/CAGR roughly flat) suggests the correct
  success criterion for any future MNQ regime/volatility filter (GARCH #87, Bayesian SV #81, or HMM #94)
  should treat drawdown/tail-risk reduction as a primary evaluation axis, not just Sharpe or CAGR improvement
  — a validation design checking only for Sharpe gains could wrongly reject a genuinely useful risk overlay.
- **Q_HM32.1** (Halls-Moore Ch.32): at whatever point this project designs its own live/paper-trading
  monitoring system (Phase 11-12), should an annualized (rescaled for MNQ's actual trading frequency) rolling
  Sharpe, benchmarked against both zero and a relevant passive baseline, be adopted as the standing decay-
  monitoring signal? A reasonable, low-cost default per this chapter, not yet a decision.

## Halls-Moore Chapters 2-6 (Part II, Bayesian Statistics) — cross-book notes

Part II is now complete. No tensions with AFML/MLAM were found — the two prior books are almost entirely
frequentist/resampling-based (bootstrap, purged/embargoed CV, combinatorial purging), so Bayesian inference,
MCMC/PyMC3, and stochastic-volatility modeling are all genuinely new *tools* relative to the corpus so far,
not restatements. One notable **convergence** (Ch.3): AFML's meta-labeling frames a trade's binary correct/
incorrect outcome as a supervised-classification problem; Halls-Moore Ch.3 frames the structurally identical
binary-outcome setting as a Bayesian binomial-proportion estimation problem. Both are valid views of the same
underlying data; which framing is more useful for small-sample live-validation win-rate estimation (Phase 11)
is an open, project-specific question (Q_HM3.1), not a contradiction to resolve now. Chapter 6 (Bayesian
Stochastic Volatility) is the part's one directly actionable finding: a candidate Phase 6 volatility-regime
filter, explicitly logged as a hypothesis to benchmark against simpler alternatives, not a decision (per
RESEARCH_RULES.md §0.13's simplicity-first discipline) — see candidate refinement #81 in `PHASE1_HALLSMOORE_NOTES.md`.
Candidate-refinement log now totals 81 items across AFML (#1-62), MLAM (#63-78), and Halls-Moore Part II
(#79-81); none applied to RESEARCH_RULES.md, per the owner's standing cumulative-evaluation-only-at-end-of-Phase-1
instruction.

## Halls-Moore Chapters 7-9 (Part III, Time Series Analysis, begun) — cross-book notes

Part III opens with foundational serial-correlation/random-walk/white-noise machinery — mostly first-
principles statistics with no direct AFML/MLAM overlap in mechanics, though two connections are worth
recording. **(1)** Ch.9's Backward Shift/Difference operators (∇xₜ = xₜ − xₜ₋₁, an integer-order difference)
are a cruder special case of AFML Ch.5's fractional differencing (order d ∈ (0,1)) — this chapter fills in
the elementary layer AFML's own Ch.5 assumed as background, and makes explicit *why* AFML bothered generalizing
to fractional order: plain integer differencing (this chapter's ∇) achieves stationarity but destroys all
memory, exactly the stationarity-vs-memory tradeoff AFML Ch.5 opened with. No tension — a useful missing-link
connection, not previously stated in either book's own terms. **(2)** Ch.9's worked S&P 500 example (a
statistically notable lag-1 negative autocorrelation in daily closes, explicitly flagged by the author as
"unlikely to be due to random sampling variation") is a textbook instance of exactly the kind of well-known,
easily-interpreted public pattern RESEARCH_RULES.md §0.7's staleness gate warns against celebrating as a fresh
discovery — logged as candidate refinement #83 and open question Q_HM9.1, to be checked against MNQ directly
rather than assumed to transfer. Ch.8's correlogram/ACF machinery (candidate #82) is the most directly
actionable item so far in Part III — a low-cost, standard Phase 3 diagnostic tool with an explicit built-in
multiple-comparisons caveat, reinforcing (not adding to) RESEARCH_RULES.md's existing FWER/variant-budget discipline.
Candidate-refinement log now totals 83 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-83); none applied to
RESEARCH_RULES.md.

## Halls-Moore Chapters 10-11 (ARMA, ARIMA/GARCH) — cross-book notes

Two findings worth holding at this level. **(1) A genuine methodological convergence with AFML Ch.17
(Structural Breaks, CUSUM/SADF)**: Ch.11's ARIMA fit to post-2013-only S&P 500 data passed its own Ljung-Box
test only because the evaluation window excluded the 2007-2008 volatility-clustering period — the chapter's
own explicit diagnosis. This is a concrete, worked example of exactly the kind of regime-dependent validation
failure AFML Ch.17's CUSUM/SADF explosiveness tests exist to catch (applied to the *selection* of an
evaluation window, not just to the raw price series) — complementary tools attacking the same failure mode
from different angles, not previously connected across the two books. This directly strengthens the case
(candidate #85) that RESEARCH_RULES.md §0.8's regime-by-regime reporting requirement is a proven-necessary defense,
not just good practice, since this project's own 2020-2025 corpus spans comparably distinct regimes (COVID
crash, 2021 trend, 2022 bear, 2023-2024 recovery). **(2)** Ch.11's GARCH substantially narrows (but does not
yet resolve) Q_HM6.1, provisionally favoring GARCH over Ch.6's Bayesian stochastic-volatility model as the
first Phase 6 volatility-filter candidate on compute-cost and maturity grounds — see updated Q_HM6.1 entry
above. Candidate-refinement log now totals 87 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-87); none
applied to RESEARCH_RULES.md.

## Halls-Moore Chapter 12 (Cointegrated Time Series) — cross-book notes and a flagged scope question

Cointegration is a genuinely new topic relative to the entire corpus — neither AFML nor MLAM covers unit-root
tests, Engle-Granger/CADF, or the Johansen test. This chapter is also the **first place in Phase 1 where a
technique's applicability to this project's single-instrument scope is genuinely ambiguous** rather than
clearly in- or out-of-scope. MLAM's "structural mismatch" category (5 prior instances: AFML Ch.10/16/21, MLAM
Ch.2/7) was reserved for techniques with *no* plausible single-instrument reinterpretation (portfolio
weights, multi-asset covariance matrices). Cointegration doesn't fit that mold cleanly: a calendar spread
between MNQ's own front-month and next-month contracts is arguably still "MNQ," and would use exactly this
chapter's CADF machinery. This is logged as **Q_HM12.1, explicitly flagged for owner input** rather than
resolved unilaterally, per RESEARCH_RULES.md §5.7's guidance to ask when a genuinely unclear scope question arises —
this is not a "major architectural change" in the engineering sense, but it is a scope-defining question about
what "a framework for MNQ" is allowed to mean, which this session is not positioned to answer on the owner's
behalf. Separately, four general-purpose statistical cautions were logged (candidates #88-91) that apply
regardless of how the scope question resolves — most notably #88, which is an **independent, second-source
reinforcement** of Ch.11's regime-selection lesson (candidate #85): unit-root tests are separately documented
here as struggling to distinguish highly-persistent-stationary from genuinely-non-stationary processes across
regime changes, arrived at via a completely different mechanism (finite-sample test power) than Ch.11's
evaluation-window-selection pitfall — two independent lines of evidence converging on the same conclusion
that this project's regime-by-regime reporting requirement (RESEARCH_RULES.md §0.8) is necessary. Candidate-refinement
log now totals 92 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-92); none applied to RESEARCH_RULES.md.

## Halls-Moore Chapters 13-14 (Kalman Filter, HMM) — Part III now complete

Ch.13's sole worked example (dynamic ETF-pair hedge ratio) is confirmed out of scope by the owner's Q_HM12.1
resolution; its general state-space machinery remains theoretically available for a speculative, unvalidated
single-instrument reinterpretation (Q_HM13.1), not prioritized. Ch.14 (HMM) is a welcome contrast: its central
application (regime detection on a single returns series, demonstrated on the S&P 500) is directly
single-instrument-applicable with no scope tension at all, and adds a **third named candidate** (alongside
GARCH #87 and Bayesian SV #81) for a future Phase 6 regime/volatility mechanism — distinguished by kind, not
just by cost: HMM estimates discrete regime membership, while GARCH/Bayesian SV estimate continuous
volatility levels. Which is actually needed depends on a decision (Q_HM14.2) this project has not yet made
about the eventual mechanism's own requirements — logged as a decision to make deliberately, not a three-way
horse race to run blindly. A concrete, appealing Phase 2/3 cross-check was also generated (candidate #95):
fit an unsupervised HMM to MNQ and see whether it independently rediscovers the project's own theory-driven,
hand-labeled 2020-2025 regime boundaries (RESEARCH_RULES.md §0.8) — informative either as corroboration or as an
honest discrepancy worth investigating.

**Part III (Time Series Analysis, Ch.7-14) is now complete.** Net contribution after the Q_HM12.1 scope
resolution: eight directly-reusable methodology items (correlogram/ACF #82, AIC/BIC/Ljung-Box #84, squared-
residuals heteroskedasticity check #86, two independent regime-selection-window cautions #85/#88, OLS
direction asymmetry #89, cross-implementation caution #90, sample-size sufficiency #91, filtering-vs-smoothing
lookahead distinction #93) plus three named Phase 6 regime/volatility candidates (#81, #87, #94) and one
concrete cross-check proposal (#95). Explicitly excluded from the project's scope per owner decision:
cointegration/pairs-trading and Kalman-filtered dynamic hedge ratios in their book-demonstrated multi-
instrument form (a narrow, future-gated MNQ calendar-spread variant remains theoretically available, #92, but
not pursued now). Part III's clearest lesson for reading Part IV: verify single-instrument applicability
explicitly per chapter rather than assuming a technique transfers, since this book's two most mathematically
sophisticated Part III chapters (cointegration, Kalman filtering) turned out to be historically developed
almost exclusively in multi-instrument contexts. Candidate-refinement log now totals 95 items (AFML #1-62,
MLAM #63-78, Halls-Moore #79-95); none applied to RESEARCH_RULES.md.

## Halls-Moore Chapters 15-18 (Part IV, Statistical Machine Learning, begun) — cross-book notes

Chapters 15-17 (ML taxonomy, supervised learning formalism, OLS-as-MLE) produced **no new candidate
refinements or open questions** — the first stretch of the entire corpus to do so, directly confirming (not
merely assuming) the pacing plan's premise that Part IV would substantially overlap AFML/MLAM's existing,
more advanced treatment. Chapter 18 (Tree-Based Methods) was a partial exception: its Recursive Binary
Splitting mechanics and Gini/entropy/hit-rate splitting criteria fill in the single-tree-construction layer
AFML Ch.6's more advanced ensemble treatment assumed as background (a genuine, complementary addition, not a
duplicate), and its empirical AMZN demonstration produced the session's one concrete, reusable finding:
AdaBoost measurably overfits beyond ~100 estimators while bagging/Random Forest MSE plateaus — a quantified,
mechanism-level instance of a caution AFML's own bagging-vs-boosting discussion made only theoretically.
Logged as candidate #96. Candidate-refinement log now totals 96 items (AFML #1-62, MLAM #63-78, Halls-Moore
#79-96); none applied to RESEARCH_RULES.md.

## Halls-Moore Chapter 19 (Support Vector Machines) — genuinely new model class

Unlike Ch.15-17, this chapter delivered genuinely new content: SVMs (maximal margin classifier → soft-margin
support vector classifier → kernel-based support vector machine) are not used anywhere else in the five-book
corpus, since AFML/MLAM build their classification architecture around tree ensembles. The most important
cross-book connection is a **concrete integration cost, not a tension**: AFML's meta-labeling/bet-sizing
architecture (Ch.10) is built on calibrated classifier *probabilities*, while SVMs are natively
non-probabilistic (a hard decision-boundary side, not p(y=1|x)) — any future use of an SVM for MNQ
meta-labeling would need explicit probability recalibration, unlike the tree ensembles the corpus has used so
far, which produce probability-like outputs natively. Logged as candidate #97, alongside a more speculative,
low-priority candidate (#98, the radial kernel's localized behavior) that should not be pursued without a
concrete, already-identified MNQ research need. Candidate-refinement log now totals 98 items (AFML #1-62,
MLAM #63-78, Halls-Moore #79-98); none applied to RESEARCH_RULES.md.

## Halls-Moore Chapter 20 (Model Selection and Cross-Validation) — Tension #4 found

See **Tension #4** above (disagreements log) for the full detail: this chapter correctly names time-series
leakage as a reason random validation splits are invalid, then implements unpurged k-fold CV on serially
correlated data one section later without acknowledging the inconsistency — the clearest, most concrete
"how this mistake actually happens" illustration anywhere in the corpus, reinforcing rather than weakening
RESEARCH_RULES.md §0.5's existing purged/embargoed-CV requirement. The chapter's bias-variance decomposition itself
(Eq. 20.8-20.11) is a genuine complementary addition — more explicit than AFML/MLAM's own treatment, though
not a new principle. Logged as candidate #99 (a standing code-review checklist item, not a research task).
Candidate-refinement log now totals 99 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-99); none applied to
RESEARCH_RULES.md.

## Halls-Moore Chapters 21-23 — Part IV now complete

Ch.21 (Unsupervised Learning survey) added nothing new, substantially covered by MLAM Ch.2 and AFML Ch.8's
PCA-ranking cross-check. Ch.22 (Clustering) produced two results: a genuine **Convergence** — MLAM's ONC
(already validated in this corpus, four applications) directly solves the two weaknesses this chapter's own
text admits K-Means has (arbitrary K, split-sensitivity), logged as candidate #101 — and a genuinely new,
speculative, single-instrument-applicable research idea: clustering individual bars by normalized shape
(High/Open, Low/Open, Close/Open) and building an empirical cluster follow-on/transition matrix, explicitly
flagged at the same in-sample-only, unvalidated, no-stated-mechanism status the book's own text gives it
(candidate #100, open question Q_HM22.1) — a different feature space entirely from the corpus's existing
returns-based regime candidates (GARCH, Bayesian SV, HMM). Ch.23 (NLP/sentiment via SVM on Reuters) is **out
of scope** given this project's exclusively price-based data corpus (RESEARCH_RULES.md §0.3) — read per Phase 1's
complete-coverage requirement but not developed further, with no forced relevance.

**Part IV (Statistical Machine Learning, Ch.15-23) is now complete.** It contributed fewer but more targeted
findings than Parts II-III, consistent with the pacing plan's premise that a broad ML textbook would
substantially overlap two already-thorough financial-ML monographs: SVMs as a genuinely new model class
(#97-98), a corpus-first internal-inconsistency Tension reinforcing the existing purged-CV requirement (#99,
Tension #4), a concrete boosting-overfitting demonstration (#96), and the two Ch.22 findings above. Candidate-
refinement log now totals 101 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-101); none applied to RESEARCH_RULES.md.

## Halls-Moore Chapters 24-26 — Part V begun

Ch.24 (QSTrader intro) and Ch.25 (multi-ETF portfolio rebalancing) confirmed the expected pattern: QSTrader
scaffolding and a multi-instrument "structural mismatch" case respectively, contributing one minor Convergence
(realistic-costs-by-default as good general practice, already consonant with RESEARCH_RULES.md §0.4) and no new
candidates. **Chapter 26 was a valuable exception**, and the most substantively important chapter in Part V so
far: a genuinely single-instrument (S&P 500) ARIMA+GARCH directional strategy, producing two concrete,
directly reusable findings. **(1)** A worked, explicit look-ahead-bias bug and fix — the chapter's own
forecast-output pipeline initially misaligned a prediction with the wrong date, caught and corrected by the
author with a one-day lag-shift, a clean illustration of exactly the kind of off-by-one leakage error RESEARCH_RULES.md
§0.10's forward-only discipline exists to catch (candidate #102). **(2)** A genuinely new addition to the
project's bias vocabulary: "methodology-availability hindsight bias" (using a statistical technique on
historical data predating that technique's invention), distinct from AFML/MLAM's existing named-bias checklist
(RESEARCH_RULES.md §0.7) — currently low-relevance to this project's own 2020-2025 corpus (all five books' techniques
predate it), but worth adding to the checklist regardless (candidate #103). The chapter's own honestly
regime-dependent results (strong performance concentrated in the 1970s and 2008-2009 crisis, weak otherwise)
produced a tempered, staleness-gated candidate question (Q_HM26.1) — ARIMA+GARCH directional forecasting on a
major index is a well-known technique, and its regime-concentrated success pattern is itself suggestive of a
crisis-specific, possibly-competed-away edge rather than a robust one. Candidate-refinement log now totals 103
items (AFML #1-62, MLAM #63-78, Halls-Moore #79-103); none applied to RESEARCH_RULES.md.

## Halls-Moore Chapter 27 (Cointegration-Based Pairs Trading) — three transferable findings despite out-of-scope core application

The chapter's pairs-trading application (Alcoa/Arconic vs. a natural gas ETF) is out of scope per Q_HM12.1, as
expected, but produced three genuinely useful, general findings. **(1)** A research-discipline caution: the
CADF test on the hypothesized pair *failed* (p=0.3492, cannot reject no-cointegration), yet the author
proceeded to backtest anyway, transparently framed as pedagogical rather than as evidence of a real edge —
logged as candidate #104, a pattern this project should watch for in its own workflow (a failed pre-specified
test should conclude that research line, not quietly become a "let's see anyway" backtest without explicit,
separate justification). **(2)** A second, distinct lookahead-bias mechanism — the hedge ratio was calibrated
on the *same* data window the strategy was then backtested on, explicitly self-flagged by the author as
"grossly exaggerating" the reported 1.22 Sharpe ratio. This is a different failure mode than Ch.26's
date-misalignment bug (in-sample parameter calibration vs. an off-by-one pipeline error) — a second,
independent "caught in the act" illustration reinforcing RESEARCH_RULES.md's walk-forward/purged-CV discipline
(§0.5/§0.8), logged as candidate #105. **(3)** The reported Sharpe was honestly diagnosed by the author as
driven almost entirely by a single lucky month (January 2015), directly consistent with the failed
cointegration test — a clean, concrete instance of the return-concentration risk AFML Ch.14's HHI metric
exists to catch. Separately, the underlying Bollinger-Band/z-score entry-exit mechanism itself is not
inherently multi-instrument and was logged as its own single-instrument-applicable candidate (#106, Q_HM27.1),
distinguished explicitly from the out-of-scope pairs-trading context it was demonstrated in, though flagged for
particular staleness-gate scrutiny given how well-known this specific technique is. Candidate-refinement log
now totals 106 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-106); none applied to RESEARCH_RULES.md.

## Halls-Moore Chapter 28 (Kalman Filter Pairs Trading) — a positive forward-only design contrast

Also out of scope (Q_HM12.1), but produced one useful general finding: the Kalman Filter's recursive, online
parameter estimation (θₜ computed using only data up to day t) is naturally forward-only-compliant, in direct,
positive contrast to Ch.27's static hedge-ratio strategy (which the author himself flagged as leaking via
full-sample calibration). Together, Ch.26 (a pipeline misalignment bug), Ch.27 (a full-sample calibration
flaw), and Ch.28 (a design that avoids the flaw) form a small, complementary internal case-study set on
forward-only discipline from three different angles — logged as a general engineering heuristic (candidate
#107: prefer recursive/online over full-sample parameter estimation where a parameter must be data-derived).
Results were honestly reported without inflation (Sharpe 0.65, 817-day max drawdown duration). Candidate-
refinement log now totals 107 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-107); none applied to RESEARCH_RULES.md.

## Halls-Moore Chapter 29 (Supervised Learning for Intraday Returns) — the corpus's most directly relevant Part V chapter

The first genuinely single-instrument, intraday, ML-driven directional strategy in the whole corpus (AREX's
own lagged minutely returns predicting its own next-bar direction) — the closest structural analog yet to a
plausible MNQ Phase 5+ mechanism, though logged strictly as a template requiring an independent stated
mechanism (Q_HM29.1), not a finding. Produced four genuinely useful items: a concrete class-imbalance/
confusion-matrix illustration with a serial-correlation-aware caution against naive class-rebalancing
(candidate #108); a **notable positive counter-example to Ch.20's own Tension #4** — this chapter explicitly
distinguishes an illustrative random train/test split from the methodologically correct temporal
out-of-sample split and uses the correct one for the actual backtest, demonstrating that this book's own
rigor is inconsistent chapter-to-chapter (not just book-to-book), reinforcing the general lesson that every
source's methodology must be checked on its own terms, including re-checking the same book; a short-sample-
period CAGR caution (candidate #109); and a quantified model-complexity/inference-latency engineering
consideration relevant to any future Phase 11 deployment (candidate #110). Candidate-refinement log now
totals 110 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-110); none applied to RESEARCH_RULES.md.

## Halls-Moore Chapter 30 (Sentiment Analysis) — out of scope, no candidates

Requires an unowned vendor NLP data source (RESEARCH_RULES.md §0.3) and uses multi-instrument sector baskets
(Q_HM12.1) — out of scope on two independent grounds. Continued the book's honest-reporting pattern (a
strong-looking defence-sector Sharpe explicitly caveated as concentrated in a single year), reinforcing
rather than adding to RESEARCH_RULES.md §0.8. No candidates logged.

## Halls-Moore Chapter 31 (HMM Regime Detection) — refines the project's regime-filter evaluation criteria

Directly relevant and single-instrument (SPY): an out-of-sample-trained HMM risk-manager overlay, paired
deliberately with a weak trend-following base strategy to isolate the overlay's own effect (candidate #111).
**The central finding directly refines Q_HM14.2**: the filter's real, honestly-reported benefit was cutting
maximum drawdown roughly in half (~56%→~24%) while leaving Sharpe and CAGR only modestly changed — this
project's own future regime/volatility-filter candidates (GARCH #87, Bayesian SV #81, HMM #94) should
therefore be evaluated primarily on drawdown/tail-risk reduction, not assumed to need a Sharpe improvement to
be judged successful. A second, genuinely new and important caution was also logged (candidate #112): any
trade-filtering risk overlay reduces the effective sample size available to validate the surviving trades'
robustness, directly compounding with AFML Ch.4's already-established effective-sample-size discipline
(RESEARCH_RULES.md §0.5) — a regime filter is itself a form of sample selection requiring its own statistical-validity
accounting, not a free improvement. Candidate-refinement log now totals 112 items (AFML #1-62, MLAM #63-78,
Halls-Moore #79-112); none applied to RESEARCH_RULES.md.

## Halls-Moore Chapter 32 (Strategy Decay) — Halls-Moore now COMPLETE, full-book synthesis written

The book's final chapter: the annualized rolling Sharpe ratio as a technique-agnostic, low-cost decay-
monitoring tool, applied honestly to three of the book's own prior strategies (including one — the Kalman
Filter pairs trade — where the author candidly admits how difficult a real-time retirement decision would
have been mid-backtest, before a later recovery became visible). Two genuine refinements logged: treat large
*positive* performance surprises with the same investigative scrutiny as negative ones, since they may signal
an unanticipated regime shift (candidate #113); and require a specific, investigated causal hypothesis for
any observed decay (candidate #114, directly extending RESEARCH_RULES.md §0.6's "name the loser" discipline into the
ongoing-monitoring phase, illustrated by the book's own ARNC/UNG example hypothesizing Alcoa's own hedging as
the decay mechanism), plus benchmarking against a passive baseline's own rolling Sharpe rather than an
absolute cutoff (candidate #115). Logged as a reasonable default (Q_HM32.1) for this project's own future
Phase 11-12 live-monitoring design, not yet a decision.

**A full-book synthesis has been written** in `PHASE1_HALLSMOORE_NOTES.md`, covering: the book's overall shape
(Parts II-IV textbook-level, Part V more valuable than expected despite QSTrader dependence); its most
important recurring theme (scope navigation — several sophisticated Part III techniques turned out to be
historically multi-instrument-native, requiring the one explicit owner-escalated scope decision in Phase 1 so
far, Q_HM12.1); a second recurring theme (uneven internal rigor — Tension #4's carelessness and Ch.29's
counter-example care exist side by side in the same book, reinforcing that no source earns blanket trust,
including this one); a full accounting of what the book validates vs. refines in RESEARCH_RULES.md; and an assessment
that its rank-5 source-hierarchy placement (§0.12) remains appropriate but should be applied per-instance,
not uniformly. Halls-Moore contributed candidates **#79-115** (37 items) to the cumulative log, bringing the
corpus-wide total to **115** (AFML #1-62, MLAM #63-78, Halls-Moore #79-115); none applied to RESEARCH_RULES.md, per
the owner's standing cumulative-evaluation-only-at-end-of-Phase-1 instruction.

## Algo Trading Cheat Codes (Kevin Davey) — begun, rank 6, hypothesis-generator posture

The fourth book in the approved reading order and the first at rank 6 of RESEARCH_RULES.md's source hierarchy (§0.12):
every claim — however specific or confidently stated — is a candidate to test, never evidence, and earns no
credibility from appearing in print. A short (186-page), retail-practitioner book by an independent futures
trader, structured as 10 chapters across 4 informal sections (General Tips; Improving Entries; Improving
Existing Strategies; Improving Exits). Ch.1 (a staleness/crowding thesis, purely experiential) produced two
speculative hypothesis-generation prompts (non-round bar-aggregation intervals #116; cross-market leading-
indicator signals #117, flagged as needing its own scope discussion rather than assumed resolved by
Q_HM12.1's cointegration-specific answer) — both explicitly logged as unverified ideas requiring independent
mechanism justification (RESEARCH_RULES.md §0.6) before any pursuit. Ch.2 (career/business-model advice) contained no
research content at all and produced no candidates. Candidate-refinement log now totals 117 items (AFML
#1-62, MLAM #63-78, Halls-Moore #79-115, Cheat Codes #116-117); none applied to RESEARCH_RULES.md.

## Algo Trading Cheat Codes Chapters 3-6 — first genuine cross-book convergence found in rank-6 material

Ch.3 (15 tips) was mostly Convergence with already-adopted principles, plus one research-process technique
(test entries with a trivial exit first to isolate signal quality, candidate #118). Ch.4 (Bar Size Study) and
Ch.5 (Mean Reversion Study) are the book's first genuine large-scale empirical studies (40 futures markets,
including @NQ/@ES as directly relevant reference instruments, though not MNQ itself) — both honestly report
negative/mixed average results and rank candidates only relatively, a practitioner-level echo of "a failed
hypothesis is a valuable result." Key results: an always-in mechanical breakout rule is transaction-cost-
dominated at small bar sizes, profitable only at 720-minute+ aggregations once realistic costs are included
(candidate #119); moving-average-deviation mean reversion ranked best of 10 tested ideas, though still
net-negative on average (candidate #120); combining signals with AND outperformed OR (candidate #121).

**Chapter 6 (Risk Protection Techniques) produced this project's first genuine cross-book convergence within
Phase 1's rank-6 material**: its central, repeated finding — that none of four tested risk-management overlays
(daily loss limiter, post-loss delay, weekend-flattening, volatility kill switch) reliably improved raw
profit, and should instead be judged on risk-adjusted/psychological grounds — independently arrives at the
same conclusion Halls-Moore Ch.31 reached via its own HMM regime-filter test (drawdown reduction, not Sharpe/
profit improvement, is the appropriate success criterion for a risk overlay). Two structurally unrelated
sources (a rigorous single-instrument SPY regime-detection test in Halls-Moore, and four crude-oil ad hoc
overlay tests in this book), using entirely different techniques, reached the same evaluation-criteria
conclusion — a genuine, if modest, corroboration worth remembering when this project designs its own future
risk-overlay validation (logged as candidate #123, cross-referencing Halls-Moore's Q_HM14.2). Ch.6 also
produced a valuable, specific extension of this project's existing pre-registration discipline: risk-
management rules themselves (not just entry/exit signals) must be specified before backtesting, never added
retroactively (candidate #122). Candidate-refinement log now totals 123 items (AFML #1-62, MLAM #63-78,
Halls-Moore #79-115, Cheat Codes #116-123); none applied to RESEARCH_RULES.md.

## Algo Trading Cheat Codes Chapter 7 (Bull/Bear Regime Trading) — the book's largest, most relevant study

Over 200,000 backtests across 8 base strategies, 40 markets, 5 bar sizes, testing trend/momentum "bull/bear"
trade-direction filters and volatility/volume filters. Three findings stand out. **(1)** A specific,
practitioner-derived variant-budget architecture argument: prefer one base strategy plus a regime-conditional
filter over multiple independently-optimized regime-specific strategies, since the latter multiplies curve-
fitting exposure roughly in proportion to strategy count (candidate #124) — a concrete design-choice argument,
not just a general overfitting caution, directly consonant with AFML's own variant-budget discipline. **(2)**
The central refinement to Q_HM14.2 (see above): directional trend-alignment filters improved both profit and
drawdown together, distinguishing them from the drawdown-only benefit profile found in Ch.6's risk overlays
and Halls-Moore's HMM filter — adding a fourth, structurally distinct regime/filter candidate (#125) to this
project's research menu. **(3)** A third independent source (after AFML Ch.4's formal concurrency machinery
and Halls-Moore Ch.31's candidate #112) converges on the same underlying caution via entirely different means:
aggressive trade-filtering can manufacture attractive aggregate backtest metrics while destroying effective
sample size, demonstrated here through the author's own honest multi-metric robustness check (net profit vs.
drawdown vs. average-profit-per-trade vs. good/bad-outcome ratios all favoring different filters, with no
single clean winner) — logged as candidate #126, now a three-source-corroborated principle. Candidate-
refinement log now totals 126 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-115, Cheat Codes #116-126);
none applied to RESEARCH_RULES.md.

## Algo Trading Cheat Codes Chapter 8 (Exit Testing) — a decisive finding requiring an explicit scope caveat

The book's largest study (567,000 backtests) produced its most striking result: plain "stop and reverse"
(always in the market, no stop-loss at all, exit only via the next opposite signal) outperformed all 14 other
tested exit types — trailing stops, breakeven stops, parabolic/chandelier/yo-yo stops, dollar/ATR stops and
targets, technical-indicator exits — consistently across every market sector, bar size, and entry type,
reported by the author with genuine surprise rather than triumph. **This literal finding cannot be adopted by
this project**: it has no stop-loss at all, which is structurally incompatible with RESEARCH_RULES.md §0.1's
non-negotiable requirement that every trade have a market-structure-determined stop-loss used to compute a
bounded, 3%-of-equity-gated risk figure before entry — a framework with no stop cannot supply that number.
This is not a flaw in the book's finding (honestly reported, for a different context) but a scope mismatch
this project must apply explicitly, since the book's own text has no reason to flag it. Logged with the
caveat stated directly in the candidate itself (#127) to prevent future misapplication. The **separable,
transferable general lesson** — that added exit complexity consistently underperformed simpler alternatives,
and that even a simple stop+target combination underperformed either alone — remains fully compatible with
RESEARCH_RULES.md §0.13's simplicity-first discipline and can be applied *within* a mandatory-stop framework, e.g. by
preferring a single simple stop over a complex multi-component trailing/parabolic scheme once the required
stop-loss is in place. Breakeven stops (the closest performer to the non-adoptable baseline, and fully
compatible with a mandatory-stop framework) were logged as a candidate exit-enhancement (#128). Candidate-
refinement log now totals 128 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-115, Cheat Codes #116-128);
none applied to RESEARCH_RULES.md.

## Algo Trading Cheat Codes Chapter 9 (Reward To Risk Study) — a reusable methodology plus a further Convergence

Unlike Ch.8, this chapter's design assumes both a stop-loss and profit target are present (fully compatible
with RESEARCH_RULES.md §0.1's mandatory-stop framework). Its most valuable contribution is methodological: a
**random-entry-plus-fixed-exit-structure control** (~6.86 million backtests across 7 markets) that isolates an
exit/stop-target scheme's own statistical contribution from any entry signal's skill, including an explicit,
honest sanity check (confirming win rates matched pure-chance expectations before trusting the main results)
— logged as a standard Phase 5/7 methodology this project should adopt for any future MNQ mechanism (candidate
#129). The substantive finding — no universal optimal reward:risk ratio (5 of 7 markets best under 1:1, 2
best around 3-4:1) — is a further practitioner-level Convergence with this project's already-established
evidence-first, no-assumed-transfer philosophy, now with a large-sample empirical demonstration behind it
(candidate #130). One result (an 89.4% "chance of ending profitable" for a wide-stop/small-target ES
combination) was flagged with an explicit, project-supplied regime/drift-artifact caution not present in the
book's own text — a likely historical-bull-market artifact, not evidence of exploitable randomness, directly
relevant to how this project should treat any analogous high-win-rate finding on its own MNQ corpus (Q_CC9.2).
Candidate-refinement log now totals 130 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-115, Cheat Codes
#116-130); none applied to RESEARCH_RULES.md.

## Algo Trading Cheat Codes Chapter 10 + Full-Book Synthesis — Cheat Codes now COMPLETE

Ch.10 (Profitable Closes Study) is a second, independent application of Ch.9's random-entry-control
methodology to a different exit family (N profitable/unprofitable closes) — reinforces, rather than adds to,
candidates #129-130. Mostly unprofitable except crude oil (72.5% win-rate with a "let winners run" config),
flagged with the same project-supplied regime/drift-artifact caution applied to Ch.9's ES result. No new
candidates.

**A full-book synthesis has been written** in `PHASE1_CHEATCODES_NOTES.md`. Key points: this is the shortest,
most narrowly-scoped book in the corpus, and the first read entirely under rank-6 posture (RESEARCH_RULES.md §0.12) —
yet it delivered a higher density of directly actionable candidate ideas than expected, since its content is
built from large-scale empirical studies (hundreds of thousands to millions of backtests per chapter) rather
than textbook exposition, even though none meet this project's own validation standard (no purged CV, no
significance testing, no variant-budget treatment anywhere in the book). **The book's most important
methodological lesson**: Chapter 8's headline finding (a no-stop-loss approach beat every alternative) is
structurally incompatible with RESEARCH_RULES.md §0.1's mandatory bounded-risk-per-trade requirement — the first time
in Phase 1 a source's single most emphatic, best-evidenced finding required explicit disqualification rather
than mere skepticism, a concrete demonstration of why scope-verification against this project's own binding
constraints must be applied proactively to every finding, not just obviously-out-of-scope content. The book
also delivered one directly reusable technique regardless of its own rigor gaps: the random-entry-control
methodology (Ch.9-10), useful for isolating any future MNQ mechanism's entry-signal contribution from its
exit-structure contribution. This book contributed candidates **#116-130** (15 items); corpus-wide total now
**130** (AFML #1-62, MLAM #63-78, Halls-Moore #79-115, Cheat Codes #116-130); none applied to RESEARCH_RULES.md, per
the owner's standing cumulative-evaluation-only-at-end-of-Phase-1 instruction.

## Entry and Exit: Confessions of a Champion Trader (Kevin Davey) — begun, rank 6, catalog format

The fifth and final book, same rank-6 posture as Cheat Codes (same author). Structured entirely differently —
a catalog of 54 short entry/exit ideas (41 entries, 11 exits, 2 bonus), not large empirical studies — so notes
are proportionately more concise/catalog-style (see `PHASE1_ENTRYEXIT_NOTES.md` header for the full rationale).
The author's own stated preference for mechanism-transparent entries over blind ML pattern-mining is a direct,
independent convergence with RESEARCH_RULES.md §0.6's "name the loser" discipline, and the book's own refusal to hand
over complete strategies (citing post-publication strategy decay) independently restates the staleness gate
already logged repeatedly. Entries #1-7 produced three candidates worth tracking: day-of-week seasonality
(#131, a genuinely new idea-type for this project, though requiring particular staleness-gate scrutiny given
how well-studied calendar effects are); breakout timing conditioned on low (not high) trend strength (#132,
a distinctive counter-intuitive mechanism); and intraday time-of-day-conditional breakout signals (#133,
directly relevant given this project's own 1-minute-bar MNQ data). Candidate-refinement log now totals 133
items (AFML #1-62, MLAM #63-78, Halls-Moore #79-115, Cheat Codes #116-130, Entry and Exit #131-133); none
applied to RESEARCH_RULES.md.

Entries #8-23 added four more items. Most valuable: Entry #9's explicit, repeated caution against discovering
day-of-week effects via pure optimization (insisting on a stated causal mechanism first, citing a scheduled
economic report as a valid example) — the clearest, most direct restatement of RESEARCH_RULES.md §0.5/§0.6 found
anywhere in this book, directly sharpening candidate #131 (candidate #134). Entry #16 introduced a genuinely
new idea-type: an asymmetric, trade-outcome-conditional re-entry delay (short pause after a win, long pause
after a loss) — structurally distinct from, and worth testing against, Cheat Codes' already-tested fixed-delay
overlay (candidate #135). Entries #21-22 gave an explicit, specific design guideline: prefer symmetric long/
short entry logic by default, since asymmetric logic adds degrees of freedom and overfitting risk unless
justified by a stated structural market asymmetry (candidate #136). Entries #14-15 (calendar-segment breakouts)
logged at low confidence pending a stated mechanism (candidate #137). Candidate-refinement log now totals 137
items (AFML #1-62, MLAM #63-78, Halls-Moore #79-115, Cheat Codes #116-130, Entry and Exit #131-137); none
applied to RESEARCH_RULES.md.

Entries #24-41 (completing the 41-entry catalog) plus Exit #1 added four more items. Entry #31 gave a sharper
instrument-specificity illustration than any prior source: the identical pattern rule is profitable in
*opposite* directions in metals vs. energies, not merely "works in some markets, not others." Entry #37 gave
the book's most directly targeted MNQ-relevant hint — the author explicitly suggests the *reversed* version of
a momentum-confirmation entry "might work really well in stocks and stock indices" (candidate #138, logged at
above-average confidence given this specificity). Entry #40 modeled good research discipline via an honest,
unprompted disclosure that a specific instance of an idea decayed to breakeven in Bitcoin futures, while
still defending the general concept as worth testing elsewhere. Exit #1 gave a valuable mechanistic
clarification of "stop and reverse" (it is an always-active but *unbounded* exit, not a genuinely exit-less
strategy) that reinforces, rather than changes, the existing Cheat Codes Ch.8 scope-disqualification caveat
(candidate #127) — logged as a cross-reference note (#141), not a new finding. A minor internal inconsistency
was also noted: the book proposes both range expansion (Entry #8) and range contraction (Entry #41) as
favorable breakout preconditions in different entries, unreconciled (candidate #140). Candidate-refinement log
now totals 141 items (AFML #1-62, MLAM #63-78, Halls-Moore #79-115, Cheat Codes #116-130, Entry and Exit
#131-141); none applied to RESEARCH_RULES.md.

## Entry and Exit — Exits #2-11, Bonus Entries, Closing Material + Full-Book Synthesis: book COMPLETE, all five books now read

Exit #2 cross-referenced (not re-logged) the existing Cheat Codes Ch.8 scope caveat, while contributing a
genuinely reusable implementation technique: ATR-based stop/target sizing with an explicit floor and/or
ceiling (candidate #142). Exit #3 produced **Tension #5** (see disagreements log above) — a direct,
same-author contradiction with Cheat Codes Ch.8 on time-based exits, the clearest demonstration yet that no
source earns blanket trust even across its own body of work. Exit #6 gave a rare explicit probability-based
parameter justification, flagged with a caution against trusting i.i.d.-assuming round-number probability
claims without an actual serial-correlation check (candidate #143). Exit #7 gave a concrete, generalizable
backtest-live parity failure mode directly relevant to RESEARCH_RULES.md §0.10 (candidate #144). Bonus Entry #2
introduced a genuinely new risk-management idea (a rolling-drawdown strategy circuit breaker, candidate #145)
and the closing "Some Odds and Ends" section gave informative (not decisive) practitioner context for
RESEARCH_RULES.md §0.4's open execution-method question (candidate #146).

**A full-book synthesis has been written**, completing this book with candidates **#131-146** (16 items) plus
Tension #5. **This was the fifth and final book in Phase 1's approved reading order — all five books (AFML,
MLAM, Halls-Moore, Algo Trading Cheat Codes, Entry and Exit) are now fully read**, each with complete
chapter-by-chapter notes and a full-book synthesis. Corpus-wide candidate-refinement log stands at **146
items** (AFML #1-62, MLAM #63-78, Halls-Moore #79-115, Cheat Codes #116-130, Entry and Exit #131-146), plus 5
formal Tensions and numerous Convergences/structural-mismatches.

## Phase 1 COMPLETE — see PHASE1_SYNTHESIS.md

The comprehensive end-of-Phase-1 synthesis is written: `PHASE1_SYNTHESIS.md`. It gives each of the 5 Tensions
an explicit disposition (Tension #3 resolved directly per the source hierarchy; #1 and #5 carried forward as
bounded Phase 2/5 tests; #2 and #4 closed), triages all 146 candidates into disposition buckets (12 recommended
RESEARCH_RULES.md edits awaiting owner confirmation, ~15 Phase 2 tasks, ~20 Phase 3+ conditional methodology, ~70
Phase 4/5+ hypotheses, 2 rejected/scope-disqualified, ~15 speculative/deferred, ~15 pure Convergences requiring
no action), and sets Phase 2's priority order. This knowledge map remains the living detail record the
synthesis references; no candidate has been applied to RESEARCH_RULES.md directly from this file. **Phase 1 is closed.
Next: Phase 2.**

---

*Updated after each reading session. See `PHASE1_READING_PROGRESS.md` for chapter-level status and
`PHASE1_<BOOK>_NOTES.md` files for full per-chapter detail.*
