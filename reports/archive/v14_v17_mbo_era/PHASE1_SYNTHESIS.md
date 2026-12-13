# Phase 1 — End-of-Phase Comprehensive Synthesis

**Status:** Phase 1 (deep book study) is now complete. This document is the final Phase 1 deliverable required
by RESEARCH_RULES.md §4: it integrates all five books' findings, gives each of the five formal Tensions an explicit
disposition, triages the full 146-item candidate-refinement log into concrete dispositions, and sets Phase 2's
priorities. Per the owner's standing instruction, framework evaluation happens once, cumulatively, here — not
piecemeal during the book-by-book reading. **Writing this document required no separate sign-off** (a direct
continuation of the already-approved Phase 1 reading task, per RESEARCH_RULES.md §5.7). Section 5's 12 recommended
edits were held, unapplied, for five sessions awaiting explicit owner confirmation, consistent with how every
other framework-level decision point in this project has been handled (Q_HM12.1, the v15.1 Capital Scaling
Path integration) — **the owner reviewed all 12 on 2026-08-02, approving 11 as proposed and amending 1; all 12
are now APPLIED to RESEARCH_RULES.md as v15.2.** See Section 5 for the per-item disposition and the REVISION LOG entry
in RESEARCH_RULES.md itself.

Full supporting detail for every item cited here lives in `PHASE1_KNOWLEDGE_MAP.md` (the living cross-book
log) and the five per-book notes files (`PHASE1_AFML_NOTES.md`, `PHASE1_MLAM_NOTES.md`,
`PHASE1_HALLSMOORE_NOTES.md`, `PHASE1_CHEATCODES_NOTES.md`, `PHASE1_ENTRYEXIT_NOTES.md`). This document does
not repeat that detail — it organizes and decides.

---

## 1. What was read, and the source hierarchy in retrospect

All five books in RESEARCH_RULES.md §2's v15.0 primary corpus were read cover to cover, each with full chapter-level
notes and a full-book synthesis: *Advances in Financial Machine Learning* (AFML, 393pp/22ch), *Machine
Learning for Asset Managers* (MLAM, 152pp/8ch+2app), *Advanced Algorithmic Trading* (Halls-Moore, 517pp/32ch),
*Algo Trading Cheat Codes* (186pp/10ch), *Entry and Exit: Confessions of a Champion Trader* (214pp/54
entries/exits). Total: 146 candidate refinements logged, 5 formal Tensions, 16 numbered Convergences plus
several unnumbered ones, 5 "structural mismatch" instances, dozens of open questions (Q-numbered). None of
this was applied to RESEARCH_RULES.md during the reading itself, per the owner's explicit instruction.

**RESEARCH_RULES.md §0.12's six-rank source hierarchy held up well in practice, with one refinement worth noting.**
AFML and MLAM (ranks 3–4) delivered the corpus's only two genuine Tensions with RESEARCH_RULES.md's own assumptions
(#1, #3) and the large majority of directly reusable methodology (concurrency/uniqueness machinery, purged
CV, PBO/CPCV, DSR, ONC/clustered feature importance). Halls-Moore (rank 5) delivered strong Parts II–III
statistics content but also the corpus's clearest demonstration that even a careful, technically competent
source can be internally inconsistent chapter-to-chapter (Tension #4, and its own positive counter-example two
chapters later at Ch.29) — the hierarchy's rank-5 placement should be read as "trust the engineering patterns,
verify every code example on its own terms," not "trust the whole book uniformly." Davey's two books (rank 6)
were, exactly as designed, pure hypothesis generators with zero standalone evidentiary weight — and produced
the single sharpest illustration of why that rank exists at all: **Tension #5**, where the same author's two
books directly contradict each other on time-based exits. The refinement worth stating explicitly: rank is a
property of a *source*, but trust must be evaluated per *claim*, not inherited uniformly from a book's rank or
even from a single chapter's demonstrated rigor elsewhere in the same book. This is now a demonstrated,
three-times-independently-observed pattern (Halls-Moore Ch.20 vs. itself; Halls-Moore Ch.20 vs. Ch.29; Davey's
two books vs. each other), not a one-off caution — logged as a candidate addition to §0.12 in Section 5 below.

