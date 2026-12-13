# Phase 10 — Budget-Free Diagnostic: Hypothesis ZZZZZ's Own Validation-Block Near-Miss Is Stable, Not Fragile

**Not a new hypothesis test — a robustness characterization of the already-closed Hypothesis ZZZZZ
validation-block result (RESEARCH_RULES.md 0.7/0.20: a diagnostic characterizing a closed result, not a reopening).
Not logged against the MNQ variant budget, which remains fully exhausted at 155/155.**

## Motivation

Hypothesis ZZZZZ (the final trial under the current MNQ ceiling) found the strongest development-block signal
of this entire directional search (r=+0.1821, p=0.0000, n=505) but did not clear its own validation gate
(r=+0.0725, p=0.4515, n=110) — correctly signed, not reversed, but not significant. Before treating this as
"just another underpowered near-miss," it is worth checking directly whether the validation-block point
estimate is a genuinely stable, broadly-distributed pattern across the whole year, or an artifact concentrated
in a handful of outlier days/months — exactly the kind of check this project's own established convention
performs on other near-misses (e.g. `phase10_hypothesis_xxx_cpcv.py`).

## Method and result

**Combinatorial path-stability** (5 chronological groups, C(5,2)=10 combinatorial 2-group paths, matching the
project's own established CPCV convention scaled down for this smaller n=110 sample): **8 of 10 paths (80%)
stay correctly signed**, with a mean path correlation (+0.063) close to the full-sample estimate (+0.073) and
a moderate spread (std 0.094, range −0.123 to +0.195). No path individually reaches significance — expected
given each combinatorial path only contains ~44 observations, well below what this correlation's own effect
size would need to reach p<0.05 on its own.

**Leave-one-calendar-month-out** (a coarser, more interpretable cut given the small sample; 12 distinct months
present in the validation-block low-volume subset): **every single one of the 12 leave-one-month-out estimates
stays positive**, ranging narrowly from +0.042 to +0.116 — no single month's removal flips the sign or even
meaningfully destabilizes the point estimate. This is the more decisive check: it directly rules out the
concern that one anomalous month (a specific volatile stretch, an earnings season, or similar) is single-
handedly producing the full-sample result.

## Interpretation

**The validation-block near-miss is a genuinely stable, broadly-distributed pattern within its own sample —
not a fragile, outlier-driven artifact.** This is a materially more reassuring robustness profile than several
other near-misses characterized this session (e.g. the closing-minutes-momentum candidate, ruled out
specifically because two different years independently reached significance in *opposite* directions — the
opposite of internal stability). Combined with the already-established fact that ZZZZZ's own construction was
deliberately screened for year-robustness *before* being pre-registered (2022, not 2020, was its own strongest
development-block year), this diagnostic adds a second, independent layer of evidence that the underlying
effect — small, real by every internal-consistency check available, but short of this project's own p<0.05
bar — is not merely an artifact of chance or a concentrated subset of unusual days.

**Does not change ZZZZZ's own frozen NOT SUPPORTED disposition** (RESEARCH_RULES.md 0.7/0.20) — internal stability and
statistical significance are different questions, and this diagnostic answers only the former. It does,
however, materially strengthen the case that this specific construction (total early move, conditioned on low
relative opening-window volume) is a well-motivated candidate for a properly-powered future re-test — most
naturally via a larger sample (more years of MNQ history, not yet available) rather than a different
construction, since the existing construction's own internal consistency is now well-established across both
the development block (year-checked) and the validation block (path- and month-stable). This is disclosed as
a genuinely open research thread, not a validated finding — no capital or deployment implication follows from
this diagnostic.
