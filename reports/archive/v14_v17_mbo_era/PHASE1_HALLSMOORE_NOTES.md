# Phase 1 — Detailed Reading Notes: *Advanced Algorithmic Trading* (Halls-Moore, QuantStart)

Living document, updated chapter by chapter. Per RESEARCH_RULES.md §2/§0.12: read cover to cover, never skim;
do not copy the author, learn from him, then verify independently; distinguish established methodology
from opinion/practical advice; log disagreements rather than resolving them immediately; record
research opportunities without implementing them (Phase 1 is understanding, not construction).

This is the third book in the approved reading order (AFML → MLAM → **Halls-Moore** → Algo Trading Cheat
Codes → Entry and Exit), and the first at rank 5 of RESEARCH_RULES.md's source-authority hierarchy (§0.12: "trading
system engineering references... the standard for *how* to build and structure the system itself"),
distinct from AFML/MLAM's rank-4 (López de Prado-specific financial ML methodology). 517 pages, 32
chapters across 5 parts: I. Introduction; II. Bayesian Statistics (Ch.2-6); III. Time Series Analysis
(Ch.7-14); IV. Statistical Machine Learning (Ch.15-23); V. Quantitative Trading Techniques (Ch.24-32, built
around QSTrader, the author's own open-source backtesting engine).

**A structural note worth stating up front**: unlike AFML/MLAM, this book is substantially a *textbook*
covering broadly established statistical/ML methodology (Bayesian inference, ARIMA/GARCH, cointegration,
Kalman filters, HMMs, linear regression, decision trees, SVMs, clustering) rather than a research monograph
introducing new techniques. Per RESEARCH_RULES.md §0.12's authority hierarchy, established methodology chapters are
evaluated as background knowledge (rank 2/3 territory — sound statistical reasoning, proven quantitative
methodology) rather than requiring the same chapter-by-chapter scrutiny for *novel claims* that AFML/MLAM's
research-monograph content required. Part V's specific trading-strategy implementations are tied to
QSTrader, a specific (and, per the author's own admission, "alpha," pre-production) backtesting engine this
project does not use and has no plan to adopt (RESEARCH_RULES.md §2 already establishes this project has its own
engine). Given this, notes for Parts II-IV will be appropriately concise for well-established material,
expanding in depth only where a chapter's content is genuinely novel, directly actionable, or bears on an
open question already logged from AFML/MLAM (cointegration and Kalman filters are strong candidates, being
new topics relative to both prior books and directly relevant to mean-reversion/pairs-style research this
project has not yet explored). Part V will be read for its *strategy design and evaluation reasoning*
(entry/exit logic, risk framing, results interpretation) rather than its QSTrader-specific code.

---

## Chapter 1 — Introduction to Advanced Algorithmic Trading

### Core ideas

1. **The book's three pillars, explicitly justified**: Bayesian statistics (probability as a measure of
   belief, updated via Bayes' rule as data arrives — contrasted with the frequentist view of probability as
   a long-run trial frequency), time series analysis (centered on serial correlation — "how much of today's
   asset prices are correlated to previous days' prices" — as the foundation for momentum and mean-reversion
   strategies alike), and machine learning (supervised/unsupervised/reinforcement learning, with
   reinforcement learning explicitly scoped out as "outside the scope of the book"). Each is framed as
   augmenting, not replacing, the others.
2. **A stated, explicit distinction from "technical analysis"**: time series analysis is framed as bringing
   "the full power of statistical inference" (hypothesis testing, goodness-of-fit, model selection) where
   technical analysis offers only ad hoc indicators — directly consonant with RESEARCH_RULES.md's own skepticism of
   indicator-shaped, mechanism-free trading rules (§0.6 "name the loser").
3. **An explicit, self-aware scoping statement**: this book is "largely theoretical for the first three
   sections and then highly practical for the fourth" (QSTrader-based strategy implementations), and
   explicitly does *not* cover "how to build an institutional-grade infrastructure system" — the author
   directs readers wanting that material to his prior book, *Successful Algorithmic Trading*. This project
   should not expect Part V to substitute for its own engine design (already established, per RESEARCH_RULES.md §2).
4. **QSTrader is introduced as the book's own specific backtesting tool**: modular, with "first-class status
   given to risk management, position-sizing, portfolio construction and execution," and brokerage fees/
   bid-ask spread "turned on by default" — a stated design philosophy this project can note as a reasonable
   general backtesting-engine principle (realistic costs on by default, not opt-in) without needing to adopt
   the specific software itself. Explicitly flagged by the author as "alpha" stage, not production-ready —
   this project should treat any QSTrader-specific implementation detail in Part V as illustrative, not as a
   recommended dependency.

### How this relates to project objectives

- **No new research findings in this chapter** — purely scene-setting, consistent with AFML/MLAM's own
  opening chapters. The explicit "technical analysis vs. rigorous statistical inference" framing reinforces,
  without adding to, RESEARCH_RULES.md's own existing discipline.
- **A calibration point for how to read the rest of this book**: given the book's own stated structure
  (theory-heavy Parts II-IV, QSTrader-specific Part V), this project should extract *general, source-
  agnostic* lessons about model design, evaluation, and strategy-construction reasoning from Part V, while
  treating the underlying statistical machinery in Parts II-IV as a (likely already largely familiar, but
  worth verifying against) reference on established methodology.

### Comparison with previously read chapters

- **A different register from AFML/MLAM's opening chapters**: less focused on a specific research thesis
  (theory-over-backtesting) and more focused on practical scope-setting (what this book covers, what
  software is needed, how it differs from the author's prior book) — appropriate for a broader, more
  textbook-oriented work.
- **No tension or convergence yet identifiable** — too early in the book, consistent with AFML/MLAM's own
  Chapter 1s.

### Open questions / research opportunities

- **Q_HM1.1**: Which specific chapters in Parts II-IV (Bayesian statistics, time series, ML) will introduce
  genuinely new methodology relative to AFML/MLAM's own already-logged content, versus material this project
  should treat as background verification only? To be assessed chapter by chapter — cointegration (Ch.12)
  and Kalman filters (Ch.13) are flagged in advance as strong candidates for new, actionable content, being
  topics neither AFML nor MLAM covered.

## Part II — Bayesian Statistics (Chapters 2–6): Consolidated Analysis

Per the pacing decision stated in this document's header, Chapters 2–5 cover established Bayesian-inference
methodology (rank 2/3 territory per RESEARCH_RULES.md §0.12 — sound statistical reasoning / proven quantitative
methodology, not novel research claims) and are treated concisely as background verification. Chapter 6
(Bayesian Stochastic Volatility) is the part's one directly finance-actionable model and is treated in more
depth, consistent with the plan to expand only where content is genuinely new/actionable.

### Chapter 2 — Bayesian Statistics (fundamentals)

**Core ideas**: Bayes' rule derived directly from the definition of conditional probability
(P(A|B) = P(B|A)P(A)/P(B)); the frequentist-vs-Bayesian philosophical divide stated explicitly via two
worked examples (an unfair coin — frequentist: probability is the long-run frequency over repeated trials;
Bayesian: probability is a degree of belief, updated as data arrives — and a one-off event, "will a specific
UK political party win the next election?" — where a frequentist long-run-frequency interpretation is
awkward or meaningless, but a Bayesian degree-of-belief interpretation is natural); a full worked coin-flip
Beta-Binomial demonstration with Python code (`beta_binomial.py`) showing the posterior visibly sharpening
around the true parameter as more flips are observed.

**Assumptions / limitations**: none beyond the standard Bayesian-inference assumptions (a well-defined prior,
correctly specified likelihood). This is textbook exposition, not a novel claim requiring falsification.

**Relation to project objectives**: this is foundational vocabulary for every later Bayesian model in the
book (Ch.5's linear regression, Ch.6's stochastic volatility, and — per the book's own forward reference —
much of Parts III/IV). It also gives explicit philosophical grounding for a design choice already implicit
in AFML/MLAM's own treatment of probability-weighted outcomes (e.g., meta-labeling's predicted probabilities):
Bayesian updating is a principled way to revise a belief (e.g., "this mechanism has edge") as new out-of-
sample evidence arrives, which is directly consonant with RESEARCH_RULES.md §0.13's living-framework, evidence-updates-
conclusions philosophy — though RESEARCH_RULES.md's own update discipline is currently a qualitative "review evidence,
update the document," not a formal Bayesian posterior. This is a **reasonable hypothesis, not yet evidence**:
whether a formal Bayesian updating procedure for mechanism-confidence (as opposed to the current qualitative
review process) would improve this project's own research discipline is an open question, logged below.

**Comparison with previous chapters**: no AFML/MLAM overlap — neither book covered Bayes' rule from first
principles (AFML's meta-labeling uses probability outputs from an ML classifier, not a formal Bayesian
posterior update procedure). Complementary, not contradictory.

### Chapter 3 — Bayesian Inference of a Binomial Proportion

**Core ideas**: formalizes Ch.2's coin-flip example — assumptions stated explicitly (IID trials, a stationary
generating process, a strictly two-outcome/Bernoulli event space); the Bernoulli likelihood function; the Beta
distribution proven (via direct multiplication of a Beta prior with a Binomial likelihood) to be the conjugate
prior for a Binomial likelihood, so the posterior is again Beta with updated parameters
(α_post = α_prior + successes, β_post = β_prior + failures) — a closed-form update requiring no numerical
integration. Real-world application list given (engineering turbine-defect rates, social-science census
proportions, medical drug-trial efficacy, corporate audit error rates, data-science ad-click-through rates) to
motivate the general applicability of the binomial-proportion problem. A full worked numerical example: a
prior Beta(12,12) (chosen to encode a prior belief of μ=0.5 with std σ≈0.1), updated after N=50 new trials
observing z=10 successes, yielding posterior Beta(22,52) with posterior mean μ=0.297 and posterior std
σ=0.053 — demonstrating both the mean shifting toward the observed data and the variance shrinking as
evidence accumulates.

**Assumptions / limitations**: the entire chapter's validity rests on the stated IID/stationarity/binary-
outcome assumptions holding for whatever real-world process is being modeled — the author does not claim
these are automatically satisfied in finance, and flags conjugate-prior methods as a special case that only
works when a conjugate pair exists (motivating Ch.4's MCMC for the general case).

**Relation to project objectives**: the Beta-Binomial closed-form update is a directly reusable piece of
statistical machinery for any project question that reduces to "estimate a hit-rate/win-rate parameter and
its uncertainty from a finite, small sample of trades" — which is exactly the setting a $400-account,
selectivity-first strategy (RESEARCH_RULES.md §0.7 "selectivity is the real comparative advantage") is likely to face
in live/paper validation, where trade counts will be small and sample-size-honest uncertainty quantification
matters more than a single point-estimate win rate. This is a **candidate technique**, not yet evidence of
value — logged as a candidate refinement below.

**Comparison with previous chapters**: extends Ch.2's philosophy into a concrete, closed-form procedure.
No AFML/MLAM overlap on the conjugate-prior mechanics specifically, though AFML's own binary meta-labeling
framing (correct/incorrect trade outcome) is structurally the same Bernoulli setting this chapter formalizes
— a **convergence**, not previously stated in either book's own terms: AFML frames meta-labeling as a
supervised-learning classification problem, while this chapter frames the identical binary-outcome structure
as a Bayesian estimation problem. Both are valid views of the same underlying data-generating process; which
framing is more useful for a small-sample live-validation setting (Bayesian posterior over a hit rate, versus
a trained classifier's probability output) is an open, project-specific question.

### Chapter 4 — Markov Chain Monte Carlo

**Core ideas**: motivates MCMC via the curse of dimensionality and the intractable evidence integral P(D)
in Bayes' rule for any model without a conjugate prior (which is most realistic models beyond the simple
Beta-Binomial case); introduces the Metropolis algorithm's six-step recipe (start at an initial parameter
guess; propose a jump via a Normal distribution centered at the current position; compute the acceptance
ratio p = P(θ_new)/P(θ_current); accept the jump if p ≥ 1, otherwise accept with probability p via a uniform
random draw; repeat; discard an initial "burn-in" period) and the key mathematical insight that the
acceptance-ratio calculation, via Bayes' rule, causes the intractable P(D) evidence term to cancel out of the
ratio entirely — this is *why* MCMC works without ever computing the evidence integral. Introduces PyMC3 as
the book's Python probabilistic-programming library of choice, with the NUTS (No-U-Turn Sampler) mentioned
as a more efficient, self-tuning alternative to plain Metropolis, to be used starting in Ch.5.

**Assumptions / limitations**: Metropolis convergence relies on the chain being run long enough to mix
properly and on a reasonable proposal-distribution scale; the chapter is explicit that this is a simplified
introduction and that NUTS (used in practice for the rest of the book) is a materially more sophisticated
algorithm whose own derivation is out of scope.

**Relation to project objectives**: MCMC/PyMC3 is *infrastructure*, not a strategy — it is the mechanism
Ch.5 and Ch.6 use to fit their respective models. Its direct relevance to this project is conditional on
whether any validated mechanism (Phase 5+) actually benefits from a Bayesian parameter-uncertainty treatment
rather than a frequentist point estimate; this cannot be assessed until specific mechanisms are tested. No
independent RESEARCH_RULES.md-relevant finding from this chapter beyond the general availability of PyMC3 as a tool
if a future Bayesian model is judged worthwhile.

**Comparison with previous chapters**: no direct AFML/MLAM overlap — neither book relies on MCMC (AFML/MLAM's
methods are almost entirely frequentist/resampling-based: bootstrap, cross-validation, combinatorial purging).
This is a genuinely new *tool* relative to the corpus so far, though its *value* to this project remains
unproven until applied to an actual research question.

### Chapter 5 — Bayesian Linear Regression

**Core ideas**: recaps frequentist OLS (β̂ = (XᵀX)⁻¹Xᵀy as a single point estimate) before reformulating
regression in Bayesian terms (y ~ N(βᵀX, σ²I), with priors placed on β and σ rather than solving a fixed-form
normal equation) — stated benefits are (a) prior distributions let existing knowledge or constraints be
encoded directly into the model, and (b) the posterior yields a full uncertainty distribution over the
regression coefficients, not just a point estimate, enabling credible intervals on β itself. Introduces
Generalized Linear Models (GLMs) briefly as a broader class regression is a special case of. Demonstrates a
"simulate and fit" methodology: generate synthetic linear data with known true coefficients and Gaussian
noise (`simulate_linear_data`), then recover the posterior over those coefficients using PyMC3's `glm` module
with MAP (maximum a posteriori) optimization for initialization followed by NUTS sampling, and visually
confirm the recovered posterior credible region brackets the known true regression line.

**Assumptions / limitations**: this is a synthetic-data pedagogical exercise (known ground truth by
construction), not an empirical finance test — appropriate for teaching the Bayesian regression mechanics but
carrying no standalone evidentiary weight for any real market question.

**Relation to project objectives**: Bayesian linear regression's main practical advantage over OLS —
principled uncertainty quantification on coefficients from finite, possibly noisy samples — is potentially
relevant to any future project regression task (e.g., a factor-style OHLCV feature regression), but is not
differentiated from any specific already-logged AFML/MLAM technique; no unique, actionable finding beyond
"this is available as an alternative to OLS if a specific need for full posterior uncertainty over regression
coefficients, rather than a point estimate and a frequentist confidence interval, is identified."

**Comparison with previous chapters**: complements Ch.2-4's exposition; still no direct overlap or tension
with AFML/MLAM (neither book uses Bayesian regression specifically, though AFML's general emphasis on
reporting uncertainty rather than a single backtest number is philosophically consonant).

---

### Chapter 6 — Bayesian Stochastic Volatility Model

**Core ideas**: builds a full end-to-end Bayesian stochastic volatility model using the Ch.2-5 machinery,
directly motivated as a **risk-management "risk filter"** for trade signals — explicitly more useful to this
project than the prior four chapters' pedagogical examples, since it targets a real, actionable quantity
(time-varying volatility) rather than a synthetic-data teaching exercise. Key structural points:

- A stochastic volatility model pairs a generative process for time-varying volatility with a returns
  distribution whose variance is driven by that latent volatility — motivated by the well-known empirical
  fact of **volatility clustering** (heteroskedasticity), citing the 2008 financial crisis as an example.
  GARCH is explicitly named as another, later-covered (Part III) stochastic volatility approach.
- Briefly presents the continuous-time Heston model (a pair of SDEs, equations 6.1–6.2) as the "gold
  standard" reference point, noting its volatility process is mean-reverting — then explicitly chooses a
  **simpler, non-mean-reverting model** for the chapter's own implementation: latent log-volatility follows
  a **Gaussian Random Walk** (sᵢ ~ N(sᵢ₋₁, σ⁻²)), and log returns are modeled as a **Student's t-distribution**
  (log(yᵢ/yᵢ₋₁) ~ t(ν, 0, exp(−2sᵢ))) rather than Gaussian, explicitly to capture fat tails (kurtosis
  decreasing as ν increases, shown visually in Fig. 6.2).
- Full prior specification given (Eq. 6.5–6.8): σ ~ Exponential(50) (tight, reflecting confidence about the
  *scale* of volatility-of-volatility), ν ~ Exponential(0.1) (loose, reflecting genuine uncertainty about
  tail thickness), latent vol as the Gaussian random walk, returns as the Student's t conditional on latent
  vol. The differing exponential-rate choices (50 vs. 0.1) are explicitly justified as reflecting differing
  *prior* confidence in each parameter — a concrete, worked illustration of Ch.2's abstract "priors reflect
  existing belief" claim.
- Full PyMC3 implementation given end-to-end (download AMZN daily prices via `pandas_datareader`/Yahoo
  Finance 2006–2016, compute log returns, specify the model via `pm.Exponential`, `GaussianRandomWalk`, and
  `pm.StudentT` with `observed=log_returns`, fit via NUTS with `pm.sample(2000)` — noted to take 15–20 minutes
  on the author's desktop, an honest computational-cost disclosure). Produces two diagnostic outputs: a trace
  plot of the log σ/ν posteriors, and an overlay of many posterior volatility-path samples (semi-transparent,
  3% opacity, every 10th sample) against the actual absolute AMZN returns — visually showing the estimated
  volatility band widening precisely during known high-vol periods (this is qualitative/visual validation in
  the book, not a quantitative backtest).
- Explicitly stated end use case: "provides a mechanism for detecting periods of higher vol. This can
  automatically trigger a risk reduction in a systematic trading strategy, such as reducing leverage or even
  placing vetoes on trading signals" — i.e., a volatility-regime filter layered on top of (not replacing) an
  entry mechanism.

**Assumptions / limitations, stated candidly by the author or clearly implicit**:
- The non-mean-reverting Gaussian-random-walk choice for latent vol is an explicit simplification relative to
  Heston-style mean reversion — the author states this directly, trading model fidelity for implementation
  tractability. Whether mean-reversion in volatility matters enough to justify the added complexity for *this*
  project's purposes is untested here.
- Demonstrated only on AMZN **daily** equity data over a 10-year window — no demonstration at intraday/1-
  minute-bar frequency, and no demonstration on futures/MNQ specifically. The compute cost (15-20 min for
  2000 NUTS samples on one daily series) raises an open, practical question about tractability if applied
  per-bar or in any near-real-time capacity at 1-minute granularity — this is a legitimate scaling concern for
  this specific project, not addressed by the book.
- The model's own validation in the book is purely visual/qualitative (does the vol band look like it widens
  during vol clusters) — no quantitative out-of-sample test, no comparison against a simpler baseline (e.g.,
  a rolling realized-volatility estimate or GARCH), and certainly nothing resembling RESEARCH_RULES.md's own
  purged/embargoed CV or deflated-Sharpe validation standard. This is expected for a textbook example, but
  means the model's *practical value relative to a much simpler volatility estimator* is not established by
  this chapter and would need to be demonstrated independently before any adoption.

**Relation to project objectives**: this is the first genuinely **actionable-if-validated** technique
encountered in Halls-Moore so far, and maps directly onto a real, still-open Phase 5/6 research question this
project has not yet addressed in either AFML or MLAM terms: **should entry signals be filtered or vetoed by a
volatility-regime state, and if so, estimated how?** RESEARCH_RULES.md §0.6 (regime/condition discovery, Phase 6) and
the overall framework's emphasis on "when does a validated mechanism actually work" already anticipates this
kind of regime-conditioning question in general terms, but does not currently name a specific volatility-
regime-estimation technique. A Bayesian stochastic-volatility filter is one **candidate** answer among several
plausible ones (a much simpler realized-volatility rolling window, an EWMA vol estimate, or GARCH — the
latter explicitly flagged by the author himself as coming later in Part III) — and given the compute-cost and
model-complexity concerns above, this project's own §0.13 "prefer the simpler technique unless added
complexity earns its keep" discipline suggests the honest next step, once this reaches an actual research
phase, is to benchmark this Bayesian model **against** the simpler alternatives (rolling realized vol, EWMA,
GARCH) rather than assume the most complex tool is the most useful one. This is a **reasonable hypothesis**,
not yet evidence, and is logged as a candidate below — no implementation should occur during Phase 1 per
RESEARCH_RULES.md's own construction-forbidden-during-Phase-1 discipline.

**Comparison with previous chapters / other books**: this is the first explicit encounter in the entire
five-book corpus so far with a **named, general framework for volatility-regime estimation as a distinct
research object** (as opposed to AFML/MLAM's volatility usage, which is more incidental — e.g., AFML's
volatility-scaled triple-barrier labeling uses a rolling realized-vol estimate as an input to labeling, not as
a standalone regime-detection model to be estimated and validated in its own right). This is a **genuine new
topic relative to the corpus so far**, not a restatement of prior content — logged as such. No tension with
AFML/MLAM; complementary (AFML's own volatility-scaled barriers could, in principle, use a more sophisticated
vol estimate like this one, though again whether that swap is worth the complexity is untested).