---

## 2. The five Tensions — final disposition

**Tension #1 (AFML Ch.2 — time bars vs. RESEARCH_RULES.md's OHLCV default).** ***RESOLVED, 2026-08-02 (Phase 2)*** —
see `reports/PHASE2_TENSION1_BAR_CONSTRUCTION.md` for the full bounded empirical test, run after this section
was first drafted. A 20-day, regime-diverse 2020 sample (calm/COVID-crash/recovery/calm — the only year both
the OHLCV and MBO corpora overlap) built volume and dollar bars from MBO trade tapes, calibrated to the same
bar count as each day's actual OHLCV time bars, and ran AFML's own suggested battery (serial correlation,
variance-of-variances, Jarque-Bera normality). **Result: mixed, partial support for AFML's claim.**
Volume/dollar bars showed materially better return normality (time bars reject Jarque-Bera normality on 100%
of the 20 days; volume/dollar bars on 40-45%) but no clear improvement in serial correlation or variance
stability (volume bars marginally better than time bars on both metrics, dollar bars marginally worse) — and
on the single most extreme day in the sample (2020-03-09, the start of the COVID crash), volume/dollar bars
showed *higher* autocorrelation than time bars, the opposite of the claimed pattern, on exactly the regime
where the advantage would matter most for live trading. **Disposition: OHLCV remains the default**, per
RESEARCH_RULES.md §0.3's own "demonstrated value" bar — the evidence found is real but does not clear that bar for a
wholesale default change. Building volume/dollar bars for a specific future mechanism that depends on
approximately-normal returns is now a documented, evidence-backed exception under §0.3's existing case-by-case
standard, not a new default.

**Tension #2 (AFML Ch.1 — multi-person "meta-strategy" organizational model vs. solo project).** Low stakes,
already effectively resolved: the organizational prescription doesn't transfer, but the underlying discipline
it protects (undisciplined backtest-feedback iteration) already has a substitute in this project's
pre-registration + variant-budget + one-shot-holdout discipline. No further action needed.

