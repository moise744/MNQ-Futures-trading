# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis FF Results: Forecasting-Usable OLS Decomposition — VIX and Dollar Momentum vs. Forward USD/JPY Return

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_FF_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dollar momentum itself does not forecast USD/JPY's forward return, but the decomposition surfaces a genuinely interesting contrast with Hypothesis BB's own same-window version

## Gate 1 — Development block (2008-2021)

n=3,286. OLS: `usdjpy_fwd_ret ~ const + vix_change + dxy_mom`.

- `dxy_mom` (primary test) coefficient: +0.038401, p=0.1856 — correctly signed (predicted positive) but not
  significant.
- `vix_change` coefficient: **+0.000228, p=0.0000** — remains highly significant even after controlling for
  the dollar's own already-realized prior-day momentum.
- Cross-check (univariate `dxy_mom` vs. `usdjpy_fwd_ret`): r=+0.0438, **p=0.0121** — a small but genuinely
  significant standalone correlation, though it does not survive as significant in the multivariate model
  alongside `vix_change`.
- R²=0.0083.

**Gate 1 FAILS** (on the primary `dxy_mom` test).

## Gate 2 — Validation block (2022-2024)

n=710.

- `dxy_mom` coefficient: −0.051238, p=0.4866 — **wrong-signed**, not significant.
- `vix_change` coefficient: +0.000227, p=0.1433 — no longer significant once `dxy_mom` is included (though
  `dxy_mom` itself is also not significant — neither predictor carries reliable content in this block).
- Cross-check (univariate `dxy_mom` vs. `usdjpy_fwd_ret`): r=−0.0135, p=0.7196 — essentially flat, confirming
  the dev-block univariate signal does not persist into validation.
- R²=0.0032.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED** (the dollar-momentum raw edge this hypothesis was primarily
testing).

## Interpretation

**The primary hypothesis — that the dollar's own already-realized momentum forecasts USD/JPY's own next move
— is not supported.** The univariate development-block signal (r=+0.0438, p=0.0121) is genuinely significant
on its own, but is (a) not significant once `vix_change` is included alongside it, and (b) does not survive
into the validation block at all (wrong-signed, r=−0.0135). This is a clean, disclosed null on the primary
question, not a near-miss.

**The secondary decomposition finding is genuinely more interesting, and contrasts directly with Hypothesis
BB's own same-window result.** In Hypothesis BB, `vix_change`'s own coefficient was still significant in the
development block (+0.000186, p=0.0002) but became non-significant in validation once the SAME-WINDOW dollar
move (`dxy_ret`) was controlled for — a diagnostic-only result, since `dxy_ret` was not actually known in
advance. **Here, using only information genuinely available at decision time, `vix_change` remains highly
significant in the development block (p=0.0000) even after controlling for the dollar's own recent, already-
known momentum** — meaning VIX's own forecasting content for USD/JPY is not merely a proxy for "the dollar has
recently been moving in a particular direction"; it carries genuine incremental information beyond the dollar's
own trailing behavior, at least in the development block. This effect does not persist to validation (`p`
rises to 0.1433), consistent with this track's own broader, repeatedly-documented finding that USD/JPY-specific
relationships often show meaningfully different behavior in the confirmed-anomalous 2022-2024 window versus
the calmer, more representative 2008-2021 period.

**Not chased into a further hypothesis this round** (RESEARCH_RULES.md 0.7) — a genuinely fresh, independently pre-
registered hypothesis testing `vix_change` alone as a forecasting-usable predictor (already Hypothesis C,
already closed and decisively wrong-signed) is not reopened by this finding; the observation here is about
`vix_change`'s own incremental content *relative to dollar momentum specifically*, a narrower and distinct
question from C's own raw, univariate test.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=32`. **USD/JPY variant budget: 32 of 40 used, 8
remaining.**