This also **concludes Part II (Bayesian Statistics)** — per the book's own transitional text, "the material
provided here will be used heavily in subsequent chapters on Time Series Analysis and Machine Learning."

### Part II — Open questions / research opportunities (consolidated)

- **Q_HM2.1** (Ch.2): would formalizing this project's own qualitative "review evidence, update the
  framework" discipline (RESEARCH_RULES.md §0.13) as an explicit Bayesian updating procedure over mechanism-confidence
  add rigor, or would it be unnecessary formalism given the project's small number of tested mechanisms so
  far? Speculative, low priority.
- **Q_HM3.1** (Ch.3): does a Bayesian Beta-Binomial estimate of a strategy's win rate (with an honest,
  small-sample-appropriate credible interval) offer any practical advantage over a simple frequentist
  win-rate-plus-confidence-interval for this project's eventual live/paper validation phase (Phase 11), given
  that trade counts at a $400 account with a selectivity-first philosophy will likely be small? Candidate for
  Phase 11 methodology, not urgent now.
- **Q_HM6.1** (Ch.6, the most concrete open question from this part): if regime/volatility-conditioning proves
  valuable in Phase 6, which volatility-estimation technique should be used — this chapter's Bayesian
  stochastic-volatility model, a simpler rolling realized-volatility/EWMA estimate, or GARCH (Part III,
  not yet read)? Must be resolved empirically, via head-to-head comparison, not assumed; flagged for
  revisiting once Part III's GARCH chapter is read, so all three candidates can be compared on equal footing
  before any Phase 6 decision.
- **Q_HM6.2**: is 2000-sample NUTS fitting (15-20 min per fit on daily data, per the author's own disclosure)
  computationally tractable for anything resembling this project's actual data frequency (1-minute OHLCV,
  6 years, 72 files) or live-trading cadence? A real, concrete scaling concern this project must assess
  independently before treating this technique as viable at any granularity finer than the book's own daily-
  bar demonstration.

### Candidate refinement log — Part II additions (continuing the cumulative count from 78)

- **#79**: Consider a formal Bayesian updating procedure for mechanism-confidence as new out-of-sample
  evidence arrives (Ch.2), as a possible refinement to RESEARCH_RULES.md §0.13's currently qualitative review
  discipline. Speculative; not adopted without further justification.
- **#80**: Beta-Binomial closed-form posterior as a small-sample-honest win-rate estimator for live/paper
  validation (Ch.3), as an alternative/complement to a simple frequentist win rate. Candidate for Phase 11.
- **#81**: Bayesian stochastic volatility (Gaussian-random-walk latent vol + Student's-t returns, fit via
  PyMC3/NUTS) as one candidate volatility-regime filter for Phase 6 regime/condition discovery (Ch.6) — to be
  benchmarked against simpler alternatives (rolling realized vol, EWMA, GARCH) before any adoption, per
  RESEARCH_RULES.md §0.13's simplicity-first discipline. **Not adopted; a hypothesis to test, not a decision.**

As with all 78 prior candidates, none of these are applied to RESEARCH_RULES.md now — per the owner's standing
instruction, framework changes are evaluated once, cumulatively, at the end of Phase 1 across all five books.

## Part III — Time Series Analysis (Chapters 7–14): begun

Per the established pacing decision, this part covers largely well-established time-series methodology
(serial correlation, ARMA/ARIMA/GARCH, cointegration, state-space models). Notes remain concise for
foundational definitions and expand where genuinely new/actionable content appears (cointegration Ch.12,
Kalman filters Ch.13 flagged in advance; GARCH within Ch.9-11 flagged for resolving Q_HM6.1).

### Chapter 7 — Introduction to Time Series Analysis

**Core ideas**: pure roadmap/scene-setting for Part III. Defines a time series as a discrete-time stochastic
process (DTSP); names the three classic time-series features (trends — deterministic vs. stochastic;
seasonal variation; serial dependence/autocorrelation, with volatility clustering named as one instance).
States the chapter-by-chapter roadmap matching the table of contents (serial correlation → random walks/white
noise → ARMA → ARIMA/GARCH → cointegration → state-space models, the latter explicitly naming the Kalman
Filter and Hidden Markov Model as "two of the major uses of Bayesian analysis for time series in this book" —
confirming Q_HM1.1's advance flag that these are Bayesian-linked, not standalone, topics). **A notable
practical note**: the book switches to **R** for the time-series section, citing more mature statistical/
time-series libraries than Python had at the time of writing — flagged as an environment note only; this
project's own engine is Python-only per RESEARCH_RULES.md §0.11 and no language switch is implied or warranted (the
statistical *concepts* transfer regardless of implementation language; R-specific code in this part will be
read for the underlying method, not reproduced).

**Relation to project objectives**: no new finding — confirms the plan already made in this document's header
was well-calibrated (cointegration/Kalman filters correctly flagged as the deeper-treatment candidates).

### Chapter 8 — Serial Correlation

**Core ideas**: builds up, from first principles, the full vocabulary needed for autocorrelation: expectation,
variance, covariance, and (population/sample) correlation (Eq. 8.1–8.3) exactly as in any standard statistics
text — no new content here relative to standard methodology or to AFML/MLAM. Then extends these definitions
to time series specifically: **stationarity in the mean** (μ(t) = μ, a constant — explicitly noting the
subtlety that a time series's "true" expectation is defined across an ensemble of hypothetical realizations,
not a single observed history, which is why real analysis instead decomposes a series and assumes the
*residual* is mean-stationary) and **stationarity in the variance** (σ²(t) = σ², constant), leading to
**second-order stationarity** (autocorrelation between two observations depends only on their lag, not on
absolute time). From there, formally defines **autocovariance** (population Cₖ = E[(xₜ−μ)(xₜ₊ₖ−μ)]) and
**autocorrelation** (ρₖ = Cₖ/σ², with ρ₀ ≡ 1 by construction) and their sample estimators (Eq. 8.5–8.6), then
the **correlogram** (a plot of the sample ACF against lag k) — including the standard ±5%-significance dotted
bounds and the explicit, correctly-stated caveat that ~5% of lags are expected to exceed those bounds by
chance alone, and that correlated neighboring lags make isolated exceedances even less individually
meaningful. Worked correlogram examples: pure normal noise (no real structure), a fixed linear trend (ACF
decays near-linearly with lag — a diagnostic signature of trend), and a repeating period-10 sequence (sharp
peaks at lags 10/20, troughs at 5/15 — the classic seasonality signature).

**Assumptions/limitations**: entirely standard, well-established statistical machinery — no novel claim to
falsify. The chapter is explicit and honest about a real practical tension worth noting: financial series
(especially high-frequency ones) often violate strict/second-order stationarity, and the book states this
plainly as an open problem to be addressed by more sophisticated models introduced later, not solved here.

**Relation to project objectives**: this is **directly reusable, immediately actionable machinery** for this
project's own OHLCV research — the correlogram/ACF is the standard first diagnostic for any serial-dependence
hypothesis on MNQ bar data (e.g., testing whether 1-minute returns exhibit momentum or mean-reversion at
specific lags before proposing a mechanism), and the explicit multiple-comparisons caveat on correlogram
peaks (expect ~5% to exceed bounds by chance) is a concrete, chapter-level instance of the same discipline
RESEARCH_RULES.md §0.5/§0.7 already mandates project-wide (variant-budget/FWER awareness) — a **convergence**, not a
new principle, but a good concrete illustration worth citing when this project's own Phase 3 feature-testing
work needs to justify a correlogram-based screening step.

**Comparison with previous books**: no direct AFML/MLAM overlap on ACF/correlogram mechanics specifically
(AFML's own treatment of serial dependence is via specific applications — e.g., Ch.4's concurrency/effective-
sample-size machinery, or fractional differencing's memory-preservation framing in Ch.5 — rather than this
chapter's from-first-principles ACF/correlogram exposition). Complementary: AFML gives *why* serial dependence
matters for sample-weighting and memory; this chapter gives the *diagnostic tool* to actually detect and
visualize it. No tension.

### Chapter 9 — Random Walks and White Noise Models

**Core ideas**: introduces the general time-series modelling philosophy that will recur throughout Part III —
fit a model, examine whether its **residuals** resemble discrete white noise (i.i.d., zero mean, no serial
correlation), and iterate until they do; a well-fit model is one that has "explained away" the serial
correlation, leaving unstructured residual noise behind. Defines the **Backward Shift Operator** (Bxₜ = xₜ₋₁)
and **Difference Operator** (∇xₜ = xₜ − xₜ₋₁ = (1−B)xₜ) as unifying notation used throughout the rest of the
book's time-series models (directly useful for reading ARIMA's differencing step in the next chapters).
Formally defines **Discrete White Noise (DWN)**: i.i.d., mean zero, variance σ², no autocorrelation at any
nonzero lag — with **Gaussian White Noise** as the special case where the distribution is Normal. Then
develops the **Random Walk** model (xₜ = xₜ₋₁ + wₜ, wₜ ~ DWN) and derives its defining, important property:
a random walk is **non-stationary** — its mean stays zero but its **variance grows linearly with time**
(Cov(xₜ, xₜ₊ₖ) = tσ², Eq. 9.6), and its autocorrelation (Eq. 9.7) approaches 1 for short lags relative to a
long series — meaning random walks show spuriously high, slowly-decaying autocorrelation despite having, by
construction, zero genuine predictable structure. **The chapter's most directly usable practical result**:
the fitting/diagnostic procedure applied to real financial data — differencing MSFT's daily adjusted close and
examining the correlogram of the *differenced* series shows it closely resembling white noise (supporting a
random-walk-with-no-detectable-structure conclusion for MSFT daily closes), while the same procedure applied
to the S&P 500 index shows a **statistically notable negative autocorrelation at lag 1** plus some longer-lag
peaks — explicitly stated by the author as "unlikely to be due to random sampling variation" and used as the
motivating example for why a plain random walk is an insufficient model for some financial series, directly
setting up Chapter 10's AR/MA/ARMA models.

**Assumptions/limitations**: standard, well-established textbook material — the random walk / white noise
distinction is foundational and uncontroversial; no novel claim requiring falsification. The chapter is
explicit that fitting a model to *already-simulated* data (as its first pedagogical example) is a circular
sanity-check exercise, not real evidence — a good, explicitly-modeled instance of the same "know what your
test is actually testing" discipline RESEARCH_RULES.md demands generally.

**Relation to project objectives**: this is the chapter that most directly operationalizes the well-known
"is price a random walk" question this project must eventually confront for MNQ specifically. Two points are
worth flagging concretely: (1) the S&P 500 example's lag-1 negative autocorrelation in daily closes is a
famous, well-known effect (partly a bid-ask-bounce/microstructure artifact at daily-close resolution, partly
a documented short-horizon mean-reversion effect) — this is exactly the kind of **easily-interpreted, widely-
known pattern** RESEARCH_RULES.md §0.7's "staleness gate" warns against treating as a fresh discovery; if MNQ's own
1-minute or daily bars show a similar lag-1 effect, it must be treated with the same suspicion (well-known,
likely priced/arbitraged, or a data-construction artifact) rather than celebrated. (2) The random walk's
variance-grows-with-time property (Eq. 9.6) is a direct, quantitative reason *why* naive trend-extrapolation
from short lookback windows is dangerous — a useful, precise mathematical grounding for RESEARCH_RULES.md §0.7's
"right-but-early risk" and general skepticism of untested trend-following assumptions, though it does not by
itself prove or disprove that MNQ exhibits genuine trend versus pure random-walk behavior at any particular
frequency (that remains an open, empirical Phase 3 question, not something this chapter answers).

**Comparison with previous books**: no direct AFML/MLAM overlap (neither book develops the random-walk/white-
noise/BSO/difference-operator formalism explicitly, though AFML Ch.5's fractional differencing is a direct,
more sophisticated generalization of this chapter's plain-integer difference operator ∇ — worth noting as a
forward-pointing connection: AFML's stationarity-vs-memory tradeoff is precisely the tension this chapter's
simple ∇ operator resolves crudely, at the cost of full memory loss, that AFML's fractional d generalizes).
No tension — complementary, and this chapter usefully fills in the more elementary/foundational layer AFML
assumed as background.

### Part III (in progress) — Open questions / research opportunities

- **Q_HM9.1**: Does MNQ (1-minute bars, and/or daily aggregates) exhibit a statistically notable lag-1 (or
  other short-lag) autocorrelation analogous to the S&P 500 daily-close example in Ch.9? If so, is it better
  explained as a genuine, structural, tradeable effect or as a known microstructure/data-construction artifact
  (e.g., bid-ask bounce, or an OHLCV-schema artifact per RESEARCH_RULES.md §0.3's own flagged bar-timestamp-convention
  audit)? Must be tested empirically in Phase 2/3, and treated with staleness-gate suspicion (RESEARCH_RULES.md §0.7)
  given how well-known this general class of effect is, not treated as a novel finding if found.
- **Q_HM9.2**: Given the random walk's variance-grows-linearly-with-time property, what is the practical
  lookback-window implication for any future MNQ trend-following mechanism's expected reliability decay as
  the projection horizon lengthens? Conceptual/framing question, not yet a concrete test.

### Candidate refinement log — Part III additions so far (continuing from 81)

- **#82**: Use the correlogram/ACF as a standard first-pass diagnostic tool in Phase 3 OHLCV feature work for
  any serial-dependence hypothesis (momentum/mean-reversion at specific lags), with the multiple-comparisons
  caveat (~5% of lags exceed bounds by chance) applied explicitly. Source: Ch.8. Low-cost, high-value,
  directly actionable — stronger candidate than most prior entries in this log.
- **#83**: Treat any MNQ finding resembling the classic daily-close lag-1 negative-autocorrelation effect
  (Ch.9's S&P 500 example) as a staleness-gate case requiring extra scrutiny (known effect, likely priced or a
  data artifact) before treating it as a discovery. Source: Ch.9, applying RESEARCH_RULES.md §0.7 directly.

As with all prior candidates, none are applied to RESEARCH_RULES.md now — evaluated cumulatively at end of Phase 1.

### Chapter 10 — Autoregressive Moving Average (ARMA) Models

**Core ideas**: introduces, in sequence, three linear time-series models of increasing generality — AR(p),
MA(q), and their combination ARMA(p,q) — plus two new model-selection tools (AIC, recapped from earlier
mention, and the more heavily-penalizing **Bayesian Information Criterion**, BIC = −2log(L) + k·log(n)) and
a formal goodness-of-fit hypothesis test (the **Ljung-Box test**, testing joint randomness of a *group* of
lags rather than one lag at a time, via a χ² test statistic on cumulative squared autocorrelations). States
upfront, and repeats at the chapter's end, an important **scope limitation stated by the author himself**:
none of AR/MA/ARMA are conditionally heteroskedastic — they cannot capture volatility clustering — motivating
ARCH/GARCH in the next chapter.

- **AR(p)**: xₜ = Σαᵢxₜ₋ᵢ + wₜ — a direct linear extension of the random walk (a random walk is exactly
  AR(1) with α₁=1). Stationarity is **not automatic** and depends on the roots of the model's characteristic
  equation (all roots' absolute values must exceed 1) — three worked examples show a unit-root (non-stationary,
  the random-walk case), a stationary AR(1), and a non-stationary AR(2) despite non-unity coefficients. Second-
  order properties (mean zero; autocovariance/autocorrelation given by the recursive **Yule-Walker equations**)
  require knowing the αᵢ in advance to compute. Simulation-and-refit exercises (AR(1) with α=0.6 and α=−0.6,
  AR(2)) all successfully recover parameters within confidence intervals — as expected, since the data was
  generated from the same model being fit.
- **Applied to real data**: AR(p) fit to AMZN's differenced log returns finds an AR(2) whose α₁'s 95% CI
  *contains* zero (undermining confidence in a true AR(2) structure) while α₂'s does not — an honest, mixed
  result. Applied to the S&P 500, the fitted model balloons to **AR(22)** (22 nonzero parameters) — explicitly
  interpreted by the author not as evidence of genuine 22-lag structure but as a symptom that a purely linear,
  homoskedastic model is straining to explain volatility-clustering/long-memory effects it fundamentally
  cannot represent.
- **MA(q)**: xₜ = wₜ + Σβᵢwₜ₋ᵢ — a linear combination of *past white-noise shocks* rather than past levels,
  intuitively suited to modeling discrete "shock" events (the chapter's example: the BP Deepwater Horizon
  spill) rather than momentum/mean-reversion. A clean, sharp theoretical property: MA(q)'s ACF is exactly zero
  beyond lag q by construction — makes correlogram-based order identification straightforward in principle.
  Simulation-and-refit for MA(1) (both signs) and MA(3) all recover parameters well. Applied to AMZN and the
  S&P 500, MA(1)/(2)/(3) all leave statistically significant residual autocorrelation at longer lags — the
  same conclusion as AR(p): **inadequate alone**, for the same underlying reason (no heteroskedasticity
  component).
- **ARMA(p,q)**: combines both, xₜ = Σαᵢxₜ₋ᵢ + wₜ + Σβᵢwₜ₋ᵢ, explicitly framed as capturing *both* momentum/
  mean-reversion (via the AR component) and shock-response (via the MA component) in one parsimonious model —
  noted to often need fewer total parameters than a pure AR or MA model of comparable explanatory power. A
  concrete simulate-and-refit example that is **methodologically important for this project**: an ARMA(2,2)
  simulation's *moving-average* coefficient confidence intervals **failed to contain the true simulating
  parameters**, despite the data being generated from exactly that model — the author's own explicit lesson:
  "this outlines the danger of attempting to fit models to data, even when we know the true parameter values."
  This is a clean, concrete illustration of estimation risk that exists even in the best-case (correctly-
  specified-model, known-ground-truth) scenario — directly reinforcing RESEARCH_RULES.md's own general skepticism of
  point estimates without honest uncertainty quantification. The chapter's order-selection procedure (grid
  search over p,q∈{0..4}, minimize AIC, confirm with a Ljung-Box test on residuals) **successfully recovers**
  the true order on a simulated ARMA(3,2) series, but the identical procedure applied to the S&P 500 selects
  ARMA(3,3) and then **fails its own Ljung-Box residual test** (p=0.011 < 0.05) — an honest, explicitly
  reported negative result: even the more general, better-specified ARMA model is *not* an adequate fit for
  the S&P 500's daily log returns, for the same already-anticipated reason (unmodeled conditional
  heteroskedasticity).

**Assumptions/limitations**: entirely standard, well-established linear time-series methodology (no novel
research claim). The chapter is unusually candid, by its own design, about **negative results being expected
and instructive**, not swept under the rug — every real-financial-data fit in the chapter (AR on AMZN/S&P500,
MA on AMZN/S&P500, ARMA on S&P500) is reported as an inadequate fit, with the explicit, repeated diagnosis
that linear/homoskedastic models cannot capture volatility clustering, motivating the next chapter rather than
forcing a flattering conclusion. This intellectual honesty (report the failure, explain why, and let it
motivate the next step, rather than searching for a parameterization that "works") is directly consonant with
RESEARCH_RULES.md's own core discipline ("a failed hypothesis is a valuable research result... do not continue
searching for a positive result if evidence indicates a research direction is exhausted") — a **convergence**,
worth noting explicitly since it's this book's clearest demonstration yet of practicing that discipline itself
rather than just describing a statistical technique.

**Relation to project objectives**: AIC/BIC and the Ljung-Box test are **directly reusable, low-cost Phase 3
tools** for any future OHLCV time-series model-fitting task (order selection, residual-adequacy testing) —
candidate refinement logged below. The ARMA(2,2) confidence-interval failure example is a concrete, quotable
illustration to cite whenever this project reports a fitted model's parameters: point estimates from even a
correctly-specified linear model can miss the true parameter, reinforcing the project's own requirement to
report uncertainty, not just point estimates. The chapter's own negative results (AR/MA/ARMA all fail to
adequately fit real equity-index return series once volatility clustering is present) are a useful **prior**
for calibrating expectations before Phase 3 tries anything analogous on MNQ 1-minute bars — not a MNQ-specific
finding (this is AMZN/S&P500 daily data), but a reasonable, literature-grounded expectation that a purely
linear model will likely also leave heteroskedasticity unexplained in MNQ returns, to be verified rather than
assumed.

**Comparison with previous books**: no direct AFML/MLAM overlap on AR/MA/ARMA mechanics specifically (neither
book develops classical linear time-series models — AFML's own approach to serial structure is via labeling/
sample-weighting/fractional-differencing machinery, not ARMA-style forecasting models). Complementary
background, not previously covered. No tension.

### Candidate refinement log — Chapter 10 addition (continuing from 83)

- **#84**: Use AIC/BIC for order selection and the Ljung-Box test for residual-adequacy checking as standard,
  low-cost Phase 3 tools whenever a linear time-series model (AR/MA/ARMA or later ARIMA) is fit to MNQ data.
  Source: Ch.10.

### Chapter 11 — ARIMA and GARCH Models

**Core ideas**: extends Ch.10's ARMA into two directions — the **Integrated** component (ARIMA, handling
stochastic-trend non-stationarity) and **conditional heteroskedasticity** (ARCH/GARCH, handling volatility
clustering) — the latter being the chapter's most important content for this project, since it is the head-
to-head competitor this project already flagged (Q_HM6.1) against Ch.6's Bayesian stochastic-volatility model.

