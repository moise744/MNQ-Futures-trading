# Evaluation: Is a Full Intraday-Native ML Redesign (Tier 2) Justified Now?

**Requested by the owner**: with ML1 and ML2 both falsified, evaluate whether a full intraday-native ML
investigation — not just the narrow feature-measurement fix ML2 tested — answers a genuinely unresolved
question, or represents another speculative attempt. Explicitly instructed not to assume intraday will work,
and not to assume it should be pursued simply because daily-oriented attempts failed. This document is that
evaluation. **Nothing is executed here — this is analysis, ending in a recommendation and decision point.**

## 1. What question is actually being asked, and what's already been answered

Two prior documents already addressed adjacent questions and must not be re-litigated from scratch:

- `PHASE5_ML1_TIMEFRAME_EVALUATION.md` asked: *should the regime-conditioning mechanism itself operate at
  intraday scale* (a different labeling horizon, minutes-to-hours holding). **Found the case weak**: unlike
  Hypothesis G's mechanism (inherently, theoretically tied to minutes-scale microstructure), regime-
  conditioning is legitimately daily-or-longer-cadence in the same literature this project draws from. Not
  a slam-dunk case for redesign.
- `PHASE5_ML2_AGGREGATION_EVALUATION_AND_PROPOSAL.md` asked: *did daily aggregation destroy information the
  existing daily-scale features needed* (a measurement-quality question, deliberately separated from the
  timescale question above). Found concrete evidence for exactly 2 of 10 features, proposed and the owner
  approved a narrow Tier 1 fix, explicitly declining Tier 2 (full redesign) as not recommended at that time.

