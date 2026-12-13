# Evaluation: Was ML1's Daily-Bar Design Appropriate Given the Project's Intraday-Leaning Objective?

**Requested by the owner after ML1's falsification, before any further work proceeds.** This is an honest
evaluation, not a foregone conclusion in either direction — the owner explicitly cautioned against assuming
intraday is better simply because it is closer to the project's deployment goal. Answered against two
questions: (1) was daily bars a defensible choice for ML1 specifically, and (2) does the project's own prior
evidence justify a further, intraday-resolution attempt, or should ML1's conclusion simply stand.

## 1. Was daily bars a defensible choice for ML1?

**Yes, on its own terms — but the choice was made by convention, not by an explicit weighing against the
project's own already-established design preference, and that gap is worth naming plainly.**

Reasons daily bars were reasonable: (a) methodological continuity with 9 of A–L's own daily-bar hypotheses,
enabling direct comparison; (b) the five feature families (trend, volatility regime, calendar/seasonality
especially) are naturally daily-or-longer-cadence concepts in the AFML/MLAM literature this project's Phase 1
read — regime-conditioning models in that literature are commonly daily-scale, unlike, say, order-flow
microstructure effects; (c) a 10-trading-day triple-barrier holding period is a tractable, interpretable
"regime" timescale.

**What was missed**: `reports/PHASE5_POWER_ANALYSIS.md` — this project's *own* prior research — already
concluded, explicitly and in writing, before ML1 was designed: *"where a mechanism can be legitimately tested
at a shorter horizon with a correspondingly larger sample... that test will carry more evidentiary weight per
unit of research effort than an equivalent daily-bar test with a few hundred signals."* ML1's pre-registration
never checked this existing, self-authored design preference against its own timeframe choice. That is a real
gap in this specific pre-registration's rigor, independent of whether the resulting conclusion turns out to
be right.

## 2. Is ML1's specific null result likely a genuine finding, or an artifact of low power?

**More likely genuine than a pure power artifact, for three specific reasons — stated as a judgment call, not
a certainty:**

1. ML1's sample (1,084 labeled events, 828–862 bets per configuration) is **3–6x larger** than the specific
   daily-bar samples the power analysis already flagged as underpowered (Hypotheses A/D/F: 159–352 daily
   signals, 31 for F). It is not directly covered by that analysis's own power table, but sits meaningfully
   above the range that produced 10–30% power for 10–15x-materiality effects.
2. **A genuinely underpowered result typically looks noisy and ambiguous** — wide confidence intervals,
   inconsistent signs across sub-analyses — not a clean, consistent sweep. ML1's finding was the opposite:
   MDA showed near-zero-to-negative importance for every one of ten features, and SFI showed *every single
   feature* at or below the majority-class baseline, with no exceptions. A true-but-weak underlying signal
   diluted by noise would plausibly leave at least one or two features somewhat above baseline; getting a
   clean sweep below baseline across all ten is more consistent with genuine absence of individually-useful
   signal in this specific feature set than with pure underpowering.
3. This reasoning is a judgment call, not proof — daily aggregation can genuinely destroy information that
   only exists at finer resolution (this project's own Phase 1 Tension #1, from AFML's own critique of
   time-bars, made exactly this general point, independent of ML1). A clean null at daily resolution does not
   verify the absence of a related effect that only manifests intraday.

## 3. Does this project have a real precedent for redesigning a mechanism from daily to intraday?

**Yes — directly, not by analogy.** Hypothesis G was explicitly redesigned from a daily-bar formulation
(candidate #147, surfaced from Hypothesis B) to an intraday (1-minute) one, with this project's own reasoning
recorded verbatim: *"informed directly by PHASE5_POWER_ANALYSIS.md's finding that daily-bar tests are
underpowered, and because the proposed mechanism... is itself a minutes-scale microstructure phenomenon,
arguably mistested at daily resolution in the first place"* (`PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §10).
That redesign was treated as a legitimate new trial, not an improper retry, and it produced this project's
largest, best-powered sample (170,600 events).

**The honest distinction that matters here**: G's mechanism (liquidity-provision shock absorption) had a
*specific, theoretical* reason to be minutes-scale — the compensation liquidity providers require for
absorbing an order-flow shock resolves over minutes by the mechanism's own definition, not as a matter of
convenience. **ML1's regime-conditioning mechanism does not have an equivalently strong, inherent tie to
intraday resolution** — regime effects (trend persistence conditional on volatility state) are legitimately,
commonly studied at daily-or-longer cadence in the same literature this project draws from. This is a
materially weaker case for "this was obviously mistested at daily resolution" than G's was. **This is not a
slam-dunk redesign case the way G's was — it is a genuinely open question, which is exactly why the owner was
right to ask rather than assume.**

## 4. What an intraday regime-conditioning attempt (if pursued) would actually require

Not a rerun of ML1's specification — a materially different research question, requiring real new design
work, not a parameter tweak:

- **Feature redefinition, not reuse**: trend/momentum over minutes (not 5/10/20 trading days), an intraday
  volatility regime measure, session-time-of-day in place of day-of-week/day-of-month (day-of-week/month are
  daily-cadence concepts with no natural 1-minute analogue), and either dropping FOMC-proximity or redefining
  it at intraday granularity around the announcement time itself.
- **A much shorter triple-barrier holding period** (minutes-to-hours, not 10 trading days), with `pt_mult`/
  `sl_mult` re-derived from intraday volatility, not the daily estimate used in ML1.
- **A much larger sample** — likely tens of thousands of events, matching G's (170,600) or L's (3,625) scale,
  giving genuinely higher statistical power than ML1 had, addressing the standing power concern directly
  rather than assuming it away.
- **Its own full pre-registration and, per RESEARCH_RULES.md §5.7, its own explicit sign-off** before any
  implementation — this is comparable in scope to ML1 itself, not a small follow-up.

## 5. Recommendation — a decision point, not a default next step

**ML1's own conclusion should stand as reported**: a valid, disciplined, multi-method-corroborated negative
finding about daily-bar regime-conditioning specifically, not retracted or weakened by this evaluation.

**Whether to pursue an intraday-resolution regime-conditioning attempt is a genuine, open decision**, not a
foregone "yes" — unlike G's case, the mechanism-level justification for intraday is weaker here, so this
would need to be justified primarily on power/evidentiary-weight grounds (per the project's own §60-98 power
analysis conclusion) rather than a mechanism-level "this was mistested" argument. Given the real engineering
scope (comparable to ML1's own build) and RESEARCH_RULES.md's "before any major direction change" requirement, this
is presented here as an evaluated option for the owner's decision, not started unilaterally — consistent with
how ML1 itself began as a proposal, not an assumption.