- **ARIMA(p,d,q)**: formalizes what Ch.9's plain difference operator ∇ did informally — a series is
  **integrated of order d**, I(d), if differencing it d times yields discrete white noise; ARIMA(p,d,q) is
  simply "difference d times, then fit ARMA(p,q) to what remains." A random walk is exactly I(1). Simulated
  ARIMA(1,1,1) recovery works cleanly (parameters within CI, white-noise residuals, Ljung-Box passes). Applied
  to real data (AMZN, S&P 500, both from 2013 onward), grid-search order selection plus Ljung-Box **both pass**
  this time — in sharp, explicitly flagged contrast to Ch.10's failed ARMA(3,3) fit on the *full-history*
  S&P 500. **The chapter's own explanation for this discrepancy is the single most important methodological
  point in the chapter**: the 2013-onward data window *excludes* the 2007–2008 volatility-clustering period,
  making the series "seem more stationary than it has been in the past" — the author explicitly names this
  "regime detection" as "one of the harder tasks to achieve" in quant finance. This is a **direct, concrete,
  worked illustration of a look-ahead/regime-selection risk this project must guard against**: a model that
  appears to pass validation only because the evaluation window happens to avoid a high-volatility regime is
  not actually validated against that regime, and would fail in it — a specific, mechanism-level instance of
  RESEARCH_RULES.md §0.7's survivorship/regime-robustness concerns and directly relevant to how this project's own
  provisional 2020-2023/2024/2025 corpus split (RESEARCH_RULES.md §0.8) must be interpreted: since the 2020-2025
  corpus deliberately spans multiple regimes (COVID crash, 2021 trend, 2022 bear, 2023-2024 recovery), this
  project's own design already avoids the specific trap this chapter demonstrates — but the demonstration
  itself is a strong, concrete argument for why RESEARCH_RULES.md's own regime-by-regime reporting requirement (§0.8:
  "report performance by regime, not only in aggregate") is not just good practice but a proven-necessary
  defense against exactly this failure mode.
- **ARCH(p)**: models the *variance itself* as an autoregressive process: σₜ² = α₀ + Σαᵢεₜ₋ᵢ² — the chapter
  gives a clean derivation showing Var(εₜ) follows an AR(1) recursion in the ARCH(1) case, motivating the
  "variance of an ARCH(1) process follows an AR(1) process" framing. Diagnostic procedure: **the correlogram
  of *squared* residuals**, not raw residuals, is the tool for detecting whether ARCH is needed — a subtle but
  important and directly reusable point (raw-residual whiteness does not rule out heteroskedasticity; squared-
  residual serial correlation is the actual diagnostic signature).
- **GARCH(p,q)**: extends ARCH by adding a "moving-average" term on past variances themselves (σₜ² =
  α₀ + Σαᵢεₜ₋ᵢ² + Σβⱼσₜ₋ⱼ², with the stability condition α₁+β₁<1 for the simplest GARCH(1,1) case) — explicitly
  framed as "the ARMA equivalent of ARCH." Simulated GARCH(1,1) recovery (via R's `tseries::garch`) correctly
  brackets all three true parameters in their 97.5% CIs. Applied to real data (FTSE 100, full history including
  2008/2011/2015 volatility spikes): an ARIMA(4,0,4) fit alone leaves clear serial correlation in the *squared*
  residuals (heteroskedasticity confirmed present), while adding GARCH on top produces squared-residual
  correlograms that finally resemble white noise — i.e., **ARIMA+GARCH together, not ARIMA alone, is needed
  to fully explain the FTSE's serial correlation structure**, closing the loop the chapter opened.

**Assumptions/limitations**: standard, well-established methodology (ARIMA/ARCH/GARCH are decades-old, widely
used). The regime-selection pitfall described above is the chapter's own explicit, self-critical observation,
not a limitation the author glosses over — a good-faith demonstration precisely of the kind of honesty
RESEARCH_RULES.md §6 (communication standards) demands.

**Relation to project objectives — this chapter is the key input for resolving Q_HM6.1**: GARCH is now fully
read and can be compared against Ch.6's Bayesian stochastic-volatility model on the dimensions that matter for
this project's own eventual choice:
  - **Complexity/compute cost**: GARCH fitting (via `tseries::garch`, essentially instantaneous per the
    chapter's own presentation) is dramatically cheaper than the Bayesian model's 15-20 minute NUTS fit for
    2000 samples (Ch.6) — a large, concrete point in GARCH's favor for anything resembling this project's
    actual scale (72 months of 1-minute OHLCV) or live-trading cadence, directly addressing Q_HM6.2's scaling
    concern.
  - **Output richness**: the Bayesian model provides a full posterior distribution over volatility at each
    time point (credible intervals, not just a point estimate) — a real, stated advantage GARCH's point
    estimate does not natively provide, though GARCH does have well-established methods for producing
    forecast confidence bands (not covered in depth in this chapter).
  - **Maturity/track record**: GARCH is the far more standard, battle-tested industry tool for volatility
    modeling in quant finance (the chapter's own framing: "GARCH is particularly well known in quant
    finance"), consonant with RESEARCH_RULES.md §0.7's staleness-gate logic in reverse — a well-known, well-validated
    technique is a *lower-risk starting point* for regime/volatility filtering than a comparatively more
    exotic Bayesian model, precisely because its properties and failure modes are well understood.
  - **This project's own §0.13 simplicity-first discipline** now has a concrete basis for a **provisional
    recommendation, not yet a decision**: GARCH should very likely be the *first* volatility-regime-filter
    candidate benchmarked in a future Phase 6, given its dramatically lower compute cost and greater maturity;
    the Bayesian stochastic-volatility model (Ch.6) remains a candidate but only for a comparison stage, and
    only if GARCH's point-estimate limitation actually proves to be a binding constraint in practice (e.g., if
    a specific downstream use of the volatility estimate genuinely requires a full posterior). This is a
    **reasonable hypothesis grounded in a completed literature comparison, not empirical MNQ evidence** — it
    must still be tested on MNQ data before being treated as a finding. Q_HM6.1 is now **substantially
    narrowed but not fully resolved**: the qualitative tradeoffs are now clear; the empirical head-to-head on
    MNQ's own 1-minute return series remains the outstanding Phase 6 task.
  - The **squared-residuals-as-diagnostic** technique (detecting ARCH effects) is a second, smaller,
    immediately reusable Phase 3 tool: a cheap, standard check for whether any candidate MNQ feature or
    residual series exhibits volatility clustering, independent of whether GARCH itself is ever adopted.

**Comparison with previous books**: no direct AFML/MLAM overlap (neither book covers ARCH/GARCH by name,
though AFML's own entropy/microstructure features and MLAM's use of volatility scaling in triple-barrier
labeling both implicitly assume *some* volatility estimate exists — this chapter now supplies two concrete,
well-specified candidate estimators, GARCH and Ch.6's Bayesian model, where before the corpus only assumed
"a rolling realized-vol estimate" implicitly). No tension. The regime-selection pitfall (fitting only to a
low-volatility sub-window) is a genuinely new, concrete illustration not previously encountered in AFML/MLAM's
own treatment of regime/structural-break risk (AFML Ch.17's CUSUM/SADF tests detect structural breaks
statistically; this chapter shows a complementary, more basic failure mode — simply choosing a convenient
evaluation window — that CUSUM/SADF-style tests would help detect if applied to the *selection* of that
window itself). Logged as a new candidate refinement.

### Open questions — Chapter 11 update

- **Q_HM6.1 update**: narrowed from "which of three candidates wins" to a concrete, literature-grounded
  provisional recommendation (GARCH first, due to compute cost and maturity; Bayesian stochastic vol as a
  secondary comparison only if a full posterior is genuinely needed) — still requires empirical validation on
  MNQ's own return series before being treated as a decision, per RESEARCH_RULES.md §0.13.
- **Q_HM6.2 (Ch.6) is now substantially resolved in GARCH's favor on compute grounds**: GARCH fitting is
  effectively instantaneous per this chapter's presentation, versus the Bayesian model's 15-20 minute NUTS fit
  — a strong practical argument that GARCH, not the Bayesian model, is the tractable default at this
  project's actual data scale, pending empirical confirmation.

### Candidate refinement log — Chapter 11 additions (continuing from 84)

- **#85**: When validating any time-series model against a historical window, explicitly check whether the
  evaluation window happens to exclude a known high-volatility/regime-change period (as ARIMA-alone
  spuriously "passed" on post-2013 S&P 500 data only because 2007-2008 was excluded) — a concrete argument
  for RESEARCH_RULES.md §0.8's regime-by-regime reporting requirement being necessary, not just good practice.
  Source: Ch.11.
- **#86**: Use the correlogram of *squared* residuals (not just raw residuals) as a standard, low-cost Phase 3
  diagnostic for volatility clustering/conditional heteroskedasticity in any candidate MNQ feature or model
  residual series. Source: Ch.11.
- **#87**: Provisional candidate ranking for a future Phase 6 volatility-regime filter: benchmark GARCH first
  (lower compute cost, greater maturity/track record) before the Bayesian stochastic-volatility model from
  Ch.6 (which offers a full posterior but at much higher compute cost) — a literature-grounded hypothesis, not
  yet empirically tested on MNQ. Source: Ch.6 + Ch.11 comparison.

### Chapter 12 — Cointegrated Time Series

Per the pacing plan, this chapter was flagged well in advance (Q_HM1.1) as a strong candidate for genuinely
new content, since neither AFML nor MLAM covers cointegration. Given deeper treatment accordingly.

**Core ideas**: motivates cointegration via the classic mean-reverting "pairs trade" (the chapter's own
example: long McDonald's / short Burger King, on the theory that shared demand/supply factors keep their
long-run prices in equilibrium, with short-term dislocations being the tradeable signal). Formalizes this:
two non-stationary series {xₜ}, {yₜ} are **cointegrated** if some linear combination axₜ+byₜ is stationary —
i.e., even though each series individually wanders like a random walk, a specific weighted combination of them
does not, and mean-reverts around a fixed level. This is presented as fundamentally different from (and a
generalization beyond) simple correlation: two series can be highly correlated in returns without being
cointegrated in levels, and vice versa — cointegration is specifically about a stationary long-run
*relationship* between non-stationary series.

**Testing machinery covered, in order of sophistication**:
1. **Unit root tests** (ADF, Phillips-Perron, Phillips-Ouliaris) — all test the same underlying question
   (does a series have a unit root, i.e., is it non-stationary) via different assumptions (ADF assumes an
   AR(p) approximation; Phillips-Perron uses non-parametric kernel smoothing to handle unspecified
   autocorrelation/heteroskedasticity without that assumption; Phillips-Ouliaris specifically targets
   cointegration residuals, using its own reference distribution rather than the Dickey-Fuller distribution).
   **An explicit, important caveat given by the author**: ADF and Phillips-Perron are asymptotically
   equivalent but "can produce very different answers in finite samples," and unit root tests generally
   struggle to distinguish a highly persistent *stationary* process from a genuinely non-stationary one —
   with an explicit warning that this is "especially problematic when the underlying relationship being
   modelled... naturally breaks down due to regime change or other structural changes" — a second, independent
   instance (after Ch.11's regime-selection pitfall) of this book's recurring, honest theme that
   apparent-stationarity findings can be regime-dependent artifacts, not robust structural facts.
2. **CADF (Cointegrated Augmented Dickey-Fuller / Engle-Granger procedure)**: run an OLS linear regression
   between the two series to estimate the hedge ratio (β), then run ADF on the regression *residuals* to test
   for stationarity. A genuinely subtle, well-explained gotcha: **OLS regression is not symmetric** — which
   series is treated as dependent vs. independent changes the estimated β and the resulting residual series,
   so the chapter's practical fix is to **run the regression both ways and pick whichever gives the more
   negative (more significant) ADF test statistic**, since the "correct" causal direction isn't given a
   priori. Demonstrated on simulated data (recovers the true relationship cleanly, as expected) and on two
   real pairs: EWA/EWC (Australian/Canadian equity ETFs, replicating Ernie Chan's well-known example, both
   directions significant at 5%, EWC-as-independent chosen as slightly stronger) and RDS-A/RDS-B (two share
   classes of the same underlying company — a much "tighter," more mechanically-guaranteed cointegration than
   two distinct-but-related companies, since they track one literal equity).
3. **Johansen test**: generalizes CADF to **three or more series simultaneously**, built on Vector
   Autoregressive (VAR) models and a Vector Error Correction Model (VECM) formulation, using eigenvalue
   decomposition of the VECM's coefficient matrix to sequentially test rank r=0, r≤1, ... — the largest
   eigenvalue's eigenvector directly gives the stationary linear combination's coefficients, avoiding CADF's
   two-step (regress-then-test) asymmetry problem, at the cost of *less statistical power* than CADF (the
   chapter explicitly notes cases where Johansen fails to reject "no cointegration" despite CADF suggesting
   otherwise). Demonstrated on simulated 3-series data (clean recovery) and two real triples: EWA/EWC/IGE
   (replicating Ernie Chan's published work, but with a **notable, explicitly-flagged discrepancy** — the
   R `urca` package's `ca.jo` requires K≥2 lags while Chan's MATLAB `jplv7` allowed K=1, producing different
   critical values and a different conclusion at the 5% level despite testing identical data — the author's own
   explicit lesson: "we need to be extremely careful when evaluating results of statistical tests, especially
   between differing implementations") and SPY/IVV/VOO (three S&P-500-tracking ETFs over only one year of
   data, where the author explicitly flags the sample as too short — "approximately 250 trading days... unlikely
   to provide a true representation of the underlying relationships" — a second explicit honesty flag in the
   same section, this time about sample-size sufficiency rather than software-implementation sensitivity).

**Assumptions/limitations**: well-established, decades-old econometric methodology (Engle-Granger and
Johansen are both foundational, Nobel-cited techniques) — no novel research claim to falsify. The chapter is
unusually rich in **self-critical caveats stated by the author himself**, more so than most chapters so far:
(1) regime-dependence of unit-root-test conclusions, (2) OLS regression-direction asymmetry, (3) implementation
sensitivity between statistical packages (R vs. MATLAB) producing different conclusions on identical data,
(4) sample-size sufficiency for reliable inference. All four are directly reusable, general-purpose statistical
cautions for this project's own Phase 3+ work, independent of whether cointegration itself is ever adopted.

**Relation to project objectives — the central, unresolved question is scope applicability**: cointegration's
canonical use case (pairs/basket trading across two-or-more *distinct* correlated instruments) sits in
apparent tension with RESEARCH_RULES.md §1's framing of the mission as developing a framework "for MNQ" — a
single-instrument objective. This is analyzed here rather than resolved, since it is genuinely more nuanced
than the "structural mismatch" pattern already established for AFML/MLAM's multi-asset chapters (portfolio
optimization, HRP, NCO, denoising) — those techniques had *no* plausible single-instrument reinterpretation.
Cointegration has at least two candidate single-instrument-adjacent applications worth naming as open
questions rather than dismissing outright:
  - **MNQ's own futures term structure (calendar spreads between contract months)**: a spread between the
    front-month and next-month MNQ contract is, in principle, a two-series relationship of the same underlying
    index that could be tested for cointegration/mean-reversion using exactly this chapter's CADF machinery —
    this would remain "MNQ" in the sense that both legs are MNQ contracts, arguably satisfying RESEARCH_RULES.md §1's
    scope, and is a genuinely novel, not-yet-considered idea for this project.
  - **A close, tightly-correlated cross-instrument relationship (e.g., MNQ vs. its full-size counterpart NQ,
    or MNQ vs. ES)**: NQ and MNQ track the *identical* index (Nasdaq-100) at different contract multipliers,
    which would likely produce an extremely tight, almost mechanically-guaranteed cointegrating relationship
    (closer to the RDS-A/RDS-B same-company example than the EWA/EWC different-but-related-economies example)
    — but this requires holding a position in an instrument *other than* MNQ, which is a more direct tension
    with RESEARCH_RULES.md §1's single-instrument framing, and separately, NQ's substantially larger contract
    size/margin requirement is likely incompatible with this project's $400 capital constraint (RESEARCH_RULES.md
    §0.1) even before considering the scope question — a probable second, independent disqualifier for this
    specific candidate.
  Neither of these is being proposed as validated or even preliminarily favored — both are **speculative,
  reasonable hypotheses** requiring an explicit owner decision on whether either falls within "a framework for
  MNQ" before any research time is spent, since this is a scope question RESEARCH_RULES.md itself doesn't unambiguously
  resolve. This is flagged as an open question for the owner/next session, not decided unilaterally here, per
  RESEARCH_RULES.md §5.7's guidance to ask when "major architectural" or scope-affecting questions are genuinely
  unclear.

  Separately, the four self-critical statistical cautions above (regime-dependence, regression-direction
  asymmetry, cross-implementation sensitivity, sample-size sufficiency) are valuable **regardless of how the
  scope question resolves**, and are logged as general-purpose candidate refinements.

**Comparison with previous books**: genuinely new topic relative to the entire corpus so far — neither AFML
nor MLAM covers cointegration, unit-root tests, or the Engle-Granger/Johansen procedures at all. No tension;
this fills a real, previously-unaddressed gap in the corpus's statistical toolkit. Worth noting a structural
parallel to MLAM's own "structural mismatch" category (Ch.2 denoising, Ch.7 NCO — well-evidenced multi-asset
techniques inapplicable to single-instrument scope): cointegration is the *first* technique in the corpus where
the multi-instrument-vs-single-instrument boundary is genuinely ambiguous rather than clear-cut, because of the
calendar-spread possibility — worth tracking as a distinct case, not just filed under the existing pattern.

### Open questions / research opportunities — Chapter 12

- **Q_HM12.1 — RESOLVED by owner (2026-08-02)**: the framework stays centered on **outright MNQ trading
  only**. No multi-instrument pairs trading or portfolio-style cointegration research is in scope — this
  categorically rules out the cross-instrument variant (e.g., against NQ), independent of the capital/margin
  question. A calendar-spread/contract-roll-structure variant (both legs remaining MNQ) may be considered as a
  future research hypothesis only if it directly relates to MNQ-specific structures — not a standing green
  light; any such candidate still requires its own separate empirical validation and explicit owner approval
  during a future research phase, like any other candidate mechanism.
- **Q_HM12.2**: if a calendar-spread variant is judged in-scope, does RESEARCH_RULES.md §0.3's own flagged Phase 2
  contract-roll/multi-month-per-file audit already surface the data needed (multiple simultaneous contract
  months per OHLCV file) to test this, or does it require a separate data-acquisition step? Directly connects
  to an already-open Phase 2 blocking question.
- **Q_HM12.3**: does the Johansen-test cross-implementation discrepancy (R's `urca` vs. MATLAB's `jplv7`
  producing different conclusions on identical EWA/EWC/IGE data) generalize as a caution for this project's
  own choice of statistical libraries — should any borderline-significant test result be cross-checked against
  a second implementation before being trusted? Open, general methodology question.

### Candidate refinement log — Chapter 12 additions (continuing from 87)

- **#88**: Treat any unit-root/stationarity test result with explicit caution when the tested series spans a
  period suspected of regime change — these tests are known to struggle distinguishing highly-persistent
  stationary processes from genuinely non-stationary ones, especially across regime shifts. Source: Ch.12
  §12.3.4, reinforcing candidate #85's regime-selection lesson from Ch.11 with an independent, second source.
- **#89**: When testing two series' cointegrating relationship via OLS+ADF (CADF/Engle-Granger), always run
  the regression in both directions (each series as dependent/independent in turn) and select the direction
  giving the more significant (more negative) ADF statistic, since OLS regression is not symmetric. Source:
  Ch.12.
- **#90**: Cross-check any borderline-significant statistical test result against a second software
  implementation before trusting it, given the demonstrated R-vs-MATLAB Johansen-test discrepancy on
  identical data. Source: Ch.12.
- **#91**: Explicitly assess sample-size sufficiency before trusting any cointegration or similar test result
  — the book's own SPY/IVV/VOO example (one year, ~250 trading days) was flagged by the author as too short
  for reliable inference. Source: Ch.12.
- **#92 (speculative, narrowly in-scope pending future validation and approval)**: A calendar-spread
  (front-month vs. next-month MNQ contract) cointegration/mean-reversion strategy is a genuinely new,
  not-yet-considered candidate mechanism — confirmed by the owner as not categorically excluded (unlike
  cross-instrument pairs trading, which is now explicitly out of scope), but requiring its own separate
  empirical validation and explicit approval during a future research phase before any adoption, and
  contingent on Phase 2's contract-roll audit confirming suitable data. Not a decision to pursue it now.

### Chapter 13 — State Space Models and the Kalman Filter

Flagged well in advance (Q_HM1.1) as the other strong candidate for genuinely new content in Part III, since
neither AFML nor MLAM covers state-space models. Given deeper treatment accordingly, though — per the owner's
Q_HM12.1 resolution last session (outright-MNQ-only, no multi-instrument cointegration) — the chapter's own
sole worked example turns out to be exactly the now-out-of-scope application, which materially changes how
this chapter's value to the project should be assessed (see below).

