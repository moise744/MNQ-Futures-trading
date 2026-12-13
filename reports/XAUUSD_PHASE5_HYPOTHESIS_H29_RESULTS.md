# XAU/USD Phase 5 — Hypothesis H29 Results: Thin-Volume Large-Move Reversion (Amihud Illiquidity) — FALSIFIED

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H29_PREREGISTRATION.md`,
frozen before this test ran — a genuinely new mechanism family (volume-conditioned liquidity, Amihud-style),
distinct from H1's spread-event reversion test, sourced from established microstructure literature.

## Result

**FALSIFIED — underpowered, not decisively null.** Mean `signed_edge_return` for Group A (thin-volume large
moves, requiring both a top-quartile absolute move AND a bottom-quartile Dukascopy-feed volume day
simultaneously, trailing-252-day causal percentiles): **+1.7345**, 95% CI **[−1.9500, +5.2246]**, **p = 0.3910**,
**n = 51** events over 2008–2018. Correctly signed (nominally positive, consistent with the predicted
reversion), but the sample is small — the double-conditioning (large move AND thin volume simultaneously) is a
naturally rare joint event, and the wide confidence interval reflects real estimation uncertainty, not a
confidently-flat null the way several other falsified hypotheses in this track (e.g. H3, H8) were.

**Descriptive-only comparison, Group B (heavy-volume large moves, not a gated test)**: mean = **−0.8787**, p =
0.300, n = 392. This corresponds to a nominal, non-significant *continuation* tendency (large moves on heavy
volume tend to persist rather than revert, on average) — directionally consistent with the mechanism's own
predicted asymmetry (thin-volume moves revert, heavy-volume moves don't, and may even continue), but neither
group individually clears significance, so this remains a descriptive observation, not a finding.

## DSR check

H29 Sharpe = +0.1103. Naive PSR ≈ 0.0003. Expected max Sharpe under null (N=29) = +0.5891. **DSR ≈ 0.0003** —
fails, consistent with the overall Gate 1 non-significance.

## Interpretation

The point estimates for both groups point in the mechanism's predicted direction (thin-volume moves nominally
revert, heavy-volume moves nominally continue), but neither reaches significance, and Group A's sample (n=51)
is genuinely small because the joint large-move-and-thin-volume condition is a rare event by construction. This
is reported honestly as an underpowered null rather than reframed as a "promising but inconclusive" result to
justify a follow-up — RESEARCH_RULES.md 0.7's confirmation-bias check applies here: a directionally-suggestive point
estimate with a CI that comfortably straddles zero is not evidence, and pursuing a looser threshold to recover
more events would be exactly the kind of post-hoc parameter search 0.20 prohibits once a hypothesis has entered
Validation.

**Mandatory volume-data caveat, restated per RESEARCH_RULES.md 0.3**: both this hypothesis's classification and its
result depend on Dukascopy's own feed-specific, indicative volume figure, not consolidated market-wide XAU/USD
volume (no such thing exists for this OTC instrument). This limitation does not explain the null result by
itself — the test was honestly underpowered regardless of what volume measure was used, given how rarely both
conditions co-occur — but is disclosed here as required every time this column is used.

## Disposition

**Closed as falsified (RESEARCH_RULES.md 0.17 Category A).** A looser joint-threshold (e.g. large-move top-tercile
instead of top-quartile, to recover more Group A events) would be a new, separately-logged variant (0.19) — not
pursued here without a fresh, independent justification; this hypothesis's own small sample size is a real
property of the joint condition being tested, not evidence that a looser threshold would legitimately increase
power without changing what's being tested.

## Variant budget

Trial logged: `hypothesis_id="XAU_H29_thin_volume_reversion"`, trial_id 29, phase 5. **Cumulative XAU/USD trial
count: 29 of 50 declared.**

## Track status

Twenty-nine hypotheses tested. Six Category B findings (H2, H20, H22, H23, H27, H28 — none surviving DSR). One
supported-descriptive-only (H12). One confirmatory-but-untradable regime study (H14). One corrected near-miss
(H19). Twenty-one clean falsifications.