**Tension #3 (AFML Ch.11 — MNQ-only scope vs. AFML's stated view that single-security strategies are usually
false discoveries).** *Resolved here, explicitly, per source-hierarchy rank 1 (this project's own scope
decisions and reasoning outrank a rank-4 source's general methodological preference).* The owner has already
made a direct, explicit scope decision on this exact question (Q_HM12.1, 2026-08-02): the framework stays
outright-MNQ-only, full stop. AFML's recommendation to validate across an asset universe is sound advice *for
the goal of maximizing false-discovery robustness in general* — but this project's scope is not something
Phase 1 reading authority can override; it is a standing, owner-set boundary. The correct response, per the
two candidate options logged at the time, is **option 2, not option 1**: accept MNQ-only scope as a known,
honestly-reported limitation, and do not claim cross-regime corpus diversity (2020 COVID crash, 2021 trend,
2022 bear, 2023–24 recovery) as a *substitute* for cross-instrument robustness — Convergence #8's own caution
already established these are different robustness axes, not interchangeable ones. **What this project does
instead, to partially compensate**: (a) mechanism-first "name the loser" is non-negotiable (§0.6) — a strategy
without a stated, falsifiable causal story is rejected regardless of backtest quality, which is a stronger bar
than pure statistical validation on a wider universe would impose by itself; (b) the full anti-overfitting
toolkit (PBO/CSCV, CPCV, DSR, purged/embargoed CV) is mandatory precisely because single-instrument validation
has less structural robustness to lean on; (c) the 2025 one-shot holdout and regime-by-regime reporting
(§0.8) are the closest available substitute for out-of-universe testing this project has. **This must be
stated plainly in any final validation report** (per §1's "truth over success" mandate) as an accepted scope
limitation, not silently normalized. Recommended as a short, explicit addition to RESEARCH_RULES.md — see Section 5.

**Tension #4 (Halls-Moore Ch.20 — correctly names time-series leakage, then implements unpurged k-fold CV one
section later).** Does not weaken RESEARCH_RULES.md §0.5's existing purged/embargoed-CV requirement — if anything it
strengthens the case for treating that rule as a **mandatory code-review checklist item**, not a
background assumption anyone (including this project's own future code) might casually violate. Disposition:
adopt as a standing engineering practice (Section 5) — any train/test split written for this project must be
checked against this specific failure mode before being trusted, regardless of how "obviously correct" the
surrounding code looks.

**Tension #5 (Davey's own two books — Cheat Codes Ch.8's 567,000-backtest finding that time-based exits
underperform stop-and-reverse, vs. Entry and Exit's Exit #3 calling a time-based exit his "absolute
favorite").** Not resolvable from either source alone — both are rank-6, unverified claims. **Disposition:
Phase 5/7 hypothesis, tested head-to-head on MNQ if/when a validated entry mechanism reaches the exit-design
stage** — neither claim earns any preference over the other going in. This Tension's real value is
methodological, not substantive: it is the strongest evidence in the whole corpus for why source rank alone,
even repeated exposure to the same practitioner across two books, never substitutes for this project's own
testing (see Section 1's refinement).

---

## 3. Structural mismatches — confirmed out of scope, not revisited

Five clean "structural mismatch" instances (AFML Ch.10 continuous position sizing, AFML Ch.16 HRP, AFML Ch.21
quantum/brute-force portfolio optimization, MLAM Ch.2 covariance-matrix denoising, MLAM Ch.7 NCO) plus Halls-
Moore's cointegration/Kalman-filter pairs-trading material (Ch.12, 13, 25, 27, 28, 30) share one property: the
material is well-evidenced and correctly presented, but requires either a multi-instrument structure or a
capital regime this project does not have. None of these require further Phase 1 action. Two speculative,
narrow reinterpretations remain logged as legitimate future candidates, not current work: an MNQ-internal
calendar-spread variant (candidate #92, per Q_HM12.1's explicit "not categorically excluded" carve-out) and a
Marcenko-Pastur-based denoising of an eventual MNQ feature-correlation matrix (Q_MLAM2.1, conditional on Phase
3 producing a sufficiently large, collinear feature set). Both require their own future validation and
approval exactly like any other candidate mechanism — nothing here is a standing green light.

---

## 4. Cross-cutting methodological throughlines worth naming explicitly

Several findings recurred across multiple, independent chapters/books rather than appearing once — these are
higher-confidence than any single-source finding and are the strongest candidates for actual RESEARCH_RULES.md
adoption (Section 5):

- **Three complementary, non-overlapping anti-overfitting tools** (AFML Ch.11/12/13): PBO/CSCV *detects*
  overfitting after the fact; CPCV *reduces* estimate variance for a single strategy; synthetic-data OTR
  derivation *avoids* one overfitting source at the root by never backtesting the exit threshold historically.
  Use all three, not one instead of another.
- **Three Laws of Backtesting**, built deliberately across three separate AFML chapters (Ch.8 "backtesting is
  not a research tool," Ch.11 "researching under a backtest's influence is like drinking and driving," Ch.14
  "report every trial or DSR cannot be computed") — a single escalating argument, not three unrelated
  citations.
- **Effective, not raw, sample size** is now grounded by two independent, complementary mechanisms, not one:
  AFML Ch.4's concurrency/average-uniqueness bookkeeping (overlapping labels) and MLAM Ch.8's ONC-based
  effective-trial-count clustering (correlated trials/backtest variants). Both are needed; neither substitutes
  for the other.
- **Regime-by-regime reporting is proven necessary, not just good practice** — converged on independently by
  AFML (implicitly, via CPCV/PBO), Halls-Moore Ch.11 (a concrete ARIMA fit passing Ljung-Box only because the
  evaluation window excluded 2007–08 volatility clustering), and Halls-Moore Ch.12 (unit-root tests losing
  power across regime changes, via an entirely different mechanism). Three independent lines of evidence, two
  different books, converging on the same conclusion.
- **Trade-filtering/selection reduces effective sample size and must be accounted for as its own statistical
  cost, not treated as a free improvement** — independently observed via AFML Ch.4's formal machinery,
  Halls-Moore Ch.31's HMM regime filter, and Cheat Codes Ch.7's 200,000-backtest trend-filter study. Three
  independent sources, three different techniques, same underlying caution.
- **A risk/regime overlay's correct success criterion is drawdown/tail-risk reduction, not Sharpe or profit
  improvement** — independently found by Cheat Codes Ch.6 (four ad hoc overlays on crude oil) and Halls-Moore
  Ch.31 (a rigorous HMM regime filter on SPY), via completely different techniques and datasets. A future Phase
  6/8 regime-filter evaluation that only checks for Sharpe gains would be checking the wrong thing.
- **Forward-only/no-lookahead discipline failure modes are not one thing** — the corpus surfaced at least four
  structurally distinct ways this discipline can be violated even by careful authors: an off-by-one pipeline
  misalignment (Halls-Moore Ch.26), in-sample full-window parameter calibration (Halls-Moore Ch.27, the
  author's own "grossly exaggerating" admission), naive unpurged k-fold CV on serially correlated data (Tension
  #4), and smoothing (vs. filtering) applied inside what should be a live decision path (Halls-Moore Ch.13,
  candidate #93). Each needs its own explicit check — "we didn't use future data" is not one test, it's at
  least four.

---

## 5. Recommended RESEARCH_RULES.md edits — owner-reviewed 2026-08-02, APPLIED as RESEARCH_RULES.md v15.2

These are the candidates, out of 146, judged to meet a high bar: technique-agnostic (apply regardless of which
modeling approach Phase 5+ eventually validates), not themselves a research finding requiring MNQ-specific
testing first, and either already implicit in RESEARCH_RULES.md (making the edit a clarification, not a new
commitment) or a genuine gap with cross-book corroboration. Each is stated as a specific, minimal proposed
edit.

**Owner decision (2026-08-02): items 1–10 and 12 approved as proposed; item 11 amended.** All 12 are now
applied to RESEARCH_RULES.md as v15.2 — see the REVISION LOG entry and each section cited below (all edits are
marked "added v15.2" inline in RESEARCH_RULES.md for traceability). This is the first time in Phase 1/2 that a
framework revision was built from proposed-and-reviewed candidates rather than owner-authored text directly
— the review-then-apply pattern worked as intended.

1. **APPLIED.** §0.5, clarify purged/embargoed CV covers hyperparameter search, not just final evaluation.
   Source: AFML Ch.9 (candidate #22).
2. **APPLIED.** §0.5, add: PSR is a mandatory intermediate step before DSR, not DSR reported alone. PSR
   corrects for non-Normality/short samples; DSR adds the multiple-testing correction on top — reporting DSR
   alone would obscure which correction is doing the work. Source: AFML Ch.14 (candidate #38).
3. **APPLIED.** §0.5/§0.7, adopt "bets" (uninterrupted same-side sequences), not raw trade count, as the
   standard sample-size/frequency unit for any significance test or frequency-dependent calculation. Source:
   AFML Ch.14 (candidate #39, Q14.2).
4. **APPLIED.** §0.5, name PBO/CSCV, CPCV, and synthetic-data OTR derivation explicitly as three complementary
   (not substitutable) anti-overfitting tools — detect / reduce-variance / avoid-at-source. Source: AFML
   Ch.11-13, cumulative (candidate #36, Section 4 above).
5. **APPLIED.** §0.5, add the effective-trial-count clarification: DSR's required trial count and trial-variance
   inputs should be computed via ONC clustering of trials' own return-series correlation matrix (not raw trial
   count), per MLAM Ch.8 — this directly resolves AFML's own previously-open Q14.1. Requires the variant-budget
   tracker to record each trial's full return series, not just a summary statistic (already built this way,
   `engine/variant_budget.py`, Phase 2). Source: MLAM Ch.8 (candidates #76-78).
6. **APPLIED.** §0.7 named-bias checklist, add two new named biases: "methodology-availability hindsight bias"
   (using a technique on historical data predating its invention — currently low-relevance since all five
   books' methods predate this project's 2020-2025 corpus, but worth having named) and the "intrinsic event"
   threshold-robustness check (verify a threshold-based feature's detected-event frequency is stable under
   reasonable threshold perturbation, not just for one specific feature). Sources: Halls-Moore Ch.26 (candidate
   #103), AFML Ch.22 (candidate #62/Q22.2).
7. **APPLIED.** §0.7, any train/test split must be explicitly checked against the specific failure mode of
   Tension #4 (correctly naming a leakage risk in prose, then implementing an unpurged split anyway) as a
   standing code-review item, not assumed correct because the surrounding reasoning looks sound. Source:
   Halls-Moore Ch.20 (candidate #99), reinforced by Tension #4's disposition in Section 2 above.
8. **APPLIED.** §1, an explicit, short statement of Tension #3's resolution (Section 2 above): this project's
   MNQ-only scope is a deliberate, owner-set boundary, not an oversight; it is accepted as a known
   validation-robustness limitation to be stated plainly in any final report, compensated for (not eliminated)
   by mandatory mechanism-transparency, the full anti-overfitting toolkit, and the one-shot holdout — not
   treated as resolved or a non-issue. (Placed in §1, not §0.7, on review — it's a scope statement about the
   project's own objective, closer in kind to §1's other honesty requirements.)
9. **APPLIED.** §0.12, add one sentence: source-hierarchy rank is a property of a source, but trust must still
   be evaluated per claim — demonstrated three times independently in this corpus (Halls-Moore
   self-contradicting within one chapter, Halls-Moore self-contradicting across two chapters, Davey
   self-contradicting across two books) — a rank-5 or rank-6 source's internal consistency must never be
   assumed just because one part of it checked out. Source: Section 1 above, Tensions #4 and #5, cumulative.
10. **APPLIED.** §0.1, note `binHR` (implied precision needed for a target Sharpe ratio, given exit thresholds
    and bet frequency) as a standard Phase 4/5 early screening tool, using the account's own affordability-capped
    stop distance as the fixed input — a concrete, ready-to-use viability check for any candidate mechanism
    before deeper validation effort is spent on it. Source: AFML Ch.15 (candidate #41).
11. **APPLIED AS AMENDED BY OWNER (2026-08-02).** Original proposal: §0.8, cite CPCV as a Phase 2/10 candidate
    upgrade generating a path distribution within the 2020-23 development block rather than one single
    walk-forward path. **Owner's amendment, applied instead**: CPCV is a *supplementary* validation tool
    alongside the existing walk-forward path, never a replacement for it — the framework's core chronological,
    walk-forward validation philosophy stays primary; CPCV adds an additional purged-path distribution on top,
    and the 2025 holdout remains untouched exactly as designed either way. Reason given: "CPCV is a valuable
    additional statistical validation tool, but it should complement—not replace—the framework's core
    chronological out-of-sample validation philosophy." Source: AFML Ch.12 (candidate #32).
12. **APPLIED.** §0.7, pre-registration discipline explicitly covers risk-management rules themselves, not
    just entry/exit signals — risk overlays must be specified before backtesting, never added retroactively
    after seeing results. Source: Cheat Codes Ch.6 (candidate #122).

Items *not* recommended for RESEARCH_RULES.md edits, and why: the bulk of the 146-item log (roughly 100+ items) are
either (a) Phase 4/5+ hypothesis-generation candidates that belong in the research log, not the framework
document, until independently tested (entropy-momentum conditioning, day-of-week effects, ATR floor/ceiling
stop sizing, symmetric entry-logic preference, the random-entry-control validation technique, etc.) — RESEARCH_RULES.md
states principles and constraints, not a running hypothesis backlog; (b) conditional/speculative items gated on
a future project stage that hasn't been reached (continuous position sizing, HRP/NCO, quantum computing,
multi-classifier ensembles) — correctly left as open questions, not premature framework commitments, per
§0.13's anti-premature-complexity discipline; or (c) already fully captured by existing RESEARCH_RULES.md language with
no material gap (e.g., the general variant-budget/staleness-gate/name-the-loser convergences, which validate
existing text rather than refine it).

---

## 6. Candidate-refinement log — full disposition summary

The complete, numbered detail for all 146 items remains in `PHASE1_KNOWLEDGE_MAP.md` and the five per-book
notes files; this section states where each *group* landed, so nothing from the reading is silently dropped.

| Disposition | Approx. count | Examples | Where it lives going forward |
|---|---|---|---|
| Recommended RESEARCH_RULES.md edit (Section 5) | 12 | Purged CV scope, PSR-before-DSR, "bets" unit, three anti-overfitting tools, ONC trial-count, two new named biases, Tension #4/#5 dispositions, `binHR` screening, CPCV citation (owner-amended to supplementary-only), risk-rule pre-registration | **APPLIED as RESEARCH_RULES.md v15.2 (2026-08-02)** |
| Phase 2 concrete audit/design task | ~15 (2 done: schema/roll audit, Tension #1's bar-type test) | FFD(d)/ADF on MNQ's own series, Corwin-Schultz on existing High/Low columns, purge/embargo mapped onto walk-forward split, variant-budget tracker recording full return series, CUSUM/SADF/HMM empirical regime-boundary check vs. the corpus's narrative regime labels | `PHASE1_KNOWLEDGE_MAP.md` research-opportunity log; promoted to Phase 2 task list below |
| Phase 3+ engineering/methodology, conditional on reaching that stage | ~20 | MDI/MDA/SFI triad, Clustered Feature Importance pipeline, trend-scanning as a labeling alternative, ONC on a feature-correlation matrix, triple-barrier same-bar collision resolution, log-uniform hyperparameter search, `neg_log_loss` vs. `accuracy` (pending Q9.2) | Per-book notes files, referenced when Phase 3/5 design begins |
| Phase 4/5+ hypothesis-generation candidate (untested, no special status) | ~70 | The large majority of Davey's 62 combined ideas, entropy-momentum/black-swan hypotheses, structural-break "slow regime recognizer" named-loser mechanism, day-of-week/time-of-day patterns (all explicitly staleness-gated), symmetric-entry design guideline, asymmetric re-entry delay, rolling-drawdown circuit breaker, ATR floor/ceiling stop sizing | `PHASE1_KNOWLEDGE_MAP.md` + per-book notes; feeds Phase 4's prioritization exercise directly |
| Rejected / scope-disqualified | 2 | Cheat Codes Ch.8's no-stop-loss finding (candidate #127, violates §0.1's mandatory bounded risk); cross-instrument pairs trading in any form (Q_HM12.1) | Logged with explicit caveat, not deleted, to prevent future re-discovery/misapplication |
| Speculative / low-priority / indefinitely deferred | ~15 | HRP/NCO/quantum computing (structural mismatches), radial-kernel SVM locality, VAEs/GANs/self-organizing maps, bar-shape clustering + transition matrix (in-sample-only by its own book's admission) | `PHASE1_KNOWLEDGE_MAP.md`, revisited only if a concrete future need arises, per §0.13 |
| Already fully captured by existing RESEARCH_RULES.md text (pure Convergence) | ~15 | Name-the-loser, staleness gate, triple-barrier as §0.1/§0.2's exit structure, effective-sample-size principle (pre-AFML-Ch.4-detail), out-of-sample discipline, realistic-cost-by-default | No action — confirms existing language is faithful to the sources it was written from |

---

## 7. Phase 2 priority recommendation

**Phase 1 is complete. Phase 2 (corpus audit + OHLCV schema/roll validation + split design + variant budget)
is next**, exactly as RESEARCH_RULES.md §4's pipeline specifies — this is not a new judgment call, it is the framework's
own stated next step now that its precondition (Phase 1) is satisfied.

Within Phase 2, in priority order, and why:

1. **DONE (2026-08-02).** The blocking schema/roll audit RESEARCH_RULES.md §0.3 already flags as required before any
   bar is trusted: bar timestamp convention (open or close?), whether files bundle multiple contract months,
   session/holiday calendar coverage. See `reports/PHASE2_OHLCV_CORPUS_AUDIT.md` — all three answered with this
   project's own evidence (ts_event = bar open; every file bundles multiple contract months + calendar spreads,
   now filterable via the existing `engine/instruments.py` logic; calendar coverage clean, 0 unexplained gaps in
   6 years). An OHLCV-native front-month resolver was also built and validated (24 clean quarterly rolls, 0
   anomalies across 1,868 trading days) as the direct, necessary consequence of the bundling finding.
2. **DONE (2026-08-02).** Tension #1's bounded empirical test (construct MBO-derived volume/dollar bars for a
   subset of days, run AFML's own bar-quality validation battery against the OHLCV time-bar series on MNQ
   itself) — see `reports/PHASE2_TENSION1_BAR_CONSTRUCTION.md` and Section 2 above. Result: mixed, partial
   support for AFML's claim (materially better normality, no improvement in serial correlation/variance
   stability, worse on the single most extreme sampled day). OHLCV remains the default; Tension #1 is resolved.
3. **DONE (2026-08-02).** Purge/embargo mapped onto the walk-forward corpus split (not the k-fold shape AFML's
   own examples assume), and a variant-budget tracker built to record each trial's full return series (not
   just a count). See `reports/PHASE2_SPLIT_DESIGN_AND_VARIANT_BUDGET.md`,
   `engine/features/purged_cv.py`, `engine/variant_budget.py` — validated against the actual corpus dates
   (3 walk-forward folds, 2020-2023; clean purge/embargo mechanics at all three chronological boundaries,
   including the 2025 holdout).
4. **DONE (2026-08-02).** Variant budget declared: **45 trials** for the Phase 5-9 research cycle, reasoned
   from the ~70-item Phase 4/5 hypothesis log (Section 6) collapsed to ~20-25 distinct mechanism families, plus
   a follow-up allowance and a reserve for mechanisms not yet catalogued — stated explicitly as engineering
   judgement (§6, category 3), not a statistically derived figure, and revisable once Phase 4's actual
   prioritization pass triages the catalog. Recorded in `config/project_config.yaml`.
5. **DONE (2026-08-02).** The cheap, high-value empirical checks flagged repeatedly across Phase 1: FFD(d)/ADF
   stationarity test on MNQ's own close series (both daily and native 1-minute); Corwin-Schultz estimator on
   existing High/Low columns; CUSUM filter + a bounded rolling-ADF explosiveness diagnostic (explicitly NOT the
   full SADF/QADF/CADF machinery, honestly labeled as such) against the corpus's narrative regime labels. See
   `reports/PHASE2_FFD_CORWINSCHULTZ_REGIME.md`. Headline results: MNQ qualitatively replicates AFML's
   stationarity-with-memory-preservation finding (d=0.2 at 1-minute retains 99.92% correlation — stronger than
   AFML's own headline figures); Corwin-Schultz is NOT a reliable standalone MNQ spread feature at daily
   resolution (implausibly large estimates) and is compromised at 1-minute by bar-emission sparsity; the COVID
   crash is empirically confirmed as the corpus's most extreme structural-break period, AND a previously-unflagged
   gap was found — RESEARCH_RULES.md §0.8's regime language doesn't cover 2025 at all, and a real, statistically notable
   instability episode was detected in Q1 2025 with no current label or explanation. **Phase 2 is now fully
   closed** — every item in this priority list is done.

---

## 8. What Phase 1 did not settle, and should not be assumed settled

For honesty (§1, §6): this synthesis organizes and disposes of what five books' worth of reading produced, but
it does not itself constitute empirical validation of anything. Every Phase 4/5+ hypothesis in Section 6's
table is exactly that — a hypothesis, sourced from books ranked 3 through 6 in this project's own hierarchy,
none yet tested against MNQ. The recommended RESEARCH_RULES.md edits in Section 5 are methodology/documentation
clarifications and cross-corpus-corroborated discipline additions — none of them constitute or imply a finding
about whether a profitable MNQ strategy exists. That question remains completely open, exactly where it was
before Phase 1 began, and will only be answered by Phase 5 onward.
