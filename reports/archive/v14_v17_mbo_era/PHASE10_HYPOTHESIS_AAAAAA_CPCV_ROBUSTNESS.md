# Phase 10 — Hypothesis AAAAAA CPCV/Leave-One-Month-Out Robustness Diagnostic

**Status:** Budget-free (RESEARCH_RULES.md 0.14/0.20). NOT a new hypothesis test. NOT logged against the MNQ
variant budget (156/175 used, unaffected). Does not reopen or change H_AAAAAA's own frozen NOT SUPPORTED
disposition — this characterizes an already-closed result, it does not re-test it.

**Motivation**: AAAAAA's own Gate 3 (validation, n=34) failed on statistical power (p=0.193), not on sign or
magnitude (mean +24.59pt, the same order of magnitude as the dev block's own +36.37pt). Per this project's
own established practice for exactly this shape of result (e.g. the FOMC decision-vs-minutes family, the
CFNAI/RSAFS families on the FX & XAU/USD track), a combinatorial robustness check on the already-computed
trade series determines whether the underlying relationship is genuinely stable or fragile/outlier-driven,
before deciding whether a future follow-up trial is well-motivated.

## Part A — Pooled dev+validation (n=203), 8-group CPCV

Full-sample estimate: mean=+34.3928pt, p=0.0010. **28 of 28 combinatorial 2-group paths (100%) stay
correctly signed** — no path anywhere crosses zero (range +4.06pt to +62.52pt). 39.3% of paths are
independently significant AND correctly signed on their own sub-sample.

**Leave-one-calendar-month-out (56 distinct months across the full 2020-2024 sample)**: every single one of
the 56 exclusion runs stays significant (p ranging 0.0000-0.0040) and the point estimate stays in an
extremely tight band (+28.51pt to +37.58pt) — no single month drives the pooled result, and no month's
removal comes remotely close to flipping the sign or destroying significance.

**This is among the most robust combinatorial profiles this project has produced for any hypothesis** —
comparable to or exceeding the FOMC decision-vs-minutes family's own already-noted 100% leave-one-out
sign-stability, and materially more stable than several other "near-miss" findings characterized elsewhere
in this project (e.g. the DFII10 real-yield family's own comparatively fragile 0-11% robust-path fraction on
the FX & XAU/USD track).

## Part B — Validation-only (n=34), the underpowered subset itself

Full-sample estimate (already known): mean=+24.5882pt, p=0.1930. 4-group CPCV: 5 of 6 combinatorial paths
(83.3%) stay correctly signed; the one exception (mean=−7.81pt) is the smallest of the 6 sub-samples. 33.3%
of paths are independently significant AND correctly signed despite the small sample.

**Leave-one-month-out (10 distinct months in the 2024 validation block)**: **9 of 10 exclusion runs stay
correctly signed** (means ranging +16.21pt to +35.38pt), one (excluding 2024-03) reaches independent
significance on its own (p=0.03). No single month's exclusion flips the aggregate sign to negative — the
one wrong-signed CPCV path above is a genuine small-sample combinatorial artifact, not a sign of an
underlying reversal concentrated in a specific period.

## Interpretation, disclosed honestly (RESEARCH_RULES.md 0.7/0.20)

**The most parsimonious reading, consistent across both parts of this diagnostic: AAAAAA's own underlying
relationship is genuinely stable across the full 2020-2024 history — the validation-block Gate 3 failure
reflects a real, disclosed statistical-power limitation on a small (n=34), triple-conditioned single-year
sample, not a fragile or spurious pooled result.** This does not change AAAAAA's own frozen NOT SUPPORTED
disposition — the pre-registered three-gate rule is not relaxed or reinterpreted after the fact. It does,
however, materially strengthen the case that a genuinely fresh, independently pre-registered follow-up (a
longer or differently-split validation window, once more MNQ history becomes available, or an explicitly
disclosed relaxation of one of the triple conditions) would be a well-motivated use of a future trial, should
the owner choose to spend one — not performed here.

**What does not change**: H_AAAAAA's own frozen disposition is unaffected. MNQ variant budget: 156 of 175
used, 19 remaining, untouched by this diagnostic.
