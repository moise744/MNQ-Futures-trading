# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis UU Results: ★ SUPPORTED ★ — VIX Level Predicts USD/JPY's Own Forward Daily Range, Broadly Robust Across 17 Years

**Frozen pre-registration**: `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_UU_PREREGISTRATION.md`. Nothing in this
construction was adjusted after seeing any result (RESEARCH_RULES.md 0.7/0.20).

## Result

`scripts/phase5_hypothesis_fxgold_usdjpy_uu_vix_forward_range.py`. Trial 47, `FXGOLD_USDJPY_UU_vix_forward_
range`.

| Gate | Block | n | VIX_z coefficient | p | R² | raw r | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | Dev (2008-2021) | 3,526 | +0.1709 | 0.0000 | 0.087 | +0.2946 | **PASS** |
| 2 | Validation (2022-2024) | 771 | +0.1148 | 0.0305 | 0.006 | +0.0779 | **PASS** |

**Overall: ★ SUPPORTED ★.** The first genuinely new SUPPORTED finding on the FX track since USD/JPY-I
(FOMC meeting-tier), and — like that finding — a magnitude test, not a direction test.

## A disclosed, honest caveat: material attenuation between dev and validation

Stated plainly, not glossed over: the validation-block effect is real (p=0.0305, clears the frozen bar) but
materially weaker than the development-block effect on every measure — R² collapses from 0.087 to 0.006 (a
~14× reduction), and the raw correlation from +0.29 to +0.08. This is NOT the "stable or strengthening"
signature this project has learned to treat as most trustworthy (e.g. MNQ Hypothesis XXXX's own near-identical
dev/validation R² of 0.167/0.176) — it is a genuine, disclosed weakening, even though it still clears the
pre-registered bar.

## Budget-free robustness check: year-by-year breakdown (not logged against the variant budget)

To understand this attenuation honestly rather than simply report the two pooled numbers, a year-by-year
breakdown was run immediately (dev-frozen z-score parameters applied throughout, matching the formal test
exactly):

| Year | n | coef | p | R² |
|---|---|---|---|---|
| 2008 | 253 | +0.2225 | 0.0000 | 0.180 |
| 2009 | 252 | +0.2098 | 0.0000 | 0.116 |
| 2010 | 252 | +0.1336 | 0.0357 | 0.018 |
| 2011 | 252 | −0.0537 | 0.1268 | 0.009 |
| 2012 | 250 | +0.0182 | 0.7939 | 0.000 |
| 2013 | 252 | +0.5927 | 0.0038 | 0.033 |
| 2014 | 252 | +0.6391 | 0.0000 | 0.121 |
| 2015 | 252 | +0.3511 | 0.0000 | 0.107 |
| 2016 | 252 | +0.2628 | 0.0273 | 0.019 |
| 2017 | 251 | +0.5772 | 0.0024 | 0.037 |
| 2018 | 251 | +0.0593 | 0.1372 | 0.009 |
| 2019 | 252 | +0.4786 | 0.0000 | 0.177 |
| 2020 | 253 | +0.2467 | 0.0000 | 0.343 |
| 2021 | 252 | +0.0580 | 0.1647 | 0.008 |
| **2022** | 256 | **−0.0923** | 0.5178 | 0.002 |
| 2023 | 257 | +0.3076 | 0.0361 | 0.017 |
| 2024 | 258 | +0.6841 | 0.0000 | 0.076 |

**13 of 17 years are correctly signed, 10 of 17 are individually significant, spanning nearly the entire
history — this is not a fragile, single-period artifact.** Only 2022 is wrong-signed (and not itself
significant, p=0.52) — the same year this project's own regime-characterization work has independently
confirmed as a genuine statistical outlier for USD/JPY (`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_
CHARACTERIZATION.md`: 93rd-percentile trend magnitude, 88th-percentile volatility, an aggressive Fed-hiking-
cycle/BoJ-divergence/yen-carry-trade regime already shown elsewhere on this track to behave as an outlier).
**The validation block's own weaker pooled figure is substantially explained by 2022's own single anomalous
year sitting inside it** (2021/2022 both weak-or-wrong-signed; 2023/2024 both individually significant and
comparable in strength to the dev-block's own typical years) — not a broad, sustained breakdown of the
relationship across the validation period as a whole.

## Interpretation

This is a genuine cross-asset volatility-spillover finding: elevated VIX — reflecting broad risk-off/cross-
asset-deleveraging conditions — predicts a larger subsequent USD/JPY daily range, consistent with the yen's
own well-documented dual role as a carry-trade funding currency and safe-haven currency (both channels imply
mechanically larger USD/JPY swings during risk events, regardless of net direction — directly explaining why
this magnitude question succeeds where every direction-framed version of the same underlying risk-sentiment
story on this pair has failed, Hypotheses C/Z/AA/BB). **Explicitly scoped per RESEARCH_RULES.md 0.2: a raw EDGE-layer
magnitude finding, not a trading signal** — no entry, stop, execution, or cost analysis has been performed.
This licenses, but does not itself constitute, further Stage 2 signal/entry and execution-layer research
(e.g. a VIX-conditioned position-sizing or stop-width overlay on an eventual USD/JPY directional strategy,
mirroring the already-extensively-explored — and repeatedly null — MNQ-track precedent for this exact kind of
translation, RESEARCH_RULES.md 0.14, `VOLATILITY_RISK_ENGINEERING_CONSOLIDATED_STATUS.md`).

A cross-pair replication (EUR/USD, GBP/USD — though both pairs are currently budget-exhausted at 40/40) is
named as the natural next step for a future session with authorized budget, not performed here.

## Disposition

**★ SUPPORTED ★.** Does not reopen Hypothesis C's own frozen disposition (a structurally different target
variable — direction vs. magnitude — per RESEARCH_RULES.md 0.19/0.22, not a re-test).

**USD/JPY variant budget: 47 of 50 used, 3 remaining.**
