# Phase 5 — Hypothesis J Results: Entropy-Conditioned Momentum vs. Mean-Reversion

**Result: NEGATIVE per the pre-registered rule. H_J is falsified as specified — but see Section 3, a real
design flaw discovered after running that limits how much this specific null should be trusted.** Executed
exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_J_PREREGISTRATION.md` — no definition, threshold, or
decision rule was changed after seeing output; the flaw described below is reported honestly, not corrected
by rerunning, per this project's explicit rule against retrying after seeing results.

## 1. What was tested

1,223 valid trading days (581 low-entropy, 642 high-entropy by median split), 2020–2023 development block.
Conditioned strategy (momentum leg on low-entropy days, mean-reversion leg on high-entropy days) compared,
via paired per-day differences, against always-momentum and always-reversion at 1/5/10/20-day horizons.

## 2. Results

| Horizon | vs. always-momentum: mean diff (pts) / p | vs. always-reversion: mean diff (pts) / p |
|---|---|---|
| 1d | −1.27 / 0.865 | +3.77 / 0.496 |
| 5d | +19.07 / 0.343 | +10.28 / 0.646 |
| 10d | +3.41 / 0.982 | +29.66 / 0.288 |
| 20d | −25.71 / 0.460 | −17.30 / 0.724 |

No horizon shows the conditioned strategy significantly beating **both** comparison arms simultaneously
(the pre-registered requirement) — most p-values are far from 0.05, and the signs are inconsistent across
horizons. **H_J is not supported per the decision rule.**

## 3. A real design flaw, found after running, reported honestly rather than fixed and rerun

The Freedman–Diaconis bin count was computed from the **full** 2020–2023 return distribution (1,242
observations), yielding k=74 bins — then applied to a **rolling 20-day window** for the actual entropy
calculation. This is a scale mismatch not caught during pre-registration design: with only 20 observations
distributed across 74 possible bins, the maximum entropy achievable in any given window is capped by
`log2(20) ≈ 4.32` bits (the "pigeonhole" ceiling from 20 draws, regardless of how many bins exist), not by
`log2(74) ≈ 6.21` bits (the nominal maximum for 74 bins). **The observed median rolling entropy, 4.12 bits,
is 95.4% of this 20-draw pigeonhole ceiling** — meaning the entropy measure as constructed is overwhelmingly
dominated by how many of a window's 20 draws happen to land in distinct bins by ordinary chance, not by any
genuine variation in how concentrated or dispersed the market's return distribution actually is during that
window. **This means the "low-entropy" vs. "high-entropy" classification likely carries far less real
information than intended, and this null result is better characterized as inconclusive due to a flawed
entropy measure than as clean evidence against the underlying mechanism.**

**This was not caught in advance** because the Freedman–Diaconis bin count and the rolling-window size were
chosen for separately-reasoned purposes (bin count from the full-sample distribution per §0's already-
disclosed methodology substitution; window size as a "one trading month" convention) without checking that
the two were compatible with each other — a bin count appropriate for a ~1,242-observation sample is not
automatically appropriate for the ~20-observation windows the entropy is actually computed over. Per this
project's own standing rule against modifying a specification after seeing results, **this trial's result is
reported and closed as-is, not rerun with a corrected bin count** — any future attempt at this hypothesis
must be a new, separately pre-registered trial with the bin count chosen for the window size the entropy is
actually computed over (e.g., via Freedman–Diaconis applied directly to a representative window's own scale,
or a much smaller, explicitly window-appropriate fixed bin count), not a retry of this one.

## 4. Does this invalidate the mechanism?

No conclusion can be drawn either way. The mechanism (entropy state conditions momentum-vs-reversion
performance) was not tested with a well-constructed entropy measure, so this result speaks to a flawed
implementation, not to the truth of AFML's underlying hypothesis. This is different from every other Phase 5
falsification so far, all of which were clean tests of their stated specification even when underpowered.

## 5. Disposition: closed as an inconclusive/flawed-design trial, not a clean falsification

**H_J is closed** — logged as tested and falsified per its own decision rule, but flagged explicitly and
permanently as **methodologically inconclusive** due to the bin-count/window-size mismatch, distinct from
every other closed Phase 5 hypothesis. If AFML's entropy-conditioning hypothesis is revisited, it should be
as a fresh, independently pre-registered trial with this specific flaw designed around from the start — not
because this result was disappointing, but because this result cannot actually speak to the question either
way.

## 6. A lesson for this project's own standing practice

Two lessons, both worth carrying forward: (1) **when combining two separately-justified design choices
(a bin count from one sample size, a window from a different, smaller sample size), explicitly check they
are compatible with each other before running, not just that each is independently well-reasoned** — this
project has now caught three prior bugs via boundary/sanity checks (the roll-adjustment bug, the Phase 3
validation-script design flaw, the power-analysis demeaning bug); this is a fourth, related but distinct
lesson about checking *interactions between* independently-reasoned choices, not just each choice alone. (2)
This result is preserved and reported exactly as it came out, flaw and all, rather than quietly fixed and
rerun — consistent with this project's explicit commitment to documenting failed research honestly, including
failures in the research process itself, not just in the hypotheses being tested.

## 7. Variant budget

1 trial logged (`H_J_entropy_conditioned_momentum_reversion`, phase 5, "2020-2023 development block").
**Cumulative count: 12/45.**
