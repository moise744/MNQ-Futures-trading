# Phase 3 — Do the Regime Estimators Agree? (Phase 4 Research Question #12)

Runs R(h), η, and VR(k=5) together (`scripts/check_regime_agreement.py`) over the same bounded event
samples (first 500,000 events) already used for book/queue validation, on the same three days spanning
different regimes. Directly answers Phase 4 Q12 ("Can regimes be reliably identified, and do independent
estimators agree?") and executes the hypothesis register's own instruction (Section 2): *"They should
agree if the framework is right -- that agreement is itself a built-in consistency test."*

Classification thresholds were pre-registered in the script *before* running (Phase 1's "predict before
you confirm" discipline): η fade if <0.49, follow if >0.51; VR fade if <0.95, follow if >1.05; R(h) fade
if the longest-horizon value has decayed to <50% of the shortest-horizon value in magnitude, follow if
it's retained >=80%. Kyle's λ is excluded from this check -- it has no natural fade/follow threshold (see
`reports/PHASE3_REGIME_ESTIMATORS.md`).

## Results

| Day | R(h) curve (100ms -> 30s) | R(h) says | η | η says | VR(k=5) | VR says | Verdict |
|---|---|---|---|---|---|---|---|
| 2020-01-02 (calm) | +0.0286 -> +0.0357 (flat/slightly rising) | follow | 0.583 | follow | 0.809 | fade | **DISAGREE** |
| 2020-03-13 (stress) | +0.126 -> -0.0022 (decays through zero) | fade | 0.659 | follow | 1.156 | follow | **DISAGREE** |
| 2026-01-02 (recent) | +0.122 -> +0.110 (flat, no decay) | follow | 0.633 | follow | 0.528 | fade | **DISAGREE** |

**All three days tested show disagreement.** This is not a one-off: on 2020-01-02 and 2026-01-02, R(h)
and η agree with each other (both "follow," both showing flat/non-decaying price response and
above-chance flow persistence) while VR is the outlier at "fade"; on 2020-03-13, the pattern flips -- η
and VR agree ("follow") while R(h) is the outlier at "fade." No single estimator is the consistent
odd-one-out across all three days, which argues against "one estimator is just broken" and for "these
are measuring genuinely different things that happen to usually, but not always, point the same way."

## The finding: the three estimators disagree, on every day tested

This is a real result, not a bug, and the hypothesis register itself says to treat disagreement as
diagnostic ("disagreement is a red flag on the framework, not just noise" -- RESEARCH_RULES.md 0.15's spirit and
the register's Section 6.9). Two observations worth separating rather than collapsing into "the
framework doesn't work":

1. **No estimator is a consistent outlier -- the *pairing* shifts by day, not the identity of the
   dissenter.** On 2020-01-02 and 2026-01-02, R(h) and η agree ("follow": flat/rising price response,
   above-chance flow persistence) while VR alone reads "fade." On 2020-03-13, the pairing flips: η and VR
   agree ("follow") while R(h) alone reads "fade," showing a textbook decay-through-zero reversion
   signature (+0.126 at 100ms -> -0.0022 at 30s). If one estimator were simply broken or miscalibrated,
   it should be the same one every time; it isn't. A coherent, testable story: η measures whether
   *consecutive trades share the same aggressor sign* -- persistence in **who is trading and which
   direction** (the flow-splitting/herding phenomenon, H21's "signed flow has long memory"). R(h) and VR
   measure whether **price itself** continues to move -- a related but distinct question. Persistently
   one-sided flow (η high, real) can either (a) drive price through when the book is thin/unbackstopped
   (price follows flow -> R(h)/VR agree with η), or (b) get absorbed and reverted by resiliency despite
   remaining one-sided (price decouples from flow -> R(h)/VR disagree with η) -- exactly case (b) is what
   Group B's "queue-promotion reversion" hypotheses (#3-absorption, #14, H22) describe, and 2020-03-13
   fits that pattern specifically. This is a *candidate* explanation, not a validated one -- it needs its
   own dedicated test (Phase 5), not to be asserted from this diagnostic alone.
2. **Independent cross-validation with a different tool, on 2020-03-13**: the R(h) decay-through-zero
   pattern (+0.126 at 100ms -> -0.0022 at 30s) closely parallels what `reports/PHASE3_BASELINE_MARKOUTS.md`
   found completely independently on the same day using a different perspective (passive-fill markout,
   not aggressor-trade impact): mean markout shrinking from +0.185 (100ms) to +0.031 (30s), with
   share-favorable crossing below 50% by 30s. Two different measurements of "does the initial price move
   on this day hold or revert" agree with each other, even as R(h) disagrees with η/VR that same day.
   That is itself informative: the *price*-based tools (R(h), and independently the markout baseline)
   corroborate each other; the *flow-sign* estimator (η) is measuring something related but genuinely
   different, not simply a noisier copy of the same signal.

## Consequence for the framework going forward

**No single regime estimator should be trusted alone to gate fade-vs-follow deployment (idea #13) until
this disagreement is understood, not just observed.** This is squarely a Phase 6 ("find the conditions")
and Phase 5 (falsification-first hypothesis testing) task, not something to resolve by picking whichever
estimator agrees with a preferred narrative. Concretely, next steps this finding implies:

1. Test directly whether η's flow-persistence and R(h)/VR's price-persistence diverge specifically in
   the conditions Group B's absorption/reversion hypotheses (#3, #14, H22) predict (replenishment
   character, queue-promotion state) -- if so, the "disagreement" is actually informative regime detail,
   not noise, and a *joint* read (η high + R(h)/VR fade = absorption in progress) may be more useful than
   any single estimator's verdict.
2. Do not deploy Idea #13's fade/follow master switch on any one estimator alone until this is resolved
   -- consistent with the register's own consistency-test framing.
3. Extend this check to more days (all three tested here were bounded first-500k-event samples, roughly
   the first 1-2 hours of trading, on three specific days) before drawing any conclusion about *which*
   estimator is more reliable in which regime -- three days is enough to establish that the disagreement
   is real and recurring, not enough to characterize exactly when each pairing occurs.

## Update: extended to 5 days, Kyle's λ added

`reports/PHASE6_REGIME_CONDITIONING_EXPLORATION.md` extends this check to all five corpus days used
anywhere this cycle (adding the two `reports/PHASE5_REPLICATION_RESULTS.md` days) and adds Kyle's λ
(built after this report was first written). Headline addition: **η reads "follow" on all five days**
(0.58-0.67), never discriminating -- the weakest of the four estimators on this corpus so far. That
document also reports an exploratory (not validated) candidate observation about Kyle's λ's magnitude
tracking which mechanism (idea #18 vs. idea #14/H22) showed a significant result on each day -- read it
for the explicit caution around not over-interpreting a 5-point, non-pre-registered ranking.

## Corpus/provenance note

2020-01-02 and 2020-03-13 are 2020 (discovery/falsification-only, RESEARCH_RULES.md 0.20) -- this finding may
motivate a hypothesis but must not be used to calibrate anything from those two days. 2026-01-02 sits in
the development block and is the only one of the three eligible to ever inform calibration, and even
then only as one day's diagnostic, not a calibrated threshold -- notably, 2026-01-02's own pairing
(R(h)+η follow, VR fade) matched the calm 2020-01-02 day's pairing exactly, not the stress day's,
consistent with 2026-01-02 being a normal/calm trading day rather than a stress regime.