**This evaluation's actual job**: given that ML2 has now run and produced a result, does that result — not
speculation, the *actual* result — change the Tier 2 calculus. This is condition 4 of the reopening
criteria (`PHASE5_PROGRAM_CLOSING_REPORT.md` §8: "new evidence... that changes the expected information
gain relative to cost"), applied honestly to the one thing that's actually new since the last evaluation.

## 2. Does ML2's result strengthen the case for Tier 2? A quantitative look, not a vibe check

ML2 replaced 2 of 10 features with intraday-derived equivalents, holding labeling, holding period, model,
CV, and decision rule exactly fixed. Result:

| | ML1 | ML2 | Change |
|---|---|---|---|
| Mean return | +6.53 pts/bet | +13.02 pts/bet | ~2.0x |
| SR (ann.) | 0.256 | 0.514 | ~2.0x |
| DSR (raw N=8) | 0.5683 | 0.6086 | +0.040 |
| DSR (dedup N=4) | 0.5976 | 0.6706 | +0.073 |
| Required | — | 0.95 | — |

**The point estimate doubled. DSR moved by only 0.04–0.07 on a scale that needs to close a ~0.28–0.35 gap
to reach 0.95.** This is the central quantitative fact this evaluation turns on: DSR is not linear in mean
return — it also depends on dispersion, skew/kurtosis, and sample size, and a 2x improvement in the point
estimate producing under a tenth of the needed DSR movement is a **shallow gradient**, not a promising
trajectory. If the same rate of improvement continued linearly with "more intraday-native-ness" — a
generous, unproven assumption — closing the remaining gap would require roughly another 4–8x improvement in
mean return from the *remaining* 8 features (only 2 of 10 were touched), which is a much larger ask than
what two already-well-motivated feature replacements delivered. There is no evidence in this project's own
data that such an improvement is available; extrapolating that it is would be exactly the "keep trying,
hoping for a different draw" pattern `PHASE5_ML2_AGGREGATION_EVALUATION_AND_PROPOSAL.md` itself named and
avoided by design.

**SFI is the other relevant fact, unchanged in kind between ML1 and ML2**: every single feature, including
both replaced ones, still scores at or below the 0.4613 majority-class baseline standalone. Better
measurement raised MDA (out-of-fold, joint-model marginal contribution) but did not make any individual
input informative on its own. This is consistent with a genuinely weak joint effect that measurement
quality alone does not rescue — not with an underpowered signal waiting to be uncovered by finer data.

**Conclusion on this point: ML2's result does not provide a strong evidentiary basis for Tier 2.** It
confirms measurement quality was a real, non-trivial factor (worth having checked — Tier 1 was the right
call) without showing that fixing measurement further would plausibly cross the statistical bar.

## 3. The mechanism-timescale question is exactly where ML1_TIMEFRAME_EVALUATION left it

ML2 was deliberately designed to hold labeling and holding period fixed — it isolates measurement quality,
not mechanism timescale, by construction (confirmed via the runtime label-distribution sanity check: ML2's
1,084 events exactly match ML1's). **Nothing about whether regime-conditioning itself works better at
intraday scale has been tested since the original weak-case finding.** A full intraday-native redesign
would, for the first time, actually test that question — but the prior evaluation's reasoning for why the
case is weak (regime effects are legitimately daily-or-longer-cadence in this project's own source
literature, unlike Hypothesis G's inherent microstructure tie) is untouched by anything ML2 produced. There
is no new argument, from ML2 or otherwise, for why regime-conditioning specifically should now be expected
to work better at intraday scale.

## 4. A concrete, previously unreported finding: ML1/ML2's mechanism was never affordable at this account size

RESEARCH_RULES.md §0.1 requires: *"Phase 4/5 must explicitly report each candidate mechanism's typical stop distance
in points against this affordability ceiling, at the account size the research is calibrating for."*
Neither `PHASE5_HYPOTHESIS_ML1_RESULTS.md` nor `PHASE5_HYPOTHESIS_ML2_RESULTS.md` did this — a real,
previously unnoticed compliance gap, closed here by computing it directly from the same data and constants
those scripts actually used (`SL_MULT=2.0`, `VOL_WINDOW=20`, both barrier designs identical):

```
barrier_vol (20-day rolling std of daily log returns), n=1,149 valid days:
  mean   0.0132   median  0.0119   min 0.0043   max 0.0456

Implied stop-loss distance in points (SL_MULT=2.0 x barrier_vol, converted via each day's own close):
  mean   354.6 pts   median  329.7 pts   min 136.5 pts   max 824.9 pts

RESEARCH_RULES.md 0.1 affordability ceiling at $400 / 3% equity: 6.0 points.
Fraction of the 1,149-day sample with an affordable stop (<= 6.0 pts): 0.0%
```

**Zero of 1,149 days would have produced a tradeable stop distance at the current account size.** The
smallest stop distance in the entire sample (136.5 points) is still roughly 23x the affordability ceiling.
This means ML1 and ML2, even if either had cleared the DSR bar, would have been **categorically
undeployable at $400 capital** under RESEARCH_RULES.md §0.1's non-negotiable rule against tightening a
mechanism-implied stop to fit the risk budget. This was true of both trials from the moment their labeling
was pre-registered and was never checked against the ceiling — an honest process gap, now named and fixed
retroactively rather than left undocumented. It does not change either trial's already-falsified statistical
conclusion (that conclusion stands on its own DSR/materiality terms), but it is independently decisive: even
a statistically validated version of this exact daily-bar mechanism would need Stage 3 capital scaling
(RESEARCH_RULES.md §0.14) before it could ever be traded, which is a materially different, larger claim than
"falsified, try again."

**What this does and does not imply for Tier 2**: it is a genuine, structural reason that *some* finer-grain
approach is eventually necessary for this mechanism family to have near-term deployment relevance at current
capital — daily-bar stop distances of hundreds of points are inherently a $1,000s-to-$10,000s-account
proposition, not a $400 one. But it says nothing about whether *this specific* regime-conditioning mechanism
would produce a smaller, more affordable stop distance if relabeled at intraday scale, nor whether it would
still carry predictive power there — those are exactly the two open questions §2 and §3 above found weak
evidence for. Affordability is a necessary condition for near-term deployability, not a reason to expect
statistical validity.

## 5. Cost and scope, stated plainly

A full intraday-native redesign is not a targeted follow-up experiment. Every one of ML1/ML2's five feature
families, the triple-barrier's calibration (labeling horizon, purge/embargo window, PT/SL multipliers all
tuned for daily-bar dynamics), and the mechanism's own named-loser argument would all need to be rebuilt for
intraday resolution — comparable in scope to originating a new hypothesis from the mechanism stage, not
comparable to ML2's narrow, two-feature substitution. It would also introduce a materially harder validation
problem this project has not yet had to solve at this mechanism: intraday triple-barrier events over a
6-year corpus are far more numerous and far more overlapping/serially dependent than ML1/ML2's ~1,100 daily
events, requiring careful "bets not raw trade count" treatment (RESEARCH_RULES.md §0.5) to avoid a spuriously
inflated effective sample size — a new leakage/overfitting risk this specific redesign would introduce, not
merely a bigger version of the same risk.

## 6. Recommendation

**Tier 2, as specified against this specific regime-conditioning mechanism, is NOT currently justified.**
Neither of the two questions that would need to point toward it — mechanism-timescale fit (§3) or a
promising measurement-quality trajectory (§2) — has new evidence favoring it since the last time both were
evaluated. The one genuinely new fact this evaluation surfaced (§4, the affordability gap) is real and
important, but it argues for a different, more general lesson than "redesign this mechanism for intraday" —
see §7.

**The current Phase 5 closure stands.** Fourteen hypotheses (A–L, ML1, ML2), all falsified; reopening
condition 3 (materially different methodology) has now been evaluated for a third specific candidate
(Tier 2) and found not justified by evidence, the same disciplined outcome as conditions checked and
declined before it — this is itself a legitimate, informative research-process result, not a non-event.

## 7. What should carry forward, distinct from "start Tier 2"

Two concrete, smaller-scope actions are justified by this evaluation, independent of the Tier 2 question:

1. **Retroactively document the affordability finding** in `PHASE5_HYPOTHESIS_ML1_RESULTS.md` and
   `PHASE5_HYPOTHESIS_ML2_RESULTS.md`, closing the RESEARCH_RULES.md §0.1 compliance gap named in §4. This is a
   documentation fix, not new research — done as part of this evaluation (see addenda in both files).
2. **A standing design note for any future hypothesis generation** (not an immediate action, not started
   here): given §4's finding, a candidate mechanism's plausible stop distance against the current $400
   affordability ceiling should be estimated *before* a full pre-registration is written, not discovered
   after the statistical result is already in — this generalizes the existing `binHR` early-screening
   requirement (RESEARCH_RULES.md §0.1) to explicitly include an affordability pre-check, not only a precision
   pre-check. This is a process refinement to apply *if and when* a new hypothesis is ever proposed — it is
   not, by itself, authorization to propose one now.

## 8. Decision point for the owner

No execution is proposed. The three live options, stated plainly:

- **(a) Accept this evaluation** — Tier 2 not pursued, Phase 5 closure stands, the two §7 documentation/
  process items are the only carry-forward actions. (Recommended, per §6.)
- **(b) Direct that Tier 2 be pursued anyway** — a legitimate owner call even against the evidence above
  (e.g., because deployment relevance outweighs the statistical case for waiting), in which case a full
  pre-registration (mechanism/named-loser at intraday scale, exact labeling/feature/CV redesign, a stated
  variant sub-budget) would be the required next step before touching data — the same sequence every prior
  hypothesis in this program has followed.
- **(c) Direct a different, narrower next step** — e.g., applying §7's affordability pre-check to the
  existing candidate list from Phase 1's 146 logged refinements before considering any full redesign.
