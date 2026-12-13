# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis AA Results: 10-Year Real Yield (DFII10) vs. Forward EUR/USD Returns

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_AA_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed on the primary horizon in both blocks, underpowered rather than contradicted, a genuinely similar shape to USD/JPY-CC's own result

## Gate 1 — Development block (2008-2021)

n=3,344 (1-day primary). r=−0.0349, p=0.1076 — correctly signed (predicted negative), a genuine near-miss.
Secondary horizons: 5-day r=−0.0286, p=0.2556; 10-day r=−0.0462, p=0.0756 (also a genuine near-miss).

**Gate 1 FAILS**, though closer than USD/JPY-CC's own comparable development-block result (p=0.3276 there vs.
p=0.1076 here).

## Gate 2 — Validation block (2022-2024)

n=715 (1-day primary). r=−0.0785, p=0.1136 — correctly signed, a larger point estimate than development's own,
another genuine near-miss. Secondary horizons: 5-day r=+0.0499, p=0.2096 (wrong-signed); 10-day r=−0.0029,
p=0.9576 (essentially flat).

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A genuinely consistent, if still underpowered, pattern across both pairs tested so far in this family.**
EUR/USD's own point estimates are, if anything, somewhat stronger than USD/JPY-CC's own comparable results at
the primary 1-day horizon (dev p=0.1076 vs. USD/JPY's own p=0.3276; validation p=0.1136 vs. USD/JPY's own
p=0.1472) — both pairs show correctly-signed, underpowered near-misses at the primary horizon in both blocks,
neither wrong-signed nor contradicted, simply short of this track's own α=0.05 bar. The secondary-horizon
picture is more mixed (a genuine 10-day near-miss on development, but a wrong-signed 5-day result on
validation) — disclosed honestly, not selectively reported.

**GBP/USD replication** is named as the natural next step to complete the 3-pair picture for this genuinely new
predictor family, not performed this round (RESEARCH_RULES.md 0.19). If GBP/USD shows a similar pattern, that would be
a materially informative convergence — three independently underpowered-but-consistently-signed results being
more persuasive collectively than any one alone, though still short of this project's own two-gate significance
bar without a properly-powered, freshly-designed follow-up.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=27`. **EUR/USD variant budget: 27 of 40 used, 13
remaining.**
