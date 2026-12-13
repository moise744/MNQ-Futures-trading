# Phase 5 — Hypothesis J: Mechanism Development + Pre-Registration
## Entropy-Conditioned Momentum vs. Mean-Reversion (candidates #50/#51, AFML Ch.18)

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.**
Distinct in kind from every prior Phase 5 hypothesis: not "does signal X predict direction," but "does the
market's own entropy/predictability state determine whether a momentum or a mean-reversion approach is
favored." Held back since Phase 1 pending resolution of an explicitly-flagged open question (Q18.2,
encoding-scheme choice); resolved below, honestly, including where a source recommendation could not be
independently verified.

## 0. The encoding-scheme question, resolved with a documented substitution

MLAM Ch.3 recommended the Hacine-Gharbi et al. (2012)/Hacine-Gharbi & Ravier (2018) closed-form optimal-
binning formulas for discretizing a continuous variable before entropy estimation (`PHASE1_KNOWLEDGE_MAP.md`
candidate #65). **This session could not independently verify the exact mathematical form of that formula
from a reliable source** (a web search and fetch found the papers' existence and general approach, but not a
citable, exact formula) — rather than reproduce a specific numerical formula from uncertain memory, given
this project's own standing discipline of verifying facts before building on them, **the well-established,
independently-verifiable Freedman–Diaconis rule is used instead**: bin width = 2×IQR(x)/N^(1/3), bin count k
= ceil((max(x)−min(x)) / bin width). This is not the source's own specific recommendation, but it serves the
identical purpose (a closed-form, data-driven, non-arbitrary bin count, not a free parameter tuned by
trying alternatives) and is a standard, widely-cited discretization rule in its own right. This substitution
is disclosed explicitly, not silently made.

**Quantile binning is applied with breakpoints computed ONCE from the full 2020–2023 development block's own
return distribution** (in-sample calibration, no leakage into 2024/2025) and then held fixed — critically,
**not recomputed fresh within each rolling window**. If quantile (equal-frequency) breakpoints were
recomputed separately for every rolling window, each window's own discretized entropy would trivially be
close to the maximum possible value by construction (each bin would always hold ~1/k of that window's own
observations), making the entropy measure uninformative. Fixed, dev-block-wide breakpoints mean a given
day's return always maps to the same bin regardless of which window it falls in, so a window's *entropy*
genuinely reflects how concentrated or spread out that window's returns are across the fixed bins — low
entropy (concentrated in a few bins) versus high entropy (spread evenly) is then a real, meaningful signal,
not an artifact of the discretization method.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Price-series entropy reflects how compressed/predictable (low entropy) or decompressed/efficient (high
entropy) the recent return-generating process is (AFML Ch.18). In a low-entropy (compressed) regime, a
persistent, structurally-grounded directional pattern is more likely to be genuinely operative, favoring
**momentum** continuation. In a high-entropy (decompressed) regime, price behavior is closer to random, and
a short-term directional extension is more likely to be noise that **mean-reverts**. **Named loser**:
participants who apply a momentum approach during high-entropy periods (chasing noise that subsequently
reverts) and participants who apply a mean-reversion approach during low-entropy periods (fading a
genuinely persistent trend) — this hypothesis predicts systematic underperformance for *mismatched*
strategy-regime pairing, and correspondingly claims value for correctly matching the two.

## 2. Signal definition (fixed, not tuned)

- **Data**: daily bars, front-month continuous, roll-adjusted, 2020–2023 development block only.
- **Entropy measure**: daily log returns discretized into *k* bins (Freedman–Diaconis, computed once from
  the full 2020–2023 return distribution, per §0), Shannon entropy computed over a rolling **20-trading-day**
  window of bin labels (a round, standard "roughly one trading month" window, distinct from other lookback
  choices already used in this project for unrelated purposes).
- **Regime split**: **median split** of the rolling entropy series (computed from the 2020–2023 window's own
  distribution) — low-entropy days are below the dev-block's own median rolling entropy, high-entropy days
  are above it. A median split is used specifically because it requires no additional free threshold
  parameter to choose or tune.
- **Momentum leg** (canonical, simple, not previously tested in this form): sign of the trailing 5-day
  return — long if close(*t*) > close(*t*−5), short if close(*t*) < close(*t*−5). Deliberately a plainer,
  more generic operationalization than Hypotheses A/D's extremes-breakout constructions, to keep this test
  about the entropy-conditioning question itself, not about which specific momentum rule is best.
- **Mean-reversion leg**: the exact opposite sign of the same trailing 5-day return (by construction, the
  mirror image of the momentum leg — evaluating one arm's markout is sufficient to know the other's, as with
  Hypothesis E's fade/momentum relationship).
- **Conditioned strategy (the tested hypothesis)**: on low-entropy days, take the momentum leg's position;
  on high-entropy days, take the mean-reversion leg's position. A position exists every trading day (not a
  sparse event), giving this test a much larger effective sample than any prior Phase 5 hypothesis.
- **Horizons**: 1, 5, 10, 20 trading days forward — the same set used in Hypotheses A, B, D, E, I.

## 3. What this must beat — comparison arms, not just a baseline

Because the claim under test is specifically that *conditioning on entropy adds value over not
conditioning*, the relevant comparison is against the two unconditioned alternatives, not only a generic
drift baseline:
- **Always-momentum**: the momentum leg's position every day, regardless of entropy state.
- **Always-reversion**: the mean-reversion leg's position every day, regardless of entropy state.
The conditioned strategy must beat *both*, not merely show a positive number in isolation — otherwise a
result showing "conditioning still profits" could just reflect one leg being generically better on its own,
saying nothing about entropy conditioning specifically.

## 4. Significance testing — a paired-difference design, not an unpaired comparison

**The conditioned strategy and each comparison arm are not independent samples** — by construction, the
conditioned strategy is *identical* to always-momentum on low-entropy days and *identical* to
always-reversion on high-entropy days, since it simply switches between the same two underlying legs.
`engine.features.significance.block_bootstrap_difference` assumes two independent, unpaired samples and
would be the wrong tool here (it would ignore the shared randomness on days where the two arms agree,
overstating variance and misrepresenting the comparison). Instead: for each day, compute the **per-day
difference** between the conditioned strategy's markout and each comparison arm's markout at each horizon —
this difference is exactly zero on days where the two arms agree (by construction) and non-zero only on
days where they diverge. Then apply the existing `block_bootstrap_mean` (H0: mean difference = 0) to this
per-day difference series — a paired test, using already-existing infrastructure correctly rather than
misapplying a different existing function to a case it wasn't designed for.

Block size = **20 trading days** for this per-day difference series — larger than most prior Phase 5 tests'
block sizes, because this signal exists every day (not a sparse event) and the entropy measure's own 20-day
rolling window mechanically induces day-to-day serial dependence in the regime classification itself; a
block smaller than that window would understate the true autocorrelation. Two-sided test, α = 0.05.

## 5. Decision rule, fixed in advance

**H_J (entropy conditioning adds value) is supported if:**
1. The conditioned strategy's markout significantly (α=0.05) exceeds **both** always-momentum and
   always-reversion, in the same (positive) direction, at **2 or more of the 4** horizons.
2. **Economic materiality**: the excess over whichever comparison arm is closer must be ≥ **2.0 MNQ
   points** — the same floor used throughout every Phase 5 hypothesis in this project.

If not met, **H_J is falsified at this specification** — closed, not queued for a different entropy window,
bin count, regime-split rule, or leg definition after seeing results.

## 6. Variant budget

1 trial (the conditioned-vs-both-alternatives comparison is one hypothesis test, evaluated via two paired
difference tests as described in §4, not two separately "tried" variants). Logged via
`engine.variant_budget.log_trial`, bringing the cumulative count to 12/45 once run.