**Core ideas**: generalizes the ARIMA/GARCH family (whose parameters are fixed once fit) to **state space
models**, whose defining advantage is that parameters can adapt over time. The general setup: a hidden state
θₜ evolves via a linear **state equation** θₜ = Gₜθₜ₋₁ + wₜ (system noise wₜ ~ multivariate Normal), and is
observed only indirectly through a noisy **observation equation** yₜ = Fₜᵀθₜ + vₜ (measurement noise vₜ ~
multivariate Normal) — the state itself is never directly seen, only inferred from noisy observations. Three
named inference goals are distinguished: **prediction** (forecasting future states), **filtering** (estimating
the *current* state from past+current observations), and **smoothing** (estimating *past* states using all
currently available data, including hindsight) — a distinction worth remembering precisely, since filtering
(not smoothing) is the only one of the three that is legitimately usable in a live/real-time decision context;
smoothing uses future-relative-to-that-point information and would be a **lookahead violation** if mistaken
for filtering in any backtest. The **Kalman Filter** is presented as a Bayesian recursive-updating algorithm
that solves this system in closed form when everything is Normal/linear (conjugate-prior machinery directly
reused from Ch.2-3's Bayesian-statistics foundations) — the chapter gives the full derivation (Eq. 13.6-13.18)
but explicitly and repeatedly tells the reader not to worry about the notation's verbosity, since in practice
`PyKalman` (Python) does the computation. The prior/likelihood/posterior are each explicitly Normal
(prior: θₜ|Dₜ₋₁ ~ N(aₜ,Rₜ); likelihood: yₜ|θₜ ~ N(Fₜᵀθₜ,Vₜ); posterior: θₜ|Dₜ ~ N(mₜ,Cₜ)), and the key
structural insight is stated plainly: **the posterior mean is a weighted average of the prior mean and the
forecast error** (mₜ = Gₜmₜ₋₁ + Atₑₜ) — the same "old belief updated by new evidence" Bayesian logic as
Ch.2's coin-flip example, just in a time-varying, multivariate, sequential form.

**The chapter's only worked application — a critical scope note**: the entirety of the chapter's practical
demonstration (§13.3-13.6, TLT vs. IEI Treasury-bond ETFs) is a **dynamic hedge-ratio estimation between a
pair of assets** — treating the linear regression's slope and intercept as a 2-dimensional hidden state that
follows a random walk (βₜ₊₁ = Iβₜ + wₜ), with one ETF's price series as the observation and the other's as the
regressor. This is presented explicitly as an improvement over both a fixed hedge ratio and a rolling-window
regression (avoiding the extra free lookback-window parameter) for a cointegrated pairs trade — i.e., it is
**structurally the same multi-instrument pairs-trading application already covered in Ch.12**, just with a
time-varying rather than static hedge ratio. **Per the owner's explicit resolution of Q_HM12.1 last session
(outright-MNQ-only; no multi-instrument or cross-instrument pairs trading in scope), this specific worked
example is now confirmed out of scope for this project** — it is not being logged as a candidate mechanism.

**Assumptions/limitations**: standard, well-established engineering/statistics methodology (Kalman filtering
is decades-old, foundational control theory) — no novel claim to falsify. The chapter is candid about a real
practical tradeoff worth noting generally: the `delta` parameter controlling system-noise variance trades off
responsiveness (tracking a genuinely changing state quickly) against noise (spurious short-term wiggle in the
estimate), and the author states this would need cross-validation-based tuning in any live deployment — a
concrete, general instance of the bias-variance tradeoff appearing in a new context (recursive state
estimation) after AFML Ch.6 (ensemble bagging) already established the same tradeoff type elsewhere in the
corpus.

**Relation to project objectives**: because the chapter's sole demonstrated application is now out of scope,
this technique's value to the project is **more limited and more speculative than originally anticipated**
when Q_HM1.1 flagged it in advance — an honest recalibration, not a discovery to force into relevance. That
said, the *general* state-space/Kalman-Filter machinery is not inherently multi-instrument — the state
equation and observation equation only require *some* hidden quantity evolving over time and *some* noisy
observable proxy for it, and nothing in the mathematics requires that proxy to come from a second instrument.
A **single-instrument reinterpretation is plausible but entirely untested in this chapter and not discussed
by the author**: for example, treating a slowly-time-varying AR(1) coefficient of MNQ's own returns (rather
than a cross-asset regression slope) as the hidden state, with MNQ's own realized returns as the noisy
observation — this would use the identical Kalman machinery to estimate a **time-varying, single-instrument
momentum/mean-reversion coefficient**, potentially superior to Ch.9-11's fixed-parameter AR/ARMA models for
a series suspected of having a slowly-drifting (not abruptly regime-switching) autocorrelation structure. This
is a **speculative, not-yet-validated idea** generated by this project's own reasoning (not stated in the
book), and must be logged accordingly — a reasonable hypothesis to test in a future Phase 5+, not a candidate
elevated in confidence merely for having been thought of. It should not be over-weighted relative to
already-evidenced candidates, and per the owner's own general instruction (any new candidate requires
separate empirical validation and approval before adoption, same as candidate #92's calendar-spread idea),
this is logged as speculative and low-priority pending further reasoning about whether it addresses a real,
already-identified project need.

**Comparison with previous books**: no direct AFML/MLAM overlap (neither book covers state-space models or
the Kalman Filter). Complementary background. No tension, but a **clarifying interaction with the Q_HM12.1
resolution**: this chapter is the second consecutive one (after Ch.12) whose primary real-world use case in
this book is explicitly the now-out-of-scope multi-instrument pairs-trading application — worth noting
explicitly as a pattern, since Part III's remaining new-content chapters (having now covered both of the
advance-flagged candidates, cointegration and Kalman filters) turn out to lean more heavily toward
multi-instrument statistical arbitrage than this project's single-instrument scope than was apparent before
either was read in full.

### Open questions / research opportunities — Chapter 13

- **Q_HM13.1 (speculative, low priority)**: could the Kalman Filter's general state-space machinery be
  reinterpreted for a single-instrument use case — e.g., a time-varying AR(1)/momentum coefficient for MNQ's
  own returns, rather than a cross-asset hedge ratio? Not discussed in the book; this is this project's own
  extrapolation, unvalidated, and should not be prioritized over already-evidenced candidates without a
  concrete reason to believe MNQ's own serial-correlation structure drifts slowly rather than shifts abruptly
  (which would instead favor a regime-detection approach, e.g., Ch.14's upcoming Hidden Markov Models).
- **Q_HM13.2**: the filtering-vs-smoothing distinction is a concrete, precise lookahead-bias trap — smoothing
  legitimately uses future-relative-to-a-point information, which is fine for post-hoc analysis but would be a
  leakage bug if implemented in a live/backtest decision path expecting filtering. Should be logged as a
  standing implementation-review checklist item (candidate below) whenever any future state-space or
  recursive-estimation code is written for this project.

### Candidate refinement log — Chapter 13 addition (continuing from 92)

- **#93**: When implementing any state-space/recursive-estimation model, explicitly verify the implementation
  uses filtering (past+current observations only) rather than smoothing (which uses future-relative-to-that-
  point observations) wherever the output feeds a live or backtested trading decision — smoothing in that
  context is a lookahead-bias bug. Source: Ch.13's filtering/smoothing distinction, general and
  technique-agnostic.

### Chapter 14 — Hidden Markov Models

Closes Part III. Unlike Ch.12-13, this chapter's central worked application (regime detection on a *single*
returns series) is directly single-instrument-applicable and not affected by the Q_HM12.1 scope resolution —
a welcome contrast after two consecutive chapters whose primary illustrations were multi-instrument.

