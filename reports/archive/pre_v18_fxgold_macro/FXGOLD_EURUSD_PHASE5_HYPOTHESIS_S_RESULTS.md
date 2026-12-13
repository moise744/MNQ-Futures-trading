# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis S Results: April Calendar-Month Seasonality

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_S_PREREGISTRATION.md`. Closes the final known coverage gap (USD/JPY
Hypothesis E, a decisive dev-block rejection, was the only prior test of this calendar effect).

## Result: **NOT SUPPORTED** — dev block WRONG-signed near-miss (EUR strengthens, not weakens, in April); validation correctly signed but not significant, on a small 3-April sample

## Gate 1 — Development block (2008-2021)

April days: n=356 (14 distinct years), mean=+0.000322. Non-April days: n=4,012, mean=−0.000091. **Difference
(April − non-April): +0.000413, p=0.1124** — **wrong-signed** (predicted negative: EUR/USD is actually *higher*
in April, not lower — the dollar leans *weaker*, not stronger, in this sample) — a genuine near-miss, not
decisively flat.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

April days: n=76 (3 distinct years), mean=−0.000596. Non-April days: n=862, mean=−0.000056. **Difference
(April − non-April): −0.000540, p=0.3736** — correctly signed (dollar strength in April) but not close to
significance, on a genuinely small 3-distinct-April sample, exactly as disclosed in advance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Closes the final previously-identified known coverage gap this session**: USD/JPY Hypothesis E tested the
same generalized April/dollar-strength claim and found a clean, decisive development-block rejection
(wrong-signed, diff=−0.000150, p=0.5188), with a validation-block-only correctly-signed-and-nominally-
significant result (diff=+0.001531, p=0.0080) explicitly caveated as resting on only 3 distinct Aprils. EUR/USD
shows the same qualitative cross-block pattern — a wrong-signed development-block lean, a correctly-signed
validation-block lean — though with a genuine dev-block near-miss (p=0.1124) rather than USD/JPY-E's own
decisive, far-from-significant rejection (p=0.5188).

**A genuinely notable cross-pair directional consistency, disclosed carefully rather than overstated**: on the
development block, both USD/JPY (diff=−0.000150) and EUR/USD (diff=+0.000413, note: for EUR/USD a *positive*
diff means EUR strengthens, i.e., the *dollar* weakens — the same direction as USD/JPY's own dev-block sign
once translated into a common "dollar strength" scale) lean, weakly and non-significantly, toward the dollar
being *weaker*, not stronger, in April — the opposite of the original seed's own claimed direction. On the
validation block, both pairs lean toward dollar *strength* in April (USD/JPY diff=+0.001531 significant;
EUR/USD diff=−0.000540, i.e., dollar strength, not significant) — matching the seed's own originally claimed
direction.

**This apparent "two-pair confirmation" of the cross-block reversal must be read with an important caveat,
stated explicitly rather than treated as independent corroboration**: USD/JPY's and EUR/USD's validation
blocks cover the *identical* 2022-2024 calendar window and the identical 3 calendar Aprils — this is **not**
two independent tests of the same effect, it is one shared macro episode (the already-independently-confirmed
2022-2024 broad-dollar-strength regime, `FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`) observed
through two correlated currency pairs. A genuinely dollar-strong three-year window would mechanically tend to
produce a dollar-strength lean in whichever specific three Aprils happen to fall inside it, for essentially
every major USD pair simultaneously, regardless of whether April itself carries any real seasonal content —
exactly the kind of spurious cross-predictor agreement this track's own already-completed 2022-2024
regime-characterization diagnostic was built to guard against for unrelated predictors (yield, oil, and now
this calendar effect). **This finding should not be read as two independent confirmations of an April-
seasonality effect** — it is more parsimoniously read as one already-known regime fact (2022-2024 was a
genuine, unusually dollar-strong period) mechanically touching both pairs' own small validation-block April
samples. A GBP/USD version of this hypothesis is named as the natural next step to complete the 3-pair
picture and provide a genuinely useful third data point, not performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=19`. **EUR/USD variant budget: 19 of 40 used, 21
remaining.**
