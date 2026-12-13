# Phase 5 — Hypothesis LLLLLLL Results: NOT SUPPORTED — a Strong Dev-Block Pass That Largely Faded on Validation

**Frozen pre-registration**: `reports/PHASE5_HYPOTHESIS_LLLLLLL_PREREGISTRATION.md`. Nothing in this construction was adjusted after seeing any result (RESEARCH_RULES.md 0.7/0.20).

## Result

`scripts/phase5_hypothesis_lllllll_nfci_change_forward_range.py`.

| Gate | Block | n | r | p | Outcome |
|---|---|---|---|---|---|
| 1 | Dev (2020-2023) | 1,032 | +0.3146 | 0.0000 | **PASS** |
| 2 | Validation (2024, genuinely blind) | 259 | +0.0497 | 0.5750 | **FAIL** (correctly signed, but far weaker — not significant) |

**Overall: NOT SUPPORTED**, per the frozen two-gate rule, stated plainly.

## Interpretation

A genuine, honest shortfall — the validation-block point estimate retains only about 16% of the dev-block correlation's own magnitude (0.0497/0.3146), a materially larger attenuation than this project's own "genuinely stable" tier of findings (e.g. RRRRRR, AAAAAAA, BBBBBBB, all of which showed comparable or even strengthening validation-block results). Not a wrong-signed reversal, but a genuine fade — the strong, all-four-years-correctly-signed dev-block pattern did not carry through to 2024 with anything like the same strength.

One disclosed, plausible (not established) explanation: NFCI is a weekly-updated series with a genuinely long, slow-moving public history — its own dev-block strength may partly reflect that 2020-2023 spans two genuinely extreme financial-conditions episodes (the March 2020 COVID shock and the 2022 aggressive-hiking-cycle tightening), both of which independently coincided with elevated MNQ volatility for reasons plausibly better explained by other, already-validated predictors (VIX/VXN/GEX) than by NFCI's own broader composite specifically. 2024, a comparatively calmer year for broad financial conditions, offered less signal to detect against. Not chased further in this same trial (RESEARCH_RULES.md 0.7) — a joint NFCI+VXN or NFCI+GEX model, testing whether NFCI adds anything incremental once the already-stronger predictors are controlled for, is named as a legitimate distinct future candidate, not pursued here.

## What this closes

Closes NFCI as a standalone MNQ predictor at this specific construction (week-over-week change, forward RTH range) — the raw LEVEL construction was already set aside during Discovery for its own, different reason (a genuine sign-flip across years, never even reaching a formal trial). Both NFCI constructions examined this session are now closed.

## Addendum — free due-diligence check on the named "joint incrementality" future candidate

The results above named "a joint NFCI+VXN or NFCI+GEX model" as a legitimate distinct future candidate. Checked
for free (dev-block only, n=1,032, OLS): a 3-way joint model (NFCI_z + GEX_z + VXN_z → forward RTH range) shows
NFCI's own coefficient remaining highly significant net of both already-validated predictors (coef=+17.54,
p<0.0001), with R²=0.2721 — a modest improvement over GEX+VXN alone (R²=0.2539). **This is a genuine dev-block
incremental effect, but it does not change this hypothesis's own disposition or warrant a formal trial**:
NFCI's own standalone validation-block result already failed decisively (Gate 2 above, r=+0.0497, p=0.5750) —
whatever OOS generalization problem caused that failure would very plausibly persist inside a joint model too,
since the joint model's own dev-block strength is built from the identical NFCI series already shown not to
transfer to 2024. Not escalated to a formal trial (RESEARCH_RULES.md 0.7/0.21) — this is disclosed as due diligence on
an already-closed result, not a re-opening.

## Disposition

NOT SUPPORTED. **MNQ variant budget: 193 of 205 used, 12 remaining.**