**Core ideas**: motivates regime detection generally — markets undergo periodic behavioral shifts (regulatory
change, macro shocks) that alter return means, variances, autocorrelation, and covariances, degrading any
time-series method (ARMA/ARIMA/GARCH) that assumes stationarity; explicitly named symptoms include
dynamically-varying correlation, excess kurtosis, heteroskedasticity, and skew. Introduces the general Markov
Model taxonomy via a 2×2 matrix (autonomous vs. controlled; fully vs. partially observable): a **Markov
Chain** (autonomous, fully observable — MCMC, already used in Ch.4, is an example); a **Hidden Markov Model**
(autonomous, partially observable — the chapter's subject); a **Markov Decision Process** (controlled, fully
observable — the basis of reinforcement learning/Q-learning); and a **Partially Observable MDP** (controlled,
partially observable — named as an open academic research area, e.g., OpenAI's work). Reinforcement learning,
MDPs, and POMDPs are explicitly scoped out of the book. Gives the formal HMM specification: a hidden state
sequence z₁:T (typically K≤3 states for regime-detection purposes) evolves via a time-invariant K×K transition
matrix (the Markov property — next-state probability depends only on the current state), while each hidden
state indirectly produces an observation (asset return) via a conditional distribution, modeled here as a
Gaussian conditional on the current state: p(xₜ|zₜ=k,θ) = N(xₜ|μₖ,σₖ) — i.e., each regime is characterized by
its own mean/variance of returns. Restates the filtering/smoothing/prediction distinction from Ch.13 and
correctly identifies **regime detection as specifically a filtering problem**: estimating p(zₜ|x₁:T), the
current regime's probability, from observations to date — solved via recursive Bayesian updating (the Forward
Algorithm; Viterbi for the single most-likely state sequence), both named but not derived, matching the
book's established pattern of leaving heavy derivations to referenced sources (Murphy 2012, Bishop 2007) while
using library implementations (R's `depmixS4`, fit via Expectation-Maximization) for the actual computation.

**An important, explicitly-stated methodological caveat**: regime detection is honestly characterized as an
**unsupervised learning problem with no ground truth** — the number of true regimes (K) is not known a priori
and likely depends on the asset class, timeframe, and data used; the author raises this as a genuinely open
question rather than asserting a default answer (e.g., "is two states enough, or is there a third intermediate
elevated-but-not-panic state?").

**Demonstrations**: (1) **Simulated data** — five stitched segments alternating between a "bullish" Gaussian
(mean 0.1, low variance 0.1) and a "bearish" Gaussian (mean −0.05, higher variance 0.2), with known true
regime labels. A 2-state HMM fit via EM correctly recovers the regime-switching structure, "with some lag" —
an honest, quantified limitation (detection is not instantaneous) rather than a flattering, lag-free result.
(2) **S&P 500 daily returns, 2004-2015** — both a 2-state and 3-state HMM are fit. The 2-state model cleanly
separates calm (2004-2007, 2012-2014) from volatile (2008-2009 financial crisis, 2011) periods, matching
well-known historical events, though with visible switching noise during transitions. The 3-state model
adds an intermediate regime but makes the calm-period posterior probabilities noisier (switching between two
"calm-like" states) while still clearly isolating the 2008/2010/2011 volatility spikes into a single dominant
regime — the chapter's own honest conclusion: "choosing the initial number of states... is a challenging
problem," dependent on asset class, trading style, and time period, not resolved by adding more states by
default.

**Assumptions/limitations**: standard, well-established methodology (HMMs are decades-old, foundational in
speech recognition and widely used for financial regime detection) — no novel claim to falsify. The chapter's
own honesty about detection lag, the unsupervised/no-ground-truth problem, and the ambiguity of K is a strong,
repeated instance of this book's consistent pattern of stating limitations plainly rather than presenting a
flattering, caveat-free result — worth noting as a positive, recurring convergence with RESEARCH_RULES.md's own
communication standards (§6: never exaggerate confidence).

**Relation to project objectives — this chapter materially changes the shape of the regime-detection
discussion started in Ch.6/Ch.11**: HMM is now a **third concrete candidate**, alongside GARCH (Ch.11,
candidate #87, provisionally favored on compute/maturity grounds) and the Bayesian stochastic-volatility model
(Ch.6), for a future Phase 6 regime/volatility filter — and it is doing a *different job* than the other two,
worth distinguishing precisely rather than treating all three as interchangeable:
  - **GARCH and the Bayesian SV model both estimate a continuously-varying volatility level** (a number that
    moves smoothly), while **HMM estimates discrete regime membership** (a small number of qualitatively
    distinct states, each with its own return distribution) — these answer related but different questions.
    A future Phase 6 decision may not be "pick one," but "which question does the strategy actually need
    answered" — a continuous risk-scaling signal (GARCH/Bayesian SV) vs. a discrete regime-conditional
    strategy-veto/parameter-switch signal (HMM). This project has not yet decided which framing its own
    eventual mechanism will need, so this is a **reasonable hypothesis about the decision structure itself**,
    not a resolved choice.
  - HMM is **directly single-instrument-applicable** (fit on MNQ's own return series, exactly as demonstrated
    on the S&P 500) and squarely within the outright-MNQ-only scope the owner confirmed last session (Q_HM12.1)
    — unlike Ch.12-13's primary illustrations, no scope tension arises here at all.
  - The unresolved "how many regimes" question directly parallels this project's own unresolved corpus-split
    reasoning (RESEARCH_RULES.md §0.8 already designs the 2020-2025 corpus around known, named regimes — COVID crash,
    2021 trend, 2022 bear, 2023-2024 recovery — effectively a hand-labeled, theory-driven regime segmentation).
    A natural, falsifiable Phase 2/3 research question this chapter suggests: **does an HMM fit to MNQ's own
    return series, without being told about these hand-labeled regime boundaries, discover a similar
    segmentation on its own?** If yes, this would be a form of independent statistical corroboration for the
    project's own already-planned regime-aware reporting; if no, it would be an important, honest discrepancy
    to investigate rather than dismiss (candidate refinement logged below).

**Comparison with previous books**: no direct AFML/MLAM overlap on HMM mechanics specifically, though there is
a clear structural echo of Ch.4 (MCMC/PyMC3) and Ch.6 (Bayesian stochastic volatility): all three are
Bayesian-recursive-updating techniques applied to sequential problems, reinforcing this book's own stated
throughline ("Bayesian tools... will form the basis of many of our time series and machine learning models").
No tension with AFML/MLAM's own regime/structural-break tools (AFML Ch.17's CUSUM/SADF tests detect *when a
break occurred*, retrospectively/statistically; HMM instead provides an ongoing, real-time filtering estimate
of *which state we are currently in* — genuinely complementary detection philosophies, not competing claims,
worth holding together as a small toolkit of regime-related techniques now spanning both books.

### Open questions / research opportunities — Chapter 14

- **Q_HM14.1**: does an HMM (2-state and/or 3-state) fit to MNQ's own 1-minute or daily-aggregated return
  series independently discover a regime segmentation resembling this project's own hand-labeled, theory-driven
  2020-2025 regime boundaries (COVID crash, 2021 trend, 2022 bear, 2023-2024 recovery)? A concrete, falsifiable
  Phase 2/3 cross-check between an unsupervised statistical method and the project's own theory-driven corpus
  design — informative either way (corroboration or an honest discrepancy worth investigating).
- **Q_HM14.2**: for a future Phase 6 regime/volatility mechanism, does the project's actual need call for a
  continuous risk-scaling signal (favoring GARCH or Bayesian SV) or a discrete regime-conditional veto/
  parameter-switch signal (favoring HMM)? This decision has not yet been made and should precede, not follow,
  any head-to-head empirical benchmark among the three candidates now on the table.
- **Q_HM14.3**: how should the number of regime states (K) be chosen for any future MNQ HMM application, given
  the chapter's own honest admission that this is asset-class/timeframe-dependent and not resolved by a
  default rule? Candidate approaches (AIC/BIC per Ch.10-11, or a domain-driven choice like K=2 for
  calm-vs-volatile) should be compared empirically rather than assumed.

### Candidate refinement log — Chapter 14 additions (continuing from 93)

- **#94**: Log HMM (regime-classification) as a third named candidate for a future Phase 6 regime/volatility
  mechanism, distinct in kind (discrete regime membership) from GARCH/Bayesian SV's continuous volatility
  estimate (candidates #81, #87) — the choice among these three should follow from what the eventual strategy
  mechanism actually needs (a continuous scaling signal vs. a discrete veto/switch), not be decided before
  that need is identified. Source: Ch.14.
- **#95**: As a concrete Phase 2/3 research task, fit an HMM to MNQ's own return series (unsupervised, no
  hand-labeled regime input) and compare its discovered regime segmentation against this project's own
  theory-driven 2020-2025 corpus-split regime boundaries (RESEARCH_RULES.md §0.8) — an independent statistical
  cross-check, informative whether it corroborates or diverges. Source: Ch.14, applied directly to this
  project's own already-planned corpus design.

### Part III (Time Series Analysis, Chapters 7-14) — now complete

Part III is fully read. Summary of what it added to this project's own research toolkit, net of the Q_HM12.1
scope resolution: **directly usable now** — the ACF/correlogram diagnostic (#82), AIC/BIC/Ljung-Box for model
selection and fit-adequacy (#84), the squared-residuals heteroskedasticity diagnostic (#86), the
regime-selection-window caution now independently reinforced twice (#85, #88), OLS regression-direction
asymmetry and cross-implementation caution for any future statistical-test work (#89, #90), sample-size
sufficiency awareness (#91), the filtering-vs-smoothing lookahead-bias distinction (#93), and three named
regime/volatility-detection candidates for Phase 6 (GARCH #87, Bayesian SV #81, HMM #94) whose relative merits
now depend on a not-yet-made decision about what the eventual mechanism needs (Q_HM14.2). **Explicitly
out of scope, per the owner's Q_HM12.1 resolution** — cointegration/pairs-trading and Kalman-filter dynamic
hedge-ratio estimation in their book-demonstrated multi-instrument form; a narrow, future-validation-gated
MNQ-internal calendar-spread variant remains theoretically available (#92) but is not being pursued now.
**Speculative and low-priority** — a single-instrument Kalman-filter reinterpretation for time-varying AR
coefficients (Q_HM13.1), not discussed in the book and not yet justified by a concrete project need. Part III
required more scope-navigation than Part II, precisely because several of its most powerful techniques
(cointegration, Kalman-filtered hedge ratios) are historically developed and demonstrated almost exclusively
in multi-instrument contexts — a pattern worth remembering when assessing Part IV and Part V for similar
scope questions before assuming a technique transfers cleanly to this project's single-instrument mission.

## Part IV — Statistical Machine Learning (Chapters 15-23): begun

Per the pacing plan established for this book, and reinforced by Part III's own lesson (verify novelty/
applicability explicitly rather than assume it), Part IV notes are kept concise wherever content duplicates
or is subsumed by AFML/MLAM's already-detailed treatment, expanding only where something is genuinely new or
more directly actionable. Chapters 15-17 turned out to be squarely in the "established background, largely
already covered" category.

### Chapter 15 — Introduction to Machine Learning

Pure survey chapter: the standard supervised/unsupervised/reinforcement-learning taxonomy (reinforcement
learning explicitly scoped out of the book, as in Ch.1 and Ch.14); a checklist of ML technique families
(linear regression/classification, tree-based methods, SVMs, neural networks, Bayesian networks, clustering,
dimensionality reduction) with one-paragraph descriptions each, none developed further here since dedicated
chapters follow; a survey of finance applications (forecasting, NLP/sentiment, factor models, image
classification on alternative data); and a first mention of the bias-variance tradeoff, cross-validation, and
the parametric-vs-non-parametric distinction, all explicitly deferred to "subsequent chapters" for real
treatment. **Nothing here is new relative to AFML/MLAM** — AFML Ch.6 (ensembles/bias-variance), Ch.7
(purged CV), and Ch.8 (feature importance) already cover the substantive versions of what this chapter only
previews. One point worth noting for completeness, not novelty: the explicit three-type factor-model taxonomy
(macroeconomic, fundamental, statistical/latent) is a clean categorization not stated in quite this form in
AFML/MLAM, though factor models themselves are not a technique this project has pursued (single-instrument
scope) — logged as a minor, low-priority reference point only.

### Chapter 16 — Supervised Learning

Formalizes the function-estimation vs. probabilistic (conditional density estimation) framings of supervised
learning, classification (argmax over p(y=k|x), i.e., MAP estimation — explicitly connected back to the
Bayesian terminology from Part II) and regression (same idea, real-valued y), loss functions (0-1 loss and
cross-entropy for classification; MSE for regression), and a first, deferred mention of the bias-variance
tradeoff. **All of this is standard ML formalism, fully consistent with (and less detailed than) AFML's own
meta-labeling/classification-vs-regression argument** (AFML explicitly argues classifiers are preferable to
regressors in finance because sign-wrong loss is asymmetric to size-wrong-only loss — a sharper, more
finance-specific version of this chapter's generic treatment, already logged from MLAM Ch.1). No new content;
the financial example given (predicting Royal Dutch Shell's next-day price from crude oil and natural gas
lagged prices) is a plain multi-feature regression illustration, not a novel technique.

### Chapter 17 — Linear Regression

A fully rigorous derivation of Ordinary Least Squares as Maximum Likelihood Estimation under a Normal-error
assumption: expresses linear regression as a conditional probability density p(y|x,θ)=N(y|βᵀx,σ²), derives
the negative log-likelihood, shows it reduces to minimizing the Residual Sum of Squares, and derives the
closed-form OLS estimator β̂=(XᵀX)⁻¹Xᵀy via matrix calculus — explicitly noting the necessary condition that
XᵀX be positive-definite (requiring more observations than dimensions), which fails in high-dimensional
settings. Introduces **basis function expansion** (replacing x with a nonlinear transformation φ(x), e.g.
polynomial/cross terms) as a way to model nonlinearity while remaining "linear in the parameters" — explicitly
flagged as the same idea underlying the SVM kernel trick, covered in a later chapter. Demonstrates fitting via
Scikit-Learn on simulated data (a simple train/test split, `LinearRegression().fit()`), explicitly framed as
introducing the Scikit-Learn API pattern that will be reused for every subsequent ML chapter (Random Forests,
SVMs, boosted trees). **Assessment**: this is textbook OLS/MLE derivation — well-established, correctly
presented, no novel claim. Ch.5 (Bayesian Linear Regression) already gave this project the Bayesian
counterpart; this chapter is its frequentist/MLE mirror image, useful mainly as a notational bridge to later
chapters (basis function expansion → SVM kernels) rather than as new substantive content. No AFML/MLAM overlap
in this specific derivation, but nothing here changes or adds to any existing project finding — pure
background verification, exactly the kind of material the pacing plan anticipated being able to move through
quickly.

**No new candidate refinements or open questions from Chapters 15-17** — this is the first stretch of the
entire five-book corpus so far to produce no actionable additions, which is itself a useful, honest data point
confirming the pacing decision's premise (Part IV would substantially overlap AFML/MLAM's existing depth) was
correct, not merely a labor-saving assumption.

### Chapter 18 — Tree-Based Methods

**Core ideas**: introduces Decision Trees (DT/CART) as an "adaptive basis function model" that partitions
feature space into axis-parallel rectangular regions, predicting via the mean (regression) or mode
(classification) of training observations in the region a new point falls into. Gives the **Recursive Binary
Splitting (RBS)** algorithm explicitly — a greedy, top-down procedure that at each step picks the single split
minimizing RSS (regression) or a classification-specific criterion, since evaluating all possible partitions
is NP-complete. For classification, names three splitting criteria (Hit Rate/classification error; **Gini
Index** — a "purity" measure; **Cross-Entropy/Deviance**), noting Gini and Deviance are anecdotally preferred
over Hit Rate for predictive accuracy. Covers cost-complexity pruning at a conceptual level (an α parameter
trading off tree depth against training fit, analogized to LASSO) without deriving it. States DTs' known
weaknesses plainly: poor standalone predictive accuracy relative to SVMs/neural nets, and high variance/
instability (small data changes can produce very different trees) — this instability is the direct motivation
for the ensemble methods that follow.

**Ensemble methods — bagging, Random Forests, boosting**: covers The Bootstrap (resampling with replacement,
explicitly framed as solving quant finance's "only one historical series" problem — directly consonant with
AFML/MLAM's own repeated emphasis on this exact constraint), then **bagging** (average B bootstrap-trained
trees to reduce variance, citing the σ²/N variance-reduction-of-an-average identity, and noting bagging cannot
be overfit purely by increasing B), **Random Forests** (bagging plus **feature bagging** — randomly restricting
the candidate feature subset at each split, by a rule-of-thumb of √p features, specifically to decorrelate
trees that would otherwise all split on the same dominant feature), and **boosting** (a fundamentally different,
sequential procedure — each new weak tree is fit to the *residuals* of the current ensemble and added with a
shrinkage weight λ, explicitly described as "learning slowly"; not parallelizable, unlike bagging/RF; AdaBoost,
XGBoost, and LogitBoost named as instances).

**A concrete, directly useful empirical result** (§18.5.5, AMZN daily returns, 3-day lagged features, 1-1000
estimators): bagging and Random Forest MSE **plateau and converge to nearly identical values** as the
estimator count grows, confirming the "cannot overfit via more bootstrap samples" claim empirically, not just
theoretically — while **AdaBoost visibly and significantly overfits beyond roughly 100 estimators**, with test
MSE rising as more boosting rounds are added. This is a clean, quantified, directly transferable warning:
**boosting requires active regularization (early stopping, shrinkage-rate tuning, or estimator-count limits
validated out-of-sample) in a way bagging/Random Forests structurally do not** — a specific, mechanism-level
caution for any future project use of gradient-boosted trees (a technique this project has not yet tested on
MNQ) that is more concrete than AFML's own bagging-vs-boosting discussion (which focused on OOB-accuracy
unreliability and sequential-bootstrap sample weighting, not this direct overfitting-vs-estimator-count
demonstration). The author also explicitly, honestly flags that the demonstration's own train/test split
ignores the serial correlation of financial returns data ("this procedure will introduce some error... however
it serves the purpose for comparison") — a candid limitation of the illustration itself, consistent with this
book's recurring pattern of stating caveats plainly.

**Assumptions/limitations**: standard, well-established ensemble-learning methodology (bagging, RF, and
AdaBoost are all foundational, decades-old techniques) — no novel research claim. The RBS/splitting-criterion
mechanics are genuinely more granular than AFML Ch.6's treatment (which took the existence of a working
tree-growing algorithm as a given and focused instead on finance-specific fixes — sequential bootstrap for
overlapping-label leakage, `max_samples` for concurrency, OOB-accuracy's known unreliability). **This is a
real complementary addition, not a duplication**: this chapter explains *how a single tree is actually grown*,
which AFML's more advanced treatment assumed as background.

**Relation to project objectives**: the empirically-demonstrated boosting-overfitting result is the clearest,
most directly reusable finding from this chapter — if any future Phase 5+ mechanism uses gradient-boosted
trees on MNQ features, out-of-sample-validated early stopping or estimator-count limiting is not optional,
per this chapter's own quantified demonstration (candidate below). The feature-bagging/decorrelation rationale
for Random Forests is a useful mechanism-level explanation worth remembering if this project ever needs to
justify *why* RF might outperform plain bagging on a feature set with one or two dominant predictors. Nothing
here overrides or corrects any AFML/MLAM finding — this is additive, filling in the single-tree-construction
layer beneath AFML's ensemble-level treatment (a genuine, if narrower, convergence with the pattern already
noted for Ch.9's difference operator filling in AFML Ch.5's fractional-differencing background).

**Comparison with previous books**: complements, does not duplicate, AFML Ch.6 (Ensemble Methods) — AFML
covered the finance-specific fixes for overlapping/concurrent labels (sequential bootstrap, effective
sample-size-based `max_samples`) and the OOB-accuracy pitfall; this chapter covers the general-purpose
tree-growing algorithm and splitting criteria AFML's treatment assumed. No tension.

### Candidate refinement log — Chapter 18 addition (continuing from 95)

- **#96**: If any future Phase 5+ mechanism uses gradient-boosted trees on MNQ features, apply out-of-sample-
  validated early stopping or an estimator-count limit — this chapter's own AMZN demonstration showed AdaBoost
  significantly overfitting beyond ~100 estimators while bagging/Random Forest MSE plateaued, a concrete,
  quantified instance (not just a theoretical caution) of boosting's structurally different overfitting
  behavior relative to bootstrap-aggregation methods. Source: Ch.18 §18.5.5.

### Chapter 19 — Support Vector Machines

Flagged in advance as a stronger new-content candidate than Ch.15-18, since neither AFML nor MLAM uses SVMs
(both rely on tree ensembles as their primary classifier). Confirmed: this is genuinely new to the corpus,
given fuller treatment accordingly.

**Core ideas, built up in three stages of increasing generality**:
1. **Maximal Margin Classifier (MMC)**: for a p-dimensional feature space with a binary label y∈{-1,+1}, a
   separating hyperplane b·x+b₀=0 splits the space into two classification regions (sign of f(x)=b·x+b₀
   determines class). Since infinitely many separating hyperplanes exist when classes are linearly separable,
   the **maximal margin hyperplane** is defined as the one maximizing the minimum perpendicular distance
   (the margin) to any training point — an optimization problem (maximize M subject to b·b=1 and
   yᵢ(b·x+b₀)≥M ∀i). A key structural property, stated clearly: the hyperplane's location depends **only on
   the support vectors** (points exactly on the margin boundary), not on any other training point — this is
   both MMC's main computational advantage (only support vectors need be stored) and its main weakness
   (extreme sensitivity to those specific points — a single added observation can drastically shift the MMH,
   demonstrated visually in the book).
2. **Support Vector Classifier (SVC / "soft margin")**: relaxes MMC's perfect-separability requirement (which
   fails whenever classes overlap, the realistic case) by introducing per-observation **slack variables** εᵢ
   and a **budget** C — a tuning parameter capping total allowed margin violation (Σεᵢ≤C). C=0 recovers the
   MMC; larger C widens the margin and tolerates more misclassification. **C is explicitly identified as the
   parameter governing the SVC's own bias-variance tradeoff** (small C: low bias/high variance; large C: high
   bias/low variance), chosen via cross-validation — a clean, concrete instance of the bias-variance framing
   introduced generically in Ch.15-16 now made specific to a named hyperparameter.
3. **Support Vector Machine proper (kernel trick)**: extends the SVC to non-linear decision boundaries. The
   key mathematical fact enabling this: the SVC's fitted function can be written purely in terms of **inner
   products** between observations, f(x)=b₀+Σᵢ∈S aᵢ⟨x,xᵢ⟩ (sum restricted to the support-vector subset S) —
   which means the linear inner product ⟨xᵢ,xₖ⟩=Σⱼxᵢⱼxₖⱼ can be replaced by an arbitrary **kernel function**
   K(xᵢ,xₖ) without ever explicitly computing the (potentially very high- or infinite-dimensional) transformed
   feature space — the same "basis function expansion" idea from Ch.17, now made computationally tractable via
   this substitution trick. Two named kernels: the **polynomial kernel** of degree d (K=(1+Σxᵢⱼxₖⱼ)^d) and the
   **radial/Gaussian kernel** (K=exp(-γΣ(xᵢⱼ-xₖⱼ)²)), the latter explicitly explained as having "extremely
   localised behaviour" — points far from a training observation in Euclidean distance contribute almost
   nothing to its classification, so only nearby training points meaningfully influence a given prediction.

**Advantages/disadvantages, stated plainly**: SVMs excel in high-dimensional settings (explicitly named use
case: document/sentiment classification with p≥10⁶ features) and are memory-efficient (only support vectors,
not the full training set, are needed post-training); their main weakness is **p≫n** (more features than
training samples — performance degrades because there are too few informative support vectors relative to
the feature space's size) and being fundamentally **non-probabilistic** (a hard classification, not a
calibrated probability — though the book notes distance-from-the-boundary can serve as a rough confidence
proxy, distinct from a true probability estimate).

**Assumptions/limitations**: standard, well-established methodology (Vapnik's original MMC/hard-margin work
and Cortes's soft-margin extension are both foundational, correctly cited). The chapter's own derivation
depth (deriving the constrained optimization problems explicitly, though not their algorithmic solution,
deferred to LIBSVM/Scikit-Learn) is a genuine step up in rigor from the survey-level Ch.15, consistent with
the chapter's own stated goal of building probabilistic/mathematical fluency before harder ML papers.

**Relation to project objectives**: SVMs are a **genuinely new candidate classification technique** for this
project relative to the entire five-book corpus (AFML/MLAM's meta-labeling architecture is built around tree
ensembles, not SVMs). Two points are directly relevant to any future Phase 5+ consideration of SVMs for an
MNQ classification task (e.g., meta-labeling a directional signal): **(1) the non-probabilistic nature is a
real tension with AFML's own meta-labeling architecture**, which explicitly relies on a *calibrated
probability* output (used for position-sizing via the bet-sizing formulas in AFML Ch.10) — an SVM's raw
decision-boundary distance is not the same thing as a calibrated probability, and would need explicit
recalibration (e.g., Platt scaling, not discussed in this chapter) before being dropped into that framework
without modification; this is a **concrete integration cost**, not a reason to reject SVMs outright, but a
real consideration the corpus has not previously had to address since tree ensembles (Random Forest, AdaBoost)
natively produce class-probability-like outputs. **(2) the radial kernel's localized behavior** is a
potentially useful property for a market where local (near-in-feature-space) structure may matter more than
global structure — this is a **speculative, unvalidated hypothesis**, not a finding, and should not be
elevated in priority without a concrete reason grounded in a specific MNQ research question. Both points are
logged as candidates below, at the same "hypothesis to test later, not adopted" status as this project's other
speculative candidates.

**Comparison with previous books**: no AFML/MLAM overlap at all — the first entirely new *model class*
(as opposed to a new statistical technique layered onto familiar models) encountered in the corpus since
MLAM's ONC algorithm. No tension; a genuinely additive tool for this project's eventual Phase 5+ model-choice
menu, alongside AFML/MLAM's tree-ensemble-centric toolkit.

### Candidate refinement log — Chapter 19 additions (continuing from 96)

- **#97 (speculative)**: if SVMs are ever used for an MNQ classification/meta-labeling task, their
  non-probabilistic output is a real integration cost against AFML's calibrated-probability-driven bet-sizing
  architecture (Ch.10) — would require explicit probability recalibration, not a plug-and-play swap for the
  tree-ensemble classifiers the corpus has used so far. Source: Ch.19, cross-referenced against AFML Ch.10.
- **#98 (speculative, low priority)**: the radial kernel's localized, near-neighbor-weighted behavior is a
  candidate property worth considering *if* a future MNQ research question specifically suggests local
  feature-space structure matters more than global structure — not elevated in priority without such a
  concrete, already-identified need. Source: Ch.19.

### Chapter 20 — Model Selection and Cross-Validation

**Core ideas**: gives a fully rigorous, from-first-principles derivation of the **bias-variance decomposition**
of expected test error: Err(x₀) = σ²ε (irreducible error) + Bias²(f̂(x₀)) + Var(f̂(x₀)) — a genuine step up in
mathematical rigor from AFML/MLAM's own treatment, which state and use the bias-variance tradeoff (e.g., AFML
Ch.6's bagging variance formula with its correlation floor ρ̄) but do not derive this general decomposition
from the squared-error loss expectation the way this chapter does explicitly (Eq. 20.8-20.11). The qualitative
build-up (training MSE decreases monotonically with flexibility; test MSE is U-shaped, illustrated on a
sinusoidal-function toy example with linear/cubic/degree-20 polynomial fits) is standard and correctly
presented, including the explicit statement of the "No Free Lunch" theorem (no single model dominates across
all problems). Covers **cross-validation** as the practical remedy: the validation-set approach (a single
random train/test split) and **k-fold cross-validation** (k=5 or k=10 recommended as an empirically-grounded
default balancing bias and variance; leave-one-out CV named as the k=n special case, high-variance despite
low bias). Demonstrated on AMZN daily closing prices with polynomial-degree linear regression, showing k-fold
CV's estimate is visibly less variable across runs than the validation-set approach's — a clean, correctly
presented illustration of exactly why CV is preferred.

**A critical finding — a genuine, corpus-first "Tension"**: §20.2.3 (Validation Set Approach) explicitly and
correctly names, as its **third stated problem** with random-split validation, that "time series data...
possesses a degree of serial correlation... each observation is not independent and identically distributed
(iid). Thus the process of randomly assigning various observations to separate samples is not strictly valid
and will introduce its own error" — this is, in substance, the exact same leakage concern AFML Ch.7 raises as
the foundational reason for purging and embargo, and which RESEARCH_RULES.md §0.5 already makes a hard project
requirement ("never a naive random k-fold, which leaks information across nearby, correlated observations").
**However, when the chapter then implements k-fold cross-validation in §20.2.4-20.2.7, it uses Scikit-Learn's
plain `KFold` object with no purging, no embargo, and no acknowledgment that the same serial-correlation
concern it just raised for the validation-set approach applies equally, if not more directly, to k-fold
splitting** — k-fold CV on serially correlated, lagged-feature financial data (the chapter's own AMZN example
uses 10 days of lagged returns as features) creates exactly the kind of near-neighbor train/test leakage AFML
Ch.7's purging is designed to eliminate, since adjacent-in-time observations end up split across training and
validation folds. This is a real, if implicit, gap in this chapter's own internal consistency: it correctly
diagnoses the disease in one section and then applies a treatment in the next section that doesn't cure it.
**This is logged as a genuine Tension for the corpus**, not a minor omission — it is the first time a book in
this corpus has stated a leakage risk correctly and then demonstrated code that doesn't address it, immediately
adjacent in the same chapter. It does not change any existing RESEARCH_RULES.md requirement (§0.5's purged/embargoed-CV
rule already fully anticpates and prohibits exactly this failure mode), but it is valuable, concrete evidence
for *why* that rule exists and *how easily* even a technically competent author can slip into the naive
practice it forbids — a caution worth remembering precisely because it happened inside a chapter that had
just correctly named the risk in the abstract.

**Assumptions/limitations**: the bias-variance derivation and CV mechanics themselves are standard,
well-established, and correctly presented — no novel claim to falsify. The identified gap is a limitation of
the chapter's own worked example, not of the underlying statistical theory.

**Relation to project objectives**: reinforces, with a concrete negative example, why RESEARCH_RULES.md §0.5's purged/
embargoed CV requirement must be actively enforced in this project's own code — never assumed to be handled
"by default" by a standard library function or a plausible-looking implementation, even one written by an
author who clearly understands the underlying leakage risk in the abstract. This is a **process/discipline
reinforcement**, not a new technique: this project's own engine must never call a plain k-fold splitter on
time-ordered MNQ data without purging/embargo, regardless of how reasonable the surrounding code looks.
Logged as a candidate below, distinct from (but reinforcing) the corpus's existing purged-CV requirement.

**Comparison with previous books**: directly engages AFML Ch.7's purged/embargoed CV (already fully logged and
already a hard RESEARCH_RULES.md requirement) — this chapter's bias-variance derivation is a genuine complementary
addition (more mathematically explicit than AFML's own treatment), but its CV implementation is a **corpus-first
negative example**: a demonstration of the exact failure mode AFML/RESEARCH_RULES.md's purging rule exists to prevent,
occurring in a chapter that itself named the risk. This is the most concrete, "caught in the act" illustration
of naive-CV-on-serially-correlated-data risk anywhere in the five-book corpus so far.

### Open questions / research opportunities — Chapter 20

- **Q_HM20.1**: none of this project's own eventual code should ever use plain k-fold splitting (Scikit-Learn's
  default `KFold`/`cross_val_score`) on time-ordered MNQ features without purging and embargo, regardless of
  how the surrounding implementation looks — this chapter is a direct, concrete cautionary example. Not an
  open question requiring research; a standing implementation-review checklist item (logged as a candidate).

### Candidate refinement log — Chapter 20 addition (continuing from 98)

- **#99**: Add an explicit, standing code-review checklist item: any cross-validation call in this project's
  own codebase must use the existing purged/embargoed CV implementation (per RESEARCH_RULES.md §0.5, already a hard
  requirement), never a plain library k-fold/train-test-split function, even when adapting example code from
  a source (such as this book) that appears methodologically careful elsewhere in the same chapter. Source:
  Ch.20's own internal inconsistency (correctly naming the serial-correlation leakage risk in §20.2.3, then
  using unpurged `KFold` in §20.2.4-20.2.7) — the clearest "how this mistake actually happens" illustration
  found anywhere in the corpus.

### Chapter 21 — Unsupervised Learning

Concise treatment: a survey chapter introducing the two unsupervised techniques of interest to quant finance
(dimensionality reduction — PCA, motivated via the curse of dimensionality and an illustrative pixel-count
example — and clustering, previewed via K-Means), plus a probabilistic reframing (unconditional density
estimation p(xᵢ|θ), contrasted with supervised learning's conditional p(yᵢ|xᵢ,θ)). PCA is explained as an
orthogonal-eigenvector change of basis maximizing explained variance per component, with a brief mention that
the SVM kernel trick (Ch.19) can extend PCA to non-linear settings ("kernel PCA"). **Largely established
background, substantially covered already by MLAM** (whose Ch.2 denoising directly manipulates PCA/eigenvalue
structure via Marcenko-Pastur, at a materially more sophisticated level than this chapter's introductory
treatment) and by AFML's own use of PCA-ranking as a feature-importance cross-check (Ch.8). One honest,
worth-noting point: the chapter explicitly states unsupervised learning has "no widely agreed approaches for
quantifying how effective unsupervised algorithms are" and that performance assessment is inherently
judgment-based — a plain, useful framing consistent with this book's recurring pattern of stating limitations
directly, though not itself a new methodological contribution.

### Chapter 22 — Clustering Methods

**Core ideas**: covers K-Means Clustering in full — the algorithm (random initialization, iterate
centroid-computation and nearest-centroid reassignment until convergence, restart multiple times and keep the
best local optimum since the global WCSS-minimization problem is NP-hard), and is candid about its
limitations: it forces exactly K clusters regardless of whether the data actually supports that many distinct
groups (a real risk given financial data's low signal-to-noise ratio — spurious "clusters" can be artifacts of
noise, not real structure); it hard-assigns outliers into some cluster regardless of fit; and it is sensitive
to how the data is split (splitting one financial series in two and re-clustering each half with the same K
commonly produces very different cluster assignments) — explicitly flagged by the author as a real, unresolved
robustness concern for small financial datasets. More sophisticated alternatives (Gaussian Mixture Models/EM,
DBSCAN/OPTICS, autoencoders) are named but explicitly scoped out as beyond the book's depth.

**A directly relevant, single-instrument-applicable financial application — OHLC candle-shape clustering**:
rather than clustering *assets* (the more common cross-sectional application) or fitting a time-series-level
regime model (HMM, Ch.14), this section clusters **individual daily bars by their own normalized shape**:
each bar is reduced from (Open, High, Low, Close) to a 3-dimensional (High/Open, Low/Open, Close/Open) vector
— a clean normalization that is scale-invariant and automatically handles corporate actions (not relevant to
MNQ specifically, but the normalization idea itself transfers directly to any instrument). K-Means (K=5) is
applied to two years of S&P 500 daily bars, and the resulting cluster labels are used to build a **"follow-on
matrix"**: a K×K empirical transition-frequency table answering "given today's candle-shape cluster, what is
tomorrow's cluster distribution?" The demonstrated result shows a **visibly non-uniform matrix** (some
cluster transitions are much more frequent than others), which the author states "motivates the possibility
of forming trading strategies around cluster identification and prediction of subsequent clusters" — but
immediately, honestly qualifies this with a list of unresolved problems: the analysis is **entirely
in-sample** (no out-of-sample test of the follow-on matrix's stability or predictive power); the choice of
K=5 is unjustified and untested against alternatives; and cluster membership/transition frequencies likely
drift over time, motivating a rolling/online re-clustering scheme that the chapter explicitly does not
attempt, closing with "this motivates many more avenues of research" rather than a claimed finding.

**Assumentions/limitations**: this specific candle-shape-clustering idea is a **speculative illustration by
the book's own admission**, not a validated technique — no out-of-sample test, no significance test on the
follow-on matrix's non-uniformity (which could easily arise from chance alone at K=5, un-checked here), no
comparison against a null/random-cluster-assignment baseline, and an arbitrary, untested K. This is
considerably less rigorous than this project's own standards (RESEARCH_RULES.md §0.5/§0.7's variant-budget, FWER, and
staleness-gate discipline) and must not be treated as evidence of anything — only as a **candidate research
idea**, exactly the status Kevin Dave's forthcoming books are already expected to have per RESEARCH_RULES.md §0.12's
source hierarchy (rank 6, hypothesis generator only) — notably, this is the *first* time a Halls-Moore
chapter (nominally rank 5, "how to build and structure the system") has produced content that functions more
like a rank-6 hypothesis-generator idea than a rank-5 engineering reference, worth remembering as a
reason not to blanket-trust "rank 5" material without checking its own internal rigor chapter by chapter.

**Relation to project objectives**: the **normalized-candle-shape clustering + follow-on-matrix idea is
directly single-instrument-applicable** (per the owner's Q_HM12.1 scope resolution, this raises no
cross-instrument concern at all — it can be applied entirely within MNQ's own OHLCV bars, at 1-minute or any
other aggregation) and is a genuinely new hypothesis-generation angle not previously present in the corpus:
existing regime/pattern-detection candidates (GARCH #87, Bayesian SV #81, HMM #94) all operate on the
*returns* series; this instead clusters the *shape* of individual bars and asks whether shape-sequence
structure has predictive power — a different feature space entirely. This is logged as a **speculative
candidate, explicitly at the same "untested hypothesis" status the book's own text assigns it** — before any
Phase 5+ pursuit, it would need RESEARCH_RULES.md's full standard treatment: a stated mechanism/named loser (§0.6,
not given in the book — no story for *why* one candle shape would predict the next beyond "the data showed
a pattern"), an out-of-sample test, a variant-budget-tracked K selection, and a significance test on the
follow-on matrix's departure from uniformity, none of which the book itself provides. Also worth flagging:
**MLAM's ONC algorithm (Ch.4) directly and more rigorously solves the exact two problems this chapter admits
K-Means struggles with** — automatic, principled K-selection (via silhouette score, rather than an arbitrary
choice) and improved stability (via reinitialization of poorly-fit clusters) — a genuine, already-logged
**Convergence**: if this project ever pursues the candle-shape-clustering idea, ONC (not plain K-Means) is
the already-validated, more rigorous tool this corpus has for exactly this job, requiring no new technique
adoption.

**Comparison with previous books**: K-Means itself is well-established background, substantially superseded
within this corpus by MLAM's ONC (which directly addresses K-Means's named weaknesses). The candle-shape
normalization and follow-on-matrix idea, however, is genuinely new — neither AFML nor MLAM considers
clustering individual bars by shape rather than assets by return correlation. No tension; an additive,
speculative hypothesis-generation idea, appropriately caveated by the book's own text.

### Open questions / research opportunities — Chapters 21-22

- **Q_HM22.1 (speculative)**: does clustering MNQ's own normalized bar shapes (using ONC rather than plain
  K-Means, per the Convergence above) reveal a follow-on-matrix structure that survives an honest,
  out-of-sample, significance-tested check (unlike the book's own in-sample-only demonstration)? A candidate
  Phase 4/5 research question requiring a stated mechanism (per RESEARCH_RULES.md §0.6) before being pursued — the
  book itself provides no "name the loser" story for why candle shape would predict the next candle's shape.

### Candidate refinement log — Chapters 21-22 additions (continuing from 99)

- **#100 (speculative)**: normalized-bar-shape clustering (High/Open, Low/Open, Close/Open) plus an empirical
  cluster follow-on/transition matrix, as a new single-instrument-applicable hypothesis-generation angle for
  MNQ, distinct from the existing returns-based regime candidates (GARCH #87, Bayesian SV #81, HMM #94). The
  book's own demonstration is explicitly in-sample-only, unvalidated, and provides no stated mechanism — this
  is a candidate research question (Q_HM22.1), not a finding, and must clear RESEARCH_RULES.md's full §0.5-0.7
  standard (named mechanism, out-of-sample test, variant-budget-tracked K selection, significance test on
  non-uniformity) before being taken seriously. Source: Ch.22.
- **#101**: if candidate #100 (or any future clustering task) is pursued, use MLAM's ONC algorithm (Ch.4) —
  already validated in this corpus, with principled silhouette-based K-selection and improved stability — in
  place of plain K-Means, which this chapter's own text admits struggles with exactly the two problems ONC
  was built to solve (arbitrary K, sensitivity to data variation). Source: Ch.22, cross-referenced against
  MLAM Ch.4 (a genuine Convergence, not just a substitution suggestion).

### Chapter 23 — Natural Language Processing

Closes Part IV. Given concise treatment: this chapter applies SVMs (Ch.19) to document/sentiment
classification using the Reuters-21578 news corpus — a full worked pipeline (SGML parsing, TF-IDF
vectorization via `TfidfVectorizer`, SVM training, hit-rate and confusion-matrix evaluation, achieving 66% on
a single file and 83.6% on the full 21-file corpus). **This is out of scope for the current project**:
RESEARCH_RULES.md's owned data corpus is exclusively price-based (`data/ohlcv-1m` and `data/mbo`) — no news/text/
sentiment alternative-data source exists or is planned, and no owner decision has authorized pursuing one.
Per RESEARCH_RULES.md §0.3's "no new data subscriptions... use the simplest dataset capable of answering the question"
discipline, this chapter's entire subject matter would require a new, unauthorized data source before any of
its content could be applied. Logged for completeness (Phase 1 requires reading every chapter, not skipping),
but not developed further: no candidate refinements, no open questions, and no attempt to force artificial
relevance onto out-of-scope content. Two generic, technique-level takeaways are noted only for completeness,
not as new project findings: **TF-IDF** is a standard, well-known text-vectorization weighting scheme (term
frequency scaled inversely by document frequency, de-emphasizing common/uninformative words) — general NLP
background, not novel; and the **hit-rate/confusion-matrix** evaluation pair is the same general classifier-
evaluation toolkit already covered more rigorously by AFML Ch.9/14/15's classification-scoring discussion
(precision/recall/F1, binHR) — this chapter's treatment is less advanced than AFML's own, not an addition to
it.

**Part IV (Statistical Machine Learning, Chapters 15-23) is now complete.** Summary of net contribution:
Chapters 15-17 confirmed the pacing plan's premise of substantial AFML/MLAM overlap, producing no new
findings. Chapter 18 added the single-tree-construction mechanics beneath AFML's ensemble treatment plus a
concrete, quantified boosting-overfitting demonstration (candidate #96). Chapter 19 (SVMs) was the part's
clearest genuine addition — an entirely new model class, with a real integration cost flagged against AFML's
probability-driven bet-sizing architecture (candidate #97) and a low-priority speculative hypothesis about
the radial kernel (candidate #98). Chapter 20 produced this part's most significant finding: Tension #4, a
corpus-first "correctly diagnosed then immediately violated" leakage example, reinforcing RESEARCH_RULES.md §0.5's
purged/embargoed-CV requirement as a mandatory implementation check (candidate #99). Chapters 21-22 were
mixed: mostly superseded background (K-Means vs. MLAM's more rigorous ONC, a genuine Convergence, candidate
#101), but also produced a genuinely new, single-instrument-applicable speculative research idea (normalized
candle-shape clustering plus a follow-on transition matrix, candidate #100, Q_HM22.1) explicitly flagged at
the same "untested hypothesis" status the book's own text gives it. Chapter 23 (NLP) was out of scope entirely
given this project's current price-only data corpus. Net: Part IV contributed fewer, but higher-quality and
more concrete, findings than Parts II-III — consistent with the pacing plan's expectation that a broad ML
textbook chapter would substantially overlap two already-thorough financial-ML research monographs, with
genuine additions concentrated in the topics (SVMs, CV-implementation discipline, clustering alternatives)
those monographs happened not to cover in the same way.

## Part V — Quantitative Trading Techniques (Chapters 24-32): begun

Per this document's header and RESEARCH_RULES.md §2, Part V is tied to QSTrader (the author's own admitted
"alpha"-stage, pre-production backtesting engine), which this project does not use and has no plan to adopt —
this project already has its own engine (RESEARCH_RULES.md §2). Notes for this part focus on extracting general
strategy-design, risk-framing, and results-interpretation reasoning, explicitly not QSTrader implementation
detail (class names, event-queue architecture, installation instructions), consistent with the plan stated
when this book was begun.

### Chapter 24 — Introduction to QSTrader

Pure infrastructure introduction: QSTrader's motivation (the well-known backtest-to-live performance gap,
attributed to overfitting, transaction costs, latency, regime change, and strategy decay/crowding — a
standard, correctly-stated list, fully consonant with this project's own already-established discipline
around realistic cost modeling and out-of-sample validation) and its component architecture (event-driven,
with Strategy/PositionSizer/RiskManager/ExecutionHandler/Portfolio modules). **One general design principle
worth noting, not QSTrader-specific**: the explicit statement that "realistic brokerage fees are turned on by
default — an unusual design choice compared to many other backtesting systems" is a good general engineering
practice (make realism the default, not an opt-in) directly consonant with RESEARCH_RULES.md's own execution-honesty
requirements (§0.4) — a **Convergence**, not a new principle, and not dependent on adopting QSTrader itself.
No other content is applicable; the specific class architecture is QSTrader implementation detail this
project's own engine does not need to mirror.

### Chapter 25 — Introductory Portfolio Strategies

Demonstrates QSTrader's monthly liquidate-and-rebalance mechanic on three long-only, fixed-proportion,
multi-ETF portfolios (a 60/40 equities/bonds mix; an eight-ETF "strategic" mix; an equal-weighted version of
the same eight ETFs). **This is squarely a multi-instrument portfolio-construction application, explicitly
out of scope** per the owner's Q_HM12.1 resolution (outright-MNQ-only, no portfolio-style strategies) — the
same category as AFML Ch.16 (HRP) and MLAM Ch.7 (NCO), a "structural mismatch" case (well-evidenced,
correctly-presented material for a scope this project does not have) rather than a tension or tension-worthy
finding. The chapter's own content (fixed rebalance weights, month-end liquidation logic) has no
single-instrument reinterpretation the way Ch.12's calendar-spread idea did — a monthly rebalance across a
fixed basket of tickers has no obvious meaning for a single always-outright MNQ position. No candidates
logged.

**Assessment of Part V so far**: as anticipated, both chapters are QSTrader-scaffolding and multi-instrument-
strategy-focused respectively, reinforcing the plan to extract only general reasoning rather than expecting a
steady stream of directly-applicable findings from this part. Continuing to Chapter 26.

### Chapter 26 — ARIMA+GARCH Trading Strategy on Stock Market Indexes Using R

Unlike Ch.25, this chapter is a **single-instrument, directional strategy** (applied to the S&P 500 index) —
directly structurally analogous to the kind of mechanism this project might eventually test on MNQ, and given
fuller treatment accordingly despite being built on QSTrader-adjacent (actually non-QSTrader, pure vectorized
R) tooling.

**Strategy design**: a rolling-window (k=500 days) forecasting strategy — each day, fit the best ARMA(p,q)
(p,q∈{0..5}, excluding (0,0), selected by AIC) to the trailing 500 days of differenced log returns, feed the
chosen order into a GARCH(1,1) model with a skewed-generalized-error-distribution (sged) error assumption
(explicitly chosen instead of Normal, consonant with Ch.6/MLAM's own fat-tail awareness), forecast next-day
return sign, and go long if positive, short if negative (hold if the prediction direction is unchanged from
the prior day). This is a direct, practical instantiation of the ARIMA+GARCH machinery built up across Ch.10-11,
now finally turned into an actual trading rule — the first time in Part III/V that this project has seen this.

**Two directly reusable, concrete methodological lessons**:

1. **A worked, explicit look-ahead-bias bug and its fix.** The author's own raw output pipeline initially
   stores each day's *forecast* under that same day's date — but the forecast is only knowable at the *start*
   of the next trading day, so using it against that day's own return would silently use information not yet
   available at decision time. The author catches this explicitly ("we would actually be introducing a
   look-ahead bias because the prediction value would represent data not known at the time of the prediction")
   and fixes it with a simple one-day lag-shift script. This is a clean, concrete, small-scale illustration of
   exactly the kind of subtle off-by-one leakage bug RESEARCH_RULES.md §0.10's forward-only discipline exists to catch
   — worth remembering as a literal implementation-review pattern (does a "prediction for day t" column
   actually only use information available *before* trading begins on day t, or does it silently line up with
   day t's own outcome?) for this project's own eventual OHLCV signal-generation pipeline.

2. **A genuinely new bias category — methodology-availability hindsight bias.** The chapter backtests from
   1950 onward, but explicitly and honestly flags that **the very models used (ARMA, ARCH, GARCH) were not
   yet invented for most of that period** — ARMA was published in 1951 but not widely used until Box & Jenkins
   popularized it in the 1970s; ARCH was not published until the early 1980s (Engle); GARCH not until 1986
   (Bollerslev). The author explicitly asks: "is it really that appropriate to apply such models to a
   historical series prior to their invention?" **This is a distinct bias from AFML/MLAM's own named-bias
   checklist** (curve-fitting, data leakage, look-ahead, hindsight, confirmation, survivorship, unnecessary
   complexity, per RESEARCH_RULES.md §0.7) — it is not about information being available at decision time (the
   standard hindsight-bias framing), but about a *methodology* being available/known/publishable at that time.
   A backtest using GARCH on 1960s data implicitly assumes a decision-maker who could not possibly have run
   that model, which is a subtly different and additional failure mode worth naming explicitly. This project's
   own techniques (from a five-book corpus written 2005-2018+) are of course all available *today*, so this
   specific problem does not apply to a live/current MNQ strategy — but it is directly relevant to any
   backtest that stretches deep into MNQ's own 2020-2025 history and uses a technique this project only
   *discovers* partway through Phase 1: strictly speaking, "would a rational actor at that historical moment
   have had access to this method" is a fair question only for pre-2020-era techniques, and does not apply to
   this project's actual corpus timeframe (2020-2025, well after all five books' methods existed) — so this
   is a **theoretically sound, currently inapplicable-in-practice bias** for this project's own specific
   corpus, but worth naming for the checklist regardless, since it could matter if any future MBO-era
   (2020/2026) backtest ever used a genuinely bleeding-edge technique not yet public at that point.

**Results, honestly and regime-dependently reported (a recurring, positive pattern across this whole book)**:
over the full 65-year backtest, ARIMA+GARCH "significantly outperforms" buy-and-hold, but the author
immediately qualifies this: **most of the gain occurred in the 1970s**, and performance becomes markedly less
impressive and more volatile after the early 1980s. Restricting to a 2005-2016 window, the strategy
underperforms buy-and-hold for roughly three years, then **substantially outperforms during the 2008-2009
crisis** (attributed directly to elevated serial correlation being well-captured by the models during that
specific period), then underperforms again once the market resumes a "more stochastic trend" post-2009. The
author explicitly flags a **third honest limitation**: the backtest itself is a simple vectorized calculation,
not run through an event-driven engine like QSTrader, and thus likely **overstates** real achievable
performance once commissions and slippage are included — and a **fourth**: the "instrument" backtested is the
S&P 500 index itself, not a tradeable security (would require S&P 500 futures or an ETF like SPY in practice)
— a data-vs-tradeable-instrument gap this project's own OHLCV corpus does not have (MNQ futures are directly
tradeable), but worth noting as a general category of backtest-realism gap to check for in any future source.

**Assumptions/limitations**: the strategy itself is a plain, direct application of already-covered ARMA/GARCH
machinery — no new statistical technique. Its value to this project is entirely in the **four explicitly
self-flagged honesty points** above (lookahead fix, methodology-availability bias, vectorized-backtest
optimism, index-vs-tradeable-instrument gap), each a concrete, reusable review checklist item.

**Relation to project objectives**: this is the closest analog in the entire corpus so far to a directly
testable MNQ mechanism — a rolling ARMA+GARCH directional signal is a **candidate Phase 5 hypothesis**,
though RESEARCH_RULES.md's own staleness gate (§0.7) should apply extra scrutiny here: ARIMA+GARCH directional
forecasting on a major index is about as well-known and widely attempted a technique as exists in quant
finance, and the chapter's own regime-dependent results (working brilliantly in exactly the kind of
high-serial-correlation crisis period any sophisticated participant would also be modeling) are a plausible
sign the edge, if real, is heavily regime-conditional and possibly already competed away outside of acute
crisis windows — consistent with, not contradicting, this project's own emphasis on regime-by-regime
reporting (RESEARCH_RULES.md §0.8) rather than a single aggregate Sharpe. Logged as a candidate research question, at
appropriately tempered priority given the technique's staleness risk.

### Open questions / research opportunities — Chapter 26

- **Q_HM26.1 (speculative)**: does a rolling ARMA+GARCH directional forecast, applied to MNQ's own 1-minute
  or daily-aggregated returns, produce a mechanism whose historical performance is similarly concentrated in
  specific high-volatility/high-serial-correlation regimes (as this chapter's S&P 500 example was concentrated
  in 1970s and 2008-2009)? If so, treat any aggregate backtest Sharpe with suspicion until regime-by-regime
  performance is reported (RESEARCH_RULES.md §0.8) — a candidate Phase 5 research question, subject to the staleness
  gate (§0.7) given how well-known this general technique is.

### Candidate refinement log — Chapter 26 additions (continuing from 101)

- **#102**: standing implementation-review pattern: when generating a rolling-window forecast/signal file,
  explicitly verify the forecast-to-date alignment does not silently pair a day's prediction with information
  only available after that prediction should have been actable on (the exact off-by-one lookahead bug this
  chapter's own pipeline had and explicitly fixed). Source: Ch.26.
- **#103 (checklist addition, currently low-relevance to this project's own 2020-2025 corpus but worth
  recording)**: add "methodology-availability hindsight bias" — using a statistical technique on historical
  data predating that technique's invention/publication — as a named addition to RESEARCH_RULES.md §0.7's bias
  checklist, distinct from standard information-availability hindsight bias. Source: Ch.26's own explicit
  self-critique of backtesting ARMA/GARCH on pre-1970s/1980s S&P 500 data.

### Chapter 27 — Cointegration-Based Pairs Trading using QSTrader

As expected, this chapter's core application (a pairs trade between Alcoa/Arconic stock and a US natural gas
ETF) is squarely the multi-instrument application already resolved out of scope by the owner (Q_HM12.1). Given
concise treatment on the QSTrader-implementation front, but with fuller treatment for three genuinely
transferable methodological lessons the chapter surfaces along the way.

**The hypothesis and its explicit failure**: motivated by a real economic mechanism (aluminum smelting via
electrolysis requires substantial electricity, often natural-gas-generated, so an aluminum producer's
profitability is partly exposed to natural gas prices) — a textbook example of RESEARCH_RULES.md §0.6's "name the
loser"/mechanism-first discipline done correctly, not indicator-mining. The CADF test is run (as taught in
Ch.12) on ARNC vs. UNG and **fails**: p=0.3492, cannot reject the null of no cointegration. **The author then
proceeds to implement and backtest the strategy anyway**, explicitly stating two reasons: (1) pedagogical/
software-reuse value (the QSTrader code generalizes to any cointegrating portfolio), and (2) curiosity about
whether "the pair is still tradeable even though a relationship has not been detected on this small dataset."
This is presented transparently, not hidden — a positive instance of research honesty — but is also a useful
cautionary structural pattern worth naming explicitly for this project: **the temptation to proceed past a
failed pre-specified statistical test "just to see," once the implementation work is already sitting there,
is a real methodological risk** distinct from p-hacking (no new test was run to get a positive result here),
but adjacent to it in spirit — building and running a full backtest on a hypothesis that already failed its
own falsification test blurs the line between "instructive negative-result demonstration" (legitimate, and
how the author frames it) and "presenting backtest theater for a mechanism already known not to hold." The
chapter's own subsequent honest interpretation of the results (below) keeps it on the legitimate side, but
this is a pattern this project should watch for in its own workflow: a failed pre-registered test should
conclude the research line for that specific hypothesis, not merely become a "let's see anyway" backtest
unless explicitly and separately justified and labeled as such.

**A second, distinct lookahead-bias category — in-sample parameter calibration leakage**: the chapter
explicitly and prominently flags (stated twice, once before and once after presenting results) that "this
strategy contains an implicit lookahead bias... due to the use of calculating the hedging ratio across the
same sample of data as the trading strategy is simulated on" — the regression slope (hedge ratio) was fit
using the *entire* backtest period's data, then that same fitted ratio was used to generate trading signals
throughout that identical period. **This is a different lookahead-bias mechanism than Ch.26's date-misalignment
bug** — it is not an off-by-one error in a data pipeline, but a calibrate-on-the-full-sample-then-test-on-the-
same-sample design flaw, structurally identical to the leakage AFML's purged/embargoed CV (Ch.7) and this
project's own walk-forward corpus-split discipline (RESEARCH_RULES.md §0.8) exist to prevent. **This is a second,
independent, concrete "caught in the act" illustration** (after Ch.20's Tension #4 and Ch.26's lookahead-fix
example) of exactly the family of error RESEARCH_RULES.md's forward-only discipline (§0.10) is designed to catch —
worth naming as its own distinct checklist item, since it is a different failure mode (parameter estimation
window overlapping the test window) than either of the two prior examples (naive k-fold; date misalignment).
The author's own honest acknowledgment that this "grossly exaggerates" the reported performance is a model of
the transparency RESEARCH_RULES.md §6 demands, even though the underlying strategy demonstration itself isn't held to
this project's full validation standard.

**Results, and an honest diagnosis matching the failed hypothesis test**: the strategy posts a Sharpe of 1.22
(net of simulated Interactive Brokers transaction costs) with a 7.02% max drawdown — but the author immediately
qualifies this: **"the majority of the strategy gains occur in a single month within January 2015, after which
the strategy performs poorly... it remains in drawdown throughout 2016,"** and explicitly connects this to the
earlier failed CADF test: **"this is not surprising since no statistically significant cointegrating
relationship was found."** This is a clean, concrete illustration of exactly the concentration-of-returns risk
AFML Ch.14's HHI metric and this project's own consecutive-loss/drawdown reporting requirements (RESEARCH_RULES.md
§0.1) are designed to surface — a single-month-driven Sharpe ratio is a classic red flag for an illusory or
fragile edge, and the chapter demonstrates it plainly rather than presenting the headline 1.22 Sharpe as if it
were robust. The chapter closes by suggesting the hypothesis could be refined (e.g., accounting for Alcoa's
own commodity hedging, or a broader multi-asset portfolio of energy sources and aluminum producers) — again,
out of scope for this project's outright-MNQ-only mission, but a reasonable general research instinct (refine
the mechanism, not just re-run the same test) worth noting.

**A generically reusable technique, independent of the pairs-trading application**: the entry/exit mechanism
itself — Bollinger Bands (rolling SMA ± a scalar multiple of rolling standard deviation) converted into a
z-score, with separate entry and exit thresholds (entry_z=1.5, exit_z=0.5 here, explicitly flagged as
arbitrary/unoptimized, "a full research project would optimise these via grid-search") — is **not inherently
multi-instrument**. It is a standard mean-reversion signal-generation technique that could equally be applied
to a single instrument's own price relative to its own rolling mean (i.e., a classic single-asset Bollinger
Band mean-reversion signal), entirely independent of whether a cointegrating spread is involved. This project
has not yet logged Bollinger Bands/z-score entry-exit thresholds as a candidate technique in their own right,
separate from the pairs-trading context this chapter demonstrates them in.

**Assumptions/limitations**: standard, well-established techniques (CADF, Bollinger Bands) — the value here is
entirely in the two self-flagged methodological honesty points (proceeding past a failed test, and the
in-sample-calibration lookahead bias) plus the results-concentration diagnosis, not in any new statistical
method.

**Relation to project objectives**: the pairs-trading application itself is out of scope (Q_HM12.1). The two
lookahead-bias/research-discipline lessons are directly, generally reusable regardless of instrument scope —
logged as candidates. The Bollinger-Band/z-score mean-reversion mechanism is logged as a separate, genuinely
single-instrument-applicable candidate (distinguishing it explicitly from the out-of-scope pairs application
it happened to be demonstrated in), to be considered on its own merits alongside this project's other
mean-reversion-adjacent candidates, subject to the same staleness-gate scrutiny as any other well-known
technique (Bollinger Bands are about as widely known a retail technical indicator as exists — RESEARCH_RULES.md §0.7's
staleness gate applies with particular force here).

### Open questions / research opportunities — Chapter 27

- **Q_HM27.1**: is a z-score/Bollinger-Band-style mean-reversion entry/exit mechanism, applied to MNQ's own
  price relative to its own rolling mean (not a cross-instrument spread), worth testing as a candidate Phase 5
  mechanism? This is an extremely well-known retail technique and must clear RESEARCH_RULES.md §0.7's staleness gate
  with particular scrutiny — likely already heavily arbitraged at any timeframe/parameterization an average
  retail trader could discover, but not yet formally tested against this project's own falsification standard.

### Candidate refinement log — Chapter 27 additions (continuing from 103)

- **#104**: standing research-discipline caution: a failed pre-specified statistical test (e.g., a
  cointegration test, a significance test) should conclude that specific research line, not be followed by a
  "let's backtest it anyway to see" step, unless that step is explicitly and separately justified and clearly
  labeled as a non-conclusive illustration (as this chapter itself does transparently) rather than presented
  as if the failed test were inconclusive. Source: Ch.27's own explicit choice to proceed past a failed CADF
  test.
- **#105**: standing implementation-review pattern, distinct from candidate #102 (date-misalignment lookahead):
  never calibrate a strategy parameter (e.g., a hedge ratio, a regression coefficient) using the same data
  window the strategy is subsequently backtested on — this is in-sample parameter-calibration leakage, and
  this chapter's own author explicitly flags it as "grossly exaggerating" the reported Sharpe ratio. Directly
  reinforces this project's own walk-forward/purged-CV discipline (RESEARCH_RULES.md §0.5/§0.8). Source: Ch.27.
- **#106 (speculative, staleness-gated)**: Bollinger Bands/z-score entry-exit thresholds as a general,
  single-instrument-applicable mean-reversion mechanism for MNQ, independent of the pairs-trading context
  this chapter demonstrated them in — logged as a candidate research question (Q_HM27.1) requiring particular
  staleness-gate scrutiny given how widely known this specific technique is. Source: Ch.27 §27.3.

### Chapter 28 — Kalman Filter-Based Pairs Trading using QSTrader

As expected, this chapter reiterates the multi-instrument application (TLT vs. IEI Treasury-bond ETFs) already
resolved out of scope (Q_HM12.1), now implemented via QSTrader rather than the standalone PyKalman script from
Ch.13. Given concise treatment, focused on one methodological contrast worth recording.

**Strategy mechanics** (brief, since the underlying theory is Ch.13's): the Kalman Filter recursively estimates
a 2-dimensional hidden state θₜ (intercept, slope/hedge-ratio) between TLT and IEI at each new daily bar,
online — using only data up to and including day t to produce θₜ, exactly as a live system would. Entry/exit
rules are driven by the forecast error eₜ (observed minus Kalman-predicted price) relative to its own
predicted standard deviation √Qₜ: long the spread when eₜ falls more than one standard deviation below zero,
short when it exceeds one standard deviation above, exit when it reverts. The one-standard-deviation threshold
is explicitly chosen "for simplicity" specifically to **avoid introducing an additional free parameter that
would require empirical optimization** — a small, explicit instance of parameter-parsimony discipline
(fewer free parameters, less overfitting surface), consonant with this project's own §0.13 simplicity-first
principle, though the author elsewhere in the same chapter (Next Steps) notes optimizing this threshold via
grid search remains an obvious, if overfitting-risky, next step.

**A notable, positive methodological contrast with Chapter 27**: unlike Ch.27's static-hedge-ratio strategy
(which computed the hedge ratio *once*, over the *entire* backtest sample, and was explicitly self-flagged by
the author as containing lookahead bias for exactly that reason), **this chapter's Kalman-filter approach
recomputes θₜ recursively at each new bar using only information available up to that point** — a genuinely
forward-only-compliant design, with no equivalent lookahead flag needed or given. This is a clean, concrete
illustration of *why* a recursive/online estimation procedure (Kalman Filter, or any similar sequential
updating scheme) is structurally safer against the specific in-sample-calibration leakage candidate #105
named from Ch.27 — not because the Kalman Filter is inherently free of all leakage risk, but because its
natural formulation only conditions on the past by construction, unlike a single full-sample regression fit.
Worth recording as a general design preference: **where a strategy parameter must be estimated from data
rather than fixed by theory, a recursive/rolling/online estimation scheme is structurally easier to keep
forward-only-compliant than a single full-sample calibration**, all else equal — a reasonable engineering
heuristic, not a proof that recursive methods are risk-free (the "burn-in" period before θₜ stabilizes is
itself a design choice requiring its own justification, and the initial state's prior distribution still
encodes information the chapter chose rather than derived).

**Results, honestly reported without inflation**: CAGR 7.66%, Sharpe 0.65, maximum daily drawdown 17.46%, and
a maximum drawdown *duration* of 817 days — over two years underwater — explicitly stated by the author. This
is a modest, unglamorous result, presented without the kind of single-lucky-month distortion Ch.27's own
result had, and the author's own "Next Steps" section honestly names parameter optimization as introducing
"the distinct possibility of overfitting to historical data" (an explicit, correct bias-awareness statement)
and notes that adding more pairs for diversification increases both complexity and transaction-cost drag —
both reasonable, appropriately hedged research suggestions rather than overclaimed next steps.

**Assumptions/limitations**: the strategy itself is out of scope (multi-instrument). The general lesson about
recursive vs. full-sample parameter estimation is the only genuinely transferable content, and is a design
preference/heuristic, not a new statistical technique requiring independent validation.

**Relation to project objectives**: reinforces (does not add to) this project's existing forward-only
discipline (RESEARCH_RULES.md §0.10) with a second, positive worked example (a design that gets it right) alongside
Ch.26-27's two worked examples of getting it wrong — together, three concrete, complementary illustrations of
the same underlying principle from different angles (a pipeline misalignment bug, a full-sample calibration
flaw, and a recursive design that avoids the flaw) — useful as a small internal case-study set for this
project's own future code-review practice, without requiring any new candidate technique.

### Candidate refinement log — Chapter 28 addition (continuing from 106)

- **#107**: general engineering heuristic: prefer a recursive/rolling/online parameter-estimation scheme over
  a single full-sample calibration wherever a strategy parameter must be estimated from data rather than
  fixed by theory — structurally easier to keep forward-only-compliant (per Ch.28's Kalman Filter vs. Ch.27's
  static hedge-ratio contrast), though the estimation scheme's own initialization/burn-in choices still
  require independent justification. Source: Ch.28, contrasted against Ch.27's candidate #105.

### Chapter 29 — Supervised Learning for Intraday Returns Prediction using QSTrader

The first genuinely single-instrument, intraday, ML-driven directional strategy in the entire corpus —
predicting an individual equity's (AREX) own next-minute return direction from its own lagged minutely
returns. No cross-instrument dependency at all; the closest structural analog yet to a plausible MNQ Phase 5+
mechanism. Given full treatment accordingly.

**Prediction goal and class imbalance — a genuinely useful, concrete methodological point**: the chapter opens
by naming three possible prediction targets (next-bar direction; multi-period short-term trend; an "up/down
factor" — will the asset rise by at least X% without first falling by more than Y% within N future bars) and
picks the first (simple next-bar direction) for its main demonstration specifically because the third is more
prone to **severe class imbalance**. The illustration is sharp and concrete: a classifier achieving a
"respectable" 58% hit rate is shown, via its confusion matrix, to be almost entirely an artifact of the
classifier defaulting to the majority class (48,067+293 predicted "down" vs. 33,618+203 "up" against true
labels skewed the same way) — **accuracy alone is explicitly shown to be a misleading metric under class
imbalance**, and a confusion matrix is stated as a mandatory check before trusting any hit-rate figure. The
chapter adds a **genuinely useful compounding point not made this concretely elsewhere in the corpus**: the
standard imbalance fix (undersampling the majority class, or oversampling the minority class) is complicated
for financial time series specifically because samples are serially correlated, not i.i.d. — you cannot simply
drop or duplicate individual bars at random without disturbing the very temporal structure the model is meant
to learn from. This is a precise, actionable caution for any future MNQ classification task (e.g., a rare
"large move" up/down-factor-style label) — logged as a candidate.

**A positive, explicit train/test-splitting practice — a direct contrast with Ch.20's Tension #4**: the
chapter uses a random `train_test_split` only for the *illustrative* model-fitting demonstration, and then
**explicitly states this is not the correct approach for the actual strategy**: "in the final model
development the data should not be split in this fashion and all of the data up to 2012 should be utilised to
train the model, with the remaining 2013/2014 data used for out of sample trading strategy validation." The
actual backtest then does exactly this — trains on Nov 2007–Dec 2012, tests strictly out-of-sample on Jan
2013–Mar 2014, with no temporal overlap. **This is the corpus's clearest positive counter-example to Ch.20's
Tension #4** (which used unpurged random k-fold without ever flagging the issue) — the same author, in a later
chapter, correctly distinguishes an illustrative convenience shortcut from the methodologically sound
approach and states which one is which. Worth recording as a reminder that this book is internally
inconsistent in its own rigor from chapter to chapter (Tension #4's carelessness and this chapter's care exist
side by side), reinforcing the general lesson that no single source — including this one — should be trusted
uniformly; each chapter's own methodology must be checked on its own terms (a variant of candidate #90's
cross-implementation-checking caution, now extended to cross-*chapter* checking within a single book).

**Results, honestly and specifically caveated**: two classifiers (Linear Discriminant Analysis, Random Forest
with max_depth=10) are backtested strictly out-of-sample (Jan 2013–Mar 2014) on real AREX minutely data, net
of simulated IB commissions but **explicitly excluding slippage, market impact, and spread** — the author
states plainly this will "likely have a negative effect" on real performance. LDA achieves Sharpe 2.02 / CAGR
5.35% / max drawdown 1.71%; Random Forest achieves Sharpe 3.02 / CAGR 10.63%, similar drawdown. The author adds
two further honesty checks unprompted: **(1)** a CAGR computed over roughly one year is explicitly called
"misleading, since it will almost be equal to the total return" — a precise, quantitative caution about
short-sample-period performance metrics this project should apply to any of its own early-stage MNQ backtests
run on a similarly short window; **(2)** both strategies "remain underwater for the latter three months of
2013" despite the headline Sharpe — a concrete instance of exactly the return-concentration/drawdown-duration
transparency this project's own RESEARCH_RULES.md §0.1 consecutive-loss reporting requirement already demands. The
higher Sharpe at higher (minutely) frequency is explicitly attributed to shorter holding periods reducing
drawdown variance, not necessarily a "better" edge — a fair, non-oversold interpretation.

**A genuinely new, practical engineering consideration**: model complexity trades off directly against live/
backtest prediction latency — the chapter reports a fully-grown Random Forest producing a 4.1GB serialized
model file that, once beyond available RAM, must swap to disk during prediction, collapsing throughput from
~5,000 bars/second (a simple model) to ~60 bars/second. This is a concrete, quantified illustration of a
production-engineering constraint this project has not yet had to consider explicitly (its current Phase 1-3
scope is research, not live deployment) but which becomes directly relevant once any candidate MNQ mechanism
reaches Phase 11 (paper/live-parity validation) or needs to run inference at 1-minute-bar cadence in
production — a concrete reason `max_depth` (or equivalent complexity-limiting hyperparameters) may need to be
chosen partly for latency/deployability reasons, not accuracy alone, echoing this project's own §0.13
simplicity-first discipline from a new, operational angle.

**Assumptions/limitations**: no novel statistical technique (LDA and Random Forest are both already covered
in the corpus). The value is entirely in the class-imbalance illustration, the correct out-of-sample splitting
practice, the honest short-sample-period CAGR caution, and the model-complexity/latency tradeoff — all
directly transferable, general research-and-engineering discipline rather than a candidate mechanism itself.
The specific "predict AREX's own next-minute direction from its own lagged minutely returns" *setup* (not
the specific trained model) is, however, a legitimate structural template for a future MNQ Phase 5 hypothesis,
subject to RESEARCH_RULES.md's full validation standard (a stated mechanism/named loser is not given in this chapter
— the author never proposes *why* short-lag minutely momentum/reversal in AREX's own returns should predict
its next-minute direction, beyond "let's see if a classifier can learn it," which is exactly the kind of
theory-after-mining approach RESEARCH_RULES.md §0.5's "theory before statistics" discipline requires this project to
supply independently before pursuing it).

**Relation to project objectives**: this chapter's overall template (lagged-own-returns features →
classifier → next-bar direction, with proper temporal out-of-sample validation) is the single most directly
structurally-relevant example yet encountered for a future MNQ Phase 5 mechanism — but it must not be adopted
merely because the template exists; RESEARCH_RULES.md's own mechanism-first requirement (§0.6, "name the loser") means
this project would still need an independent, stated reason to expect short-lag return autocorrelation in MNQ
specifically, not just "AREX's own history showed a classifier could find something." Logged as a candidate
research question, together with the four general-purpose methodological/engineering lessons above.

### Open questions / research opportunities — Chapter 29

- **Q_HM29.1 (speculative)**: does a classifier trained on MNQ's own short-lag lagged returns (analogous to
  this chapter's AREX template) predict next-bar direction out-of-sample, and if so, is there a stated,
  falsifiable mechanism (RESEARCH_RULES.md §0.6) for why — not just an empirical pattern? Requires the full RESEARCH_RULES.md
  validation standard (purged/embargoed CV, deflated Sharpe/variant budget, out-of-sample holdout) before any
  such finding could be taken seriously — this chapter's own demonstration does not meet that standard (no
  significance testing on the reported Sharpe ratios, no variant-budget accounting, single-asset only).

### Candidate refinement log — Chapter 29 additions (continuing from 107)

- **#108**: when constructing any classification label prone to severe class imbalance (e.g., a rare
  "large move" up/down-factor-style label for MNQ), always inspect the full confusion matrix, not just
  accuracy/hit-rate, and account for serial correlation when considering any class-rebalancing technique
  (standard random undersampling/oversampling is invalid for non-i.i.d. time-series bars). Source: Ch.29
  §29.1.1.
- **#109**: apply extra skepticism to any backtest performance metric (especially CAGR) computed over a short
  sample period (roughly a year or less), since such metrics can be dominated by total return over the period
  rather than reflecting a stable annualized rate — a concrete, quantitative instance of a general small-
  sample caution this project should apply to any of its own early-stage MNQ backtest results. Source: Ch.29
  §29.5.
- **#110**: treat model inference latency/complexity as an explicit design constraint once any candidate MNQ
  mechanism approaches live/paper deployment (Phase 11) or requires 1-minute-bar-cadence inference — a large,
  deeply-grown ensemble model can collapse prediction throughput by orders of magnitude (this chapter's own
  quantified example: ~5,000 bars/sec for a simple model vs. ~60 bars/sec for an unconstrained Random Forest
  once its serialized size exceeds available RAM). Source: Ch.29 §29.3.

### Chapter 30 — Sentiment Analysis via Sentdex Vendor Sentiment Data with QSTrader

Given concise treatment, consistent with Ch.23 (NLP): **out of scope on two independent grounds** — it
requires a paid vendor sentiment/NLP data source this project does not own or have authorization to acquire
(RESEARCH_RULES.md §0.3's no-new-data-subscriptions discipline), and its three worked examples are all multi-instrument
sector baskets (5-stock tech/energy/defence groups), the application category already resolved out of scope
per Q_HM12.1. The strategy itself is simple (long a ticker when its vendor sentiment score hits +6, exit at
-1, fixed share quantity per sector) — the chapter's own stated complexity is in the QSTrader event-integration
plumbing (merging a sentiment-event CSV stream with a price-event stream), not the strategy logic itself.

**Results, consistent with this book's recurring honest-reporting pattern**: three backtests (tech, energy,
defence stocks) produce three different, plainly-reported outcomes — tech posts a Sharpe of 1.12 (vs. 0.75
benchmark) but is explicitly judged "not significant enough to justify a full production implementation";
energy posts a poor 0.63 Sharpe with a 27.49% max drawdown "which single-handedly eliminates it from any
further consideration"; defence looks the strongest (Sharpe 1.69, CAGR 25.45%) but the author immediately
qualifies that "it made most of its gains in 2013, with 2014 and 2015 posting far smaller returns" — a third
consecutive Part V instance (after Ch.27's single-lucky-month and Ch.28-29's honest drawdown/underwater-period
disclosures) of this book consistently declining to oversell a good-looking headline number without checking
its temporal concentration. This reinforces, rather than adds to, the project's already-logged emphasis on
regime/period-by-period reporting (RESEARCH_RULES.md §0.8) — no new candidate needed, since the underlying principle
is already fully captured.

No candidates or open questions logged — this chapter requires a data source and instrument scope this
project does not have and is not pursuing, and its statistical/methodological content (a fixed-threshold
event-driven entry/exit) is not novel relative to the corpus's existing z-score/threshold-based mechanisms
(e.g., Ch.27's Bollinger-Band entry/exit, candidate #106).

### Chapter 31 — Market Regime Detection with Hidden Markov Models using QSTrader

Directly relevant and single-instrument (SPY) — this chapter operationalizes exactly the HMM-as-regime-veto
idea already logged from Ch.14 (candidate #94) into an actual, tested QSTrader risk-manager overlay. Given
full treatment accordingly, as anticipated.

**Design**: a deliberately simple, admittedly weak 10/30-day SMA crossover trend-following strategy on SPY is
used as the base strategy — the author is explicit that "this is not a particularly effective strategy...
[it] will not really achieve much in comparison to a buy-and-hold" — chosen specifically *because* it is
simple and well understood, so that the chapter's actual subject (the regime-filter risk overlay) is isolated
as the variable of interest rather than confounded with base-strategy quality. This is a sound experimental-
design instinct worth naming explicitly: **when the goal is to evaluate a risk-management overlay in
isolation, pairing it with a deliberately simple/known-mediocre base strategy is a legitimate way to avoid
attributing overlay-driven effects to base-strategy edge** — a general methodology note for this project's own
eventual regime-filter validation work (Phase 6), not a novel statistical technique. A 2-state Gaussian HMM
(`hmmlearn`, full covariance, univariate on SPY daily returns) is trained on 1993–2004 data, pickled, and then
used **strictly out-of-sample from 2005–2014, without retraining** — the risk manager vetoes new long entries
and force-closes open positions whenever the HMM's predicted current state is the higher-volatility regime.
This out-of-sample discipline (train once, deploy without peeking at future retraining data) is another
positive instance of the correct practice already noted from Ch.29, now applied to a regime-filter context.

**The central, nuanced finding — regime filtering's benefit was risk reduction, not return enhancement**:
comparing the unfiltered strategy (Sharpe 0.37, CAGR 6.41%, ~56% max drawdown, 41 trades — "performs about as
well as the buy-and-hold benchmark") against the HMM-filtered version (Sharpe 0.48, CAGR 6.88%, ~24% max
drawdown, 31 trades), the author draws a precise, honest conclusion: **the filter's major benefit was cutting
maximum drawdown by more than half, while the Sharpe ratio "does not increase too heavily" and CAGR sees only
a modest bump** — explicitly attributed to the strategy still enduring substantial volatility even with the
filter active. **This is a directly important, transferable finding for this project's own three named
regime-detection candidates (GARCH #87, Bayesian SV #81, HMM #94)**: it recalibrates what kind of improvement
a regime/volatility filter should realistically be evaluated against. If this project ever tests one of these
candidates as a risk overlay, the correct success criterion may be **drawdown/tail-risk reduction, not Sharpe
or CAGR improvement** — a regime filter that leaves Sharpe roughly flat while substantially cutting drawdown
is not a failed result, and a validation design that only checks for Sharpe improvement could wrongly reject
a genuinely useful risk-management tool. This directly refines (does not contradict) Q_HM14.2's already-logged
question about what kind of signal a future regime mechanism actually needs.

**A second, genuinely new and important statistical-validity caution, explicitly raised by the author**:
reducing trade count via filtering (41→31 trades here) — even when the removed trades were historically
harmful — **"means the strategy is making less positively expected bets and so has less statistical
validity."** This is a precise, non-obvious point this project has not previously logged in quite this form:
a risk filter that improves historical performance by removing trades is *simultaneously* reducing the
effective sample size available to validate that the surviving edge is genuinely robust, not a survivorship
artifact of which specific trades happened to be filtered out in this one historical run. This directly
compounds with AFML Ch.4's already-logged effective-sample-size discipline (concurrency/uniqueness) and
RESEARCH_RULES.md §0.5's "effective, not raw, sample size" requirement — a regime filter is a form of sample selection
that must itself be accounted for in any variant-budget/significance analysis of the resulting, smaller trade
set, not evaluated as if the remaining 31 trades were the original, unfiltered universe.

**Two further honest, well-taken observations**: **(1)** the filtered strategy did not trade at all from
early 2008 through mid-2009 — correctly avoiding the financial crisis, but this also means it earned zero
return during that window and remained "in drawdown from the previous high watermark" throughout, which could
be misread as a failure if the equity curve were examined without the crisis context — a reminder that "flat/
no new losses during a filtered-out period" can visually resemble underperformance rather than the intended
protective behavior, and must be interpreted in context, not by curve shape alone. **(2)** the author
explicitly, honestly flags that a production deployment would need periodic HMM retraining, since regime
transition probabilities are "very unlikely to be stationary" over long horizons, and candidly states the
retraining cadence itself "is... the subject of potential future research" rather than presenting a false
sense of a fully solved production design — consistent with this book's recurring pattern of stating open
problems plainly rather than glossing over them.

**Assumptions/limitations**: standard HMM methodology (already covered in depth in Ch.14) — no new statistical
technique, but a genuinely new and important empirical/interpretive finding (regime filtering's realistic
benefit profile) and a genuinely new statistical-validity caution (filtered-trade-count sample-size erosion).

**Relation to project objectives**: this chapter meaningfully updates how this project should evaluate its own
future regime-detection candidates (Q_HM14.2) — the correct evaluation axis likely includes drawdown/tail-risk
metrics as a primary, not secondary, success criterion, and any filtered-trade backtest must account for the
statistical-validity cost of the filtering itself (a new candidate, distinct from but related to the existing
effective-sample-size discipline). Both are logged below.

### Open questions — Chapter 31 update

- **Q_HM14.2 update**: refined, not resolved. A future MNQ regime/volatility filter's success criterion should
  explicitly include drawdown/tail-risk reduction as a primary axis, not only Sharpe/CAGR improvement — this
  chapter's own SPY result (large drawdown cut, modest Sharpe/CAGR change) suggests risk reduction may be the
  more realistic and appropriate benefit to expect and test for, whichever of the three named candidates
  (GARCH, Bayesian SV, HMM) is eventually tested.

### Candidate refinement log — Chapter 31 additions (continuing from 110)

- **#111**: when isolating a risk-management overlay's effect (e.g., a regime filter) for evaluation, pair it
  with a deliberately simple, already-understood base strategy rather than the project's best candidate
  mechanism — avoids confounding overlay-driven effects with base-strategy edge. Source: Ch.31's explicit
  experimental-design choice.
- **#112**: any backtest evaluating a trade-filtering risk overlay (regime filter or otherwise) must account
  for the statistical-validity cost of the filtering itself — removing trades from a backtest, even
  beneficially, reduces the effective sample size available to validate that the surviving trade set's
  performance is robust rather than a specific-historical-run artifact. Directly compounds with AFML Ch.4's
  effective-sample-size discipline (RESEARCH_RULES.md §0.5). Source: Ch.31's own explicit statistical-validity caution.

### Chapter 32 — Strategy Decay

The book's final chapter. Directly relevant regardless of instrument scope — a monitoring/statistics
technique, not a strategy, with no data-source or single-vs-multi-instrument dependency at all. Given full
treatment.

**Core ideas**: names the root cause of strategy decay plainly and correctly — systematic strategies exploit
statistical mispricings, and as more participants deploy similar strategies, "the mispricings give way to
price efficiency," eroding the edge down toward the level of transaction costs (a direct, concrete restatement
of RESEARCH_RULES.md §0.7's staleness-gate logic and the "microscopic alpha" framing already logged from AFML Ch.1 —
convergence, not new content). States the real practical difficulty plainly: distinguishing genuine edge decay
from a "temporary" bad patch is hard, especially for lower-frequency strategies with few trades (daily-bar
strategies "tend to have far fewer positively-expected trading bets"), directly consonant with this project's
own §0.7 "selectivity is the real comparative advantage" principle and its flip side (fewer trades also means
noisier interim performance readings).

**The tool — annualised rolling Sharpe ratio**: computed over a trailing fixed window (k=252 trading periods
for daily data — the project would need its own equivalent for 1-minute bars), scaled by √k, recalculated at
every new period once enough history has accumulated (explicitly **not** meaningful before a full year/k
periods have elapsed, since early-period ratios are inflated by small-sample variance artifacts — a concrete,
specific instance of the general small-sample caution already logged from Ch.29, candidate #109). A declining
or negative trailing Sharpe is the proposed retirement signal. Two honest limitations are stated directly by
the author, not glossed over: **(1)** Sharpe is a backward-looking indicator and captures nothing about
forward risks (regulatory change, infrastructure failure) — it is a necessary but not sufficient monitoring
tool; **(2)** Sharpe penalizes *upward* volatility symmetrically with downward volatility, and the author
explicitly warns that a large *positive* performance surprise is "just as dangerous" a signal as a negative
one, since it may indicate an unanticipated regime shift (e.g., new regulation) that must be understood, not
simply enjoyed — a genuinely useful, non-obvious reframing: **decay-monitoring should watch for any large
deviation from expected behavior, favorable or unfavorable, as an event demanding investigation**, not treat
positive surprises as unconditionally good news requiring no further scrutiny.

**Applied retrospectively to three of the book's own already-presented strategies** (all honestly re-examined,
not cherry-picked to flatter the tool): **(1)** the Kalman Filter TLT/IEI pairs trade (Ch.28) shows rolling
Sharpe swinging from >2.0 in 2011 down into negative territory by 2012, recovering back toward 2.0 by 2013 —
the author draws out a genuinely important, humbling point: **"how difficult it would have been at the end of
2012, in a live implementation, to determine if the strategy would need retiring"** given the long downward
Sharpe trend at that exact moment, before the subsequent recovery was visible. This is a direct, concrete
illustration of the real-time decision-making difficulty this tool only partially solves — a useful corrective
against assuming a monitoring metric removes the underlying judgment problem. **(2)** The ARNC/UNG
cointegration strategy (Ch.27, which never found a statistically significant cointegrating relationship in the
first place) shows rolling Sharpe collapsing from ~2.25 to -0.5 and staying there — interpreted as a clear
retirement signal, and the author goes further to **hypothesize a specific causal mechanism** for the decay
(Alcoa may have begun hedging its own natural-gas exposure directly, removing the very economic linkage the
strategy's thesis depended on) rather than stopping at "the Sharpe went down." This is a valuable, repeatable
discipline worth naming explicitly: **when a strategy decays, propose and (where possible) investigate a
specific causal hypothesis for why, not just document that decay occurred** — directly extending this
project's own §0.6 "name the loser" mechanism-first discipline into the decay-monitoring phase, not just the
initial-hypothesis phase. **(3)** The Sentdex defence-sector sentiment strategy (Ch.30) shows Sharpe declining
from >3.5 in early 2014 to 0.5-1.0 by early 2015, with the author noting the strategy's Sharpe converges to
roughly the SPY benchmark's own Sharpe from mid-2014 onward — reframed correctly as "little to be gained...
by investing in the strategy as opposed to buying and holding," a clean, specific way of stating "this no
longer beats a trivial baseline," which is a sharper, more falsifiable decay criterion than "the number went
down" (compare *against a benchmark's own rolling Sharpe*, not an absolute threshold).

**Assumptions/limitations**: the rolling Sharpe itself is simple, well-established, and correctly presented,
including its own stated weaknesses (backward-looking, symmetric penalty on upside volatility, requires a full
window before being meaningful). No novel statistical technique, but a directly actionable monitoring
methodology this project has not yet formally adopted for any future live/paper deployment phase.

**Relation to project objectives**: this is a concrete, low-cost, technique-agnostic candidate for this
project's own future Phase 11 (paper/live-parity validation) and beyond — an annualized (or appropriately
re-scaled for 1-minute-bar frequency) rolling Sharpe, benchmarked against both zero and a relevant passive
baseline, as a standing decay-monitoring signal for any strategy that reaches live deployment. Two refinements
beyond the book's own treatment are worth carrying forward: (a) the "investigate large positive surprises too,
not just negative ones" reframing, and (b) the "hypothesize a specific causal mechanism for decay, don't just
observe it" discipline, both logged as candidates. This chapter also gives a natural, concrete answer to a
question RESEARCH_RULES.md does not yet explicitly address: *how* would this project actually notice a live MNQ
strategy's edge eroding? The rolling Sharpe (rescaled appropriately for 1-minute-bar trading frequency, per
Ch.29's own periods-parameter adjustment for intraday data) is a reasonable, low-cost default answer, to be
formally adopted at whatever point this project reaches live/paper deployment design (Phase 11-12).

### Open questions / research opportunities — Chapter 32

- **Q_HM32.1**: at whatever point this project designs its own live/paper-trading monitoring system (Phase
  11-12), should an annualized (rescaled for MNQ's actual trading frequency) rolling Sharpe, benchmarked
  against both zero and a relevant passive baseline, be adopted as the standing decay-monitoring signal? A
  reasonable, low-cost default per this chapter, not yet a decision — to be revisited when that phase is
  actually reached.

### Candidate refinement log — Chapter 32 additions (continuing from 112)

- **#113**: when a live/paper-deployed strategy shows a large, unexpected *positive* performance deviation,
  investigate it with the same rigor as a negative one — it may signal an unanticipated regime shift that
  must be understood before being relied upon, not treated as unconditional good news. Source: Ch.32's
  explicit Sharpe-ratio-symmetry point.
- **#114**: when any future validated MNQ mechanism shows signs of performance decay (declining rolling
  Sharpe or equivalent), require a specific, investigated causal hypothesis for the decay (e.g., a structural/
  regime change, a competed-away edge, a data issue) before deciding to retire or continue the strategy — not
  just the observation that a metric declined. Directly extends RESEARCH_RULES.md §0.6's "name the loser" discipline
  into the ongoing-monitoring phase, not just initial hypothesis formation. Source: Ch.32's own worked ARNC/
  UNG example (hypothesizing Alcoa's own hedging as the specific decay mechanism).
- **#115**: benchmark any live/paper-deployed strategy's rolling Sharpe against a relevant passive baseline's
  own rolling Sharpe, not just against zero or a fixed threshold — "no longer beats a trivial baseline" is a
  sharper, more falsifiable decay criterion than an absolute cutoff. Source: Ch.32's Sentdex-strategy-vs-SPY
  comparison.

---

## Full-Book Synthesis — *Advanced Algorithmic Trading* (Halls-Moore)

Halls-Moore is now complete: all 32 chapters across 5 parts read and documented. This synthesis draws
together the book's overall shape, what it validates vs. refines vs. adds to RESEARCH_RULES.md, its distinctive
recurring patterns (both positive and cautionary), and its net contribution to the project relative to AFML
and MLAM, following the same synthesis format used for those two books.

### Overall shape

The book delivers on its own stated structure exactly as previewed in Ch.1: theoretical foundations (Parts
II-IV: Bayesian statistics, time series analysis, statistical ML) building toward practical application (Part
V: QSTrader-based strategies). Confirmed in practice: **Parts II-IV are substantially textbook-level
material**, appropriately read at the concise pace this project adopted for established methodology, with
genuine, non-redundant additions concentrated in specific topics AFML/MLAM did not cover (Bayesian
inference/MCMC, cointegration, Kalman filters, HMMs, SVMs) rather than spread evenly throughout. **Part V is
QSTrader-application-heavy as expected**, but proved considerably more valuable than the "mostly scaffolding"
expectation set at the book's start — roughly half its chapters (26, 29, 31, 32) delivered genuine, transferable
findings despite being built on infrastructure this project doesn't use, because their *methodological content*
(honesty about lookahead bias, class imbalance, decay monitoring, regime-filter evaluation criteria) was
separable from the QSTrader implementation it was wrapped in.

### The book's most important, recurring structural theme: scope navigation

Unlike AFML/MLAM, where multi-asset content was cleanly separable into a "structural mismatch" category (5
AFML/MLAM instances, all unambiguously inapplicable to single-instrument scope), Halls-Moore repeatedly forced
a harder, more nuanced scope question: **several of its most mathematically sophisticated techniques
(cointegration, Kalman-filtered hedge ratios) are historically and pedagogically developed almost exclusively
in multi-instrument contexts, without a clean single-instrument/multi-instrument dividing line.** This came to
a head at Ch.12 and required explicit owner input (Q_HM12.1) rather than unilateral resolution — the one
scope-defining decision in the entire five-book Phase 1 reading process so far that was correctly escalated
rather than assumed. The owner's answer (outright-MNQ-only, no multi-instrument or cross-instrument
cointegration/pairs strategies, with a narrow, future-validation-gated exception for an MNQ-internal
calendar-spread idea) now governs how Ch.13, 25, 27, 28, and 30's core applications are read: all confirmed
out of scope, contributing zero pursued strategies but a steady stream of transferable *methodological*
lessons instead. This is a durable, reusable interpretive lens for the two remaining books in the corpus
(Kevin Dave's two books) — check every strategy idea's instrument-count assumption explicitly before assuming
it transfers, rather than assuming single-instrument-by-default.

### A second recurring theme: uneven internal rigor, both within and across chapters

This book does not maintain uniform methodological rigor throughout, and this project's own reading process
caught it doing so on at least two occasions worth remembering as a general lesson about source evaluation:
- **Tension #4 (Ch.20)**: a chapter that correctly names time-series serial-correlation leakage as a reason
  random validation splitting is invalid, then implements exactly that invalid practice one section later
  without noticing the inconsistency.
- **A positive counter-example (Ch.29)**: a later chapter that correctly distinguishes an illustrative random
  split from the methodologically sound temporal split, explicitly stating which is which and using the
  correct one for its actual backtest.
The same author, writing the same book, got this specific methodological point wrong once and right once.
**The lesson this project should carry forward, independent of anything else in the book**: no source —
including this one, including future ones — earns blanket trust for methodological rigor merely by
demonstrating it correctly elsewhere. Each chapter, each worked example, each piece of example code must be
checked on its own terms. This is now a doubly-confirmed pattern (once within-book here, previously
cross-book via AFML/MLAM's own occasional gaps) and is logged as a standing practice, not merely a one-off
observation.

### What Halls-Moore validates in RESEARCH_RULES.md (raises confidence, requires no change)

- The realistic-costs-by-default philosophy (QSTrader's own design choice, Ch.24) directly matches RESEARCH_RULES.md
  §0.4's execution-honesty requirement.
- The staleness-gate logic (§0.7) is independently restated in the book's own words at Ch.32 ("mispricings
  give way to price efficiency... eroded... to the level of transaction costs").
- The "selectivity is the real comparative advantage" principle (§0.7) is echoed in Ch.32's observation that
  lower-frequency strategies have fewer positively-expected bets and thus noisier interim readings.
- The forward-only/no-lookahead discipline (§0.10) is independently reinforced by three separate, concrete
  worked examples across Ch.26-28 (a pipeline bug, a full-sample-calibration flaw, and a design that avoids
  it) — the clearest multi-angle validation of a single RESEARCH_RULES.md principle found in any one book so far.
- AFML's effective-sample-size discipline (§0.5, from Ch.4) gains a new, non-obvious extension via Ch.31: a
  trade-filtering risk overlay itself erodes effective sample size and must be accounted for, not just
  overlapping/concurrent labels.

### What Halls-Moore refines or adds genuinely new content

- **Regime/volatility-detection toolkit**: three named, now well-differentiated candidates (GARCH, Bayesian
  stochastic volatility, HMM) for a future Phase 6 mechanism, with a refined understanding that (a) GARCH is
  provisionally favored on compute/maturity grounds pending MNQ-specific testing, (b) HMM answers a
  qualitatively different question (discrete regime membership vs. continuous volatility) requiring its own
  decision about what the eventual mechanism needs, and (c) the realistic success criterion for any of these
  as a risk overlay is likely drawdown/tail-risk reduction, not Sharpe/CAGR improvement (Ch.31's central,
  non-obvious finding).
- **A new named bias category**: "methodology-availability hindsight bias" (Ch.26) — currently low-relevance
  to this project's own 2020-2025 corpus, but a reasoned, worthwhile addition to RESEARCH_RULES.md §0.7's checklist.
- **SVMs** as a genuinely new model class, with a concrete integration cost against AFML's calibrated-
  probability bet-sizing architecture if ever adopted for meta-labeling.
- **A decay-monitoring methodology** (annualized rolling Sharpe, Ch.32) this project has not yet formally
  adopted for any future live/paper deployment phase, together with two genuinely useful refinements (treat
  large positive surprises with the same scrutiny as negative ones; benchmark against a passive baseline's
  own rolling Sharpe, not an absolute threshold).
- **A speculative, single-instrument-applicable research idea** not present anywhere else in the corpus:
  normalized-bar-shape clustering plus an empirical follow-on/transition matrix (Ch.22) — explicitly logged
  at the same "untested hypothesis" status the book's own text gives it.
- Numerous smaller, directly reusable methodology items: the ACF/correlogram diagnostic, AIC/BIC/Ljung-Box
  for model selection, the squared-residuals heteroskedasticity check, OLS regression-direction asymmetry in
  cointegration testing, cross-implementation statistical-software caution, and a class-imbalance/confusion-
  matrix discipline with a serial-correlation-aware caution against naive rebalancing.

### What Halls-Moore does not change

No AFML or MLAM finding is contradicted or weakened by anything in this book. No RESEARCH_RULES.md constraint (capital/
risk workflow, corpus split, variant budget, source hierarchy) required revision. The one apparent tension
(Ch.20's Tension #4) is a caution about implementation practice, not a disagreement with the framework's own
already-correct position on purged/embargoed CV.

### Net candidate count and status

Halls-Moore contributed candidates **#79 through #115** (37 items) to the cumulative candidate-refinement log,
bringing the corpus-wide total to **115** (AFML #1-62, MLAM #63-78, Halls-Moore #79-115). Consistent with the
discipline maintained across all three books read so far, **none have been applied to RESEARCH_RULES.md** — per the
owner's standing instruction, framework changes are evaluated once, cumulatively, across the entire five-book
corpus, at the end of Phase 1, not book by book.

### Assessment of the book's place in RESEARCH_RULES.md's source hierarchy (§0.12)

Confirmed as a reasonable rank-5 placement ("trading system engineering references... how to build and
structure the system") — but with an important nuance the hierarchy's original one-line description doesn't
fully capture: this book's engineering/methodology content varies significantly in rigor from chapter to
chapter (see Tension #4 vs. Ch.29's counter-example above), so "rank 5" should be read as "a generally
reliable engineering reference, subject to the same per-instance verification this project already applies to
every other source" rather than "uniformly authoritative on implementation practice." This is a refinement to
how the hierarchy is *applied*, not a challenge to the hierarchy's ordering itself.

### Recommended next step

Phase 1 continues with the fourth book in the approved reading order, *Algo Trading Cheat Codes* (Kevin Dave)
— per RESEARCH_RULES.md §0.12, this and the final book (*Entry and Exit*) sit at rank 6 of the source hierarchy
("strategy and idea books... treated only as hypothesis generators, never as authorities"), a deliberately
different reading posture than the rank 4-5 treatment given to AFML, MLAM, and Halls-Moore: every entry, exit,
or indicator idea is a candidate to test, earning no special credibility from appearing in print.
