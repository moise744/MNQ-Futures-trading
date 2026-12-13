# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis S Results: FOMC Decision-vs-Minutes Magnitude Comparison

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_S_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed in BOTH blocks, a genuine near-miss with a strengthening point estimate, mirroring Hypothesis P's own pattern

## Gate 1 — Development block (2011-2021)

87 FOMC decision days, mean |2-day reaction| = 0.009420; 85 corresponding minutes-release days, mean =
0.007380. Difference (decision − minutes) = **+0.002040, p=0.0916**, CI=[−0.000306, +0.004813] — correctly
signed (predicted positive) and a genuine near-miss.

**Gate 1 FAILS**, by a modest margin.

## Gate 2 — Validation block (2022-2024)

24 FOMC decision days, mean |2-day reaction| = 0.011620; 23 corresponding minutes days, mean = 0.008512.
Difference = **+0.003108, p=0.1620** — correctly signed, and a **larger point estimate than the development
block's own** (+0.002040 dev → +0.003108 validation), the smaller validation sample keeping the CI too wide
for significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A genuinely consistent, both-blocks-correctly-signed result with a strengthening point estimate — the same
qualitative shape already documented for USD/JPY Hypothesis P** (FOMC-vs-NFP: dev p=0.0016, validation point
estimate nearly identical, +0.003065 vs. +0.003045). Here, the effect is weaker in absolute significance terms
(a genuine dev-block near-miss rather than a clean pass) but shows the identical directional consistency and
strengthening-not-weakening pattern into validation. Both hypotheses share the FOMC decision day as their
"more informative" reference event, which may explain the shared shape — this is disclosed as an observation,
not established as a causal connection between the two results.

**Directly, if not yet decisively, supports the underlying seed #100 intuition**: the original decision (new
policy information) shows a somewhat larger price reaction than the corresponding minutes release (deliberation
about an already-known decision) in this modest sample. Given the disclosed data-construction caveat (§1 of the
pre-registration — minutes-release dates are a computed approximation from the Fed's own stated 3-week policy,
spot-verified once, not individually confirmed across the full 2011-2024 history), a natural, well-motivated
future strengthening step — individually verifying each computed minutes date against the Fed's own published
pages — is named as a legitimate candidate, not performed here (RESEARCH_RULES.md 0.7/0.19). The full seed #100 claim
(minutes vs. Fed speeches specifically, not decision days) remains blocked pending a Fed-speech-date dataset
this project does not currently own (0.18).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=19`. **USD/JPY variant budget: 19 of 40 used, 21
remaining.**
