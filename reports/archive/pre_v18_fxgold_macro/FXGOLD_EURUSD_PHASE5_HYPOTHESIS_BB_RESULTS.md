# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis BB Results: Forecasting-Usable OLS Decomposition — VIX and Dollar Momentum vs. Forward EUR/USD Return

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_BB_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dollar momentum does not forecast EUR/USD's forward return on the (well-powered) development block, but flips to a SIGNIFICANT, WRONG-SIGNED relationship in validation

## Gate 1 — Development block (2008-2021)

n=3,292. OLS: `eurusd_fwd_ret ~ const + vix_change + dxy_mom`.

- `dxy_mom` (primary test) coefficient: −0.039197, p=0.1565 — correctly signed (predicted negative) but not
  significant.
- `vix_change` coefficient: **+0.000106, p=0.0248** — significant — **"RESIDUAL VIX EFFECT"**, matching
  USD/JPY-FF's own dev-block pattern.
- Cross-check (univariate `dxy_mom` vs. `eurusd_fwd_ret`): r=−0.0156, p=0.3698 — weak, not significant on its
  own either.
- R²=0.0018.

**Gate 1 FAILS** (dxy_mom not significant).

## Gate 2 — Validation block (2022-2024)

n=710.

- `dxy_mom` coefficient: **+0.138224, p=0.0098** — **significant AND wrong-signed** (predicted negative,
  observed positive) — not merely a null, an active reversal.
- `vix_change` coefficient: −0.000220, p=0.0507 — **just above the α=0.05 threshold** — "DOLLAR-MOMENTUM
  EXPLAINS IT" per the frozen ≥0.05 rule, but a genuine near-miss on its own terms, not a clean null.
- Cross-check (univariate `dxy_mom` vs. `eurusd_fwd_ret`): r=+0.0818, p=0.0293 — significant and positive,
  confirming the multivariate result is not an artifact of collinearity with `vix_change`.
- R²=0.0120.

**Gate 2 FAILS** (wrong-signed, despite being statistically significant). Overall: **NOT SUPPORTED**.

## Interpretation

**A genuinely different failure shape from USD/JPY-FF's own clean, uninformative null.** USD/JPY-FF's own
`dxy_mom` result was correctly signed-but-weak in development and wrong-signed-but-weak in validation — an
uninformative null throughout. EUR/USD-BB's own development block is similarly weak (correctly signed, not
significant), but its **validation block is a statistically significant reversal** (p=0.0098) — during
2022-2024, days when the broad dollar index had a stronger prior-day gain were followed, on average, by EUR/USD
*rising* the next day, the opposite of the momentum-persistence mechanism this hypothesis tested. This is
disclosed plainly as an active, significant wrong-signed finding, not a weak null, per this track's own
standing honesty discipline.

**The secondary `vix_change` diagnostic replicates USD/JPY-FF's own qualitative shape closely**: significant in
development (RESIDUAL VIX EFFECT), fading to just above the significance threshold in validation (p=0.0507, a
near-miss rather than a clean explained-away result). This is now the second pair (after USD/JPY) to show VIX
retaining forecasting content beyond the dollar's own already-known momentum specifically in the development
block, with that content weakening (though not cleanly vanishing) in the confirmed-anomalous 2022-2024 window.

**Not chased into a further hypothesis this round** (RESEARCH_RULES.md 0.7) — the validation-block reversal is
disclosed as-is; a genuinely fresh, independently pre-registered hypothesis testing a *momentum-reversal* (not
persistence) mechanism for EUR/USD specifically in a 2022-2024-type regime is named as a legitimate future
candidate, not adopted here.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=28`. **EUR/USD variant budget: 28 of 40 used,
12 remaining.**
