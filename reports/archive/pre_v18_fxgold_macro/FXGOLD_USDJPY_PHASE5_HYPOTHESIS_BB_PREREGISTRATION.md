# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis BB Pre-Registration: Does Broad Dollar Strength (DTWEXBGS) Fully Explain USD/JPY's Own "Wrong-Signed" VIX Relationship?

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 28 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). **A genuinely new statistical construction for this track**:
multiple linear regression / partial correlation, distinct from every univariate Pearson/block-bootstrap
correlation or difference-of-means test used in every prior hypothesis (RESEARCH_RULES.md 0.19 — a materially
different statistical tool, not merely a new predictor combination).

## 1. Candidate and mechanism family — a direct decomposition of the Z/AA finding, testing whether "USD dominance" fully explains USD/JPY's own anomalous VIX sign

Hypothesis C found USD/JPY's own forward return positively correlated with VIX changes (dollar strengthens
against JPY when risk aversion rises — the opposite of the classic "yen is the safe haven" framing). Hypothesis
AA then found, directly and robustly (SUPPORTED, both gates, near-identical dev/validation point estimates),
that the broad trade-weighted dollar index itself strengthens when VIX rises — a genuine, general "USD as
dominant safe haven" effect, independent of any single pair.

**This hypothesis asks the natural follow-up question explicitly named in AA's own results**: is USD/JPY's own
C-hypothesis relationship (VIX → USD/JPY) simply a restatement of the general dollar-strengthens-on-VIX-rise
effect (AA), with no additional JPY-specific content — or does a genuine, JPY-specific safe-haven effect still
exist underneath it, currently masked by (and smaller in magnitude than) the dollar's own broader move?

**Mechanism**: if AA's own broad-dollar effect is the entire explanation for C's own result, then once the
dollar's own contemporaneous broad move is statistically controlled for, USD/JPY's own residual relationship
with VIX should collapse toward zero (no significant leftover JPY-specific effect). If, instead, a genuine but
smaller/masked classic JPY-safe-haven effect exists, the residual relationship should turn NEGATIVE (JPY
strengthens against the dollar, net of the dollar's own broad strength, when VIX rises) — the classic direction
Hypothesis C originally expected but did not find in the raw, unconditional relationship.

**Named participant**: not a new one — this hypothesis decomposes, rather than newly identifies, the same
flight-to-quality flows already invoked by Hypotheses C, Z, and AA.

## 2. Construction — frozen

For each trading day `t`: `vix_change[t] = VIXCLS[t] − VIXCLS[t-1]` (reused from Hypotheses C and AA, RESEARCH_RULES.md
0.11). `dxy_ret[t] = ln(DTWEXBGS[t+1]) − ln(DTWEXBGS[t])` — the broad dollar index's own contemporaneous
forward return over the identical window as the target below (an explanatory/decomposition covariate, not
itself a forecasting-usable predictor known in advance — explicitly disclosed, §6). `usdjpy_fwd_ret[t] =
ln(close_usdjpy[t+1]) − ln(close_usdjpy[t])` (reused from Hypothesis C's own construction).

**Statistical tool**: ordinary least squares (`statsmodels.api.OLS`), regressing `usdjpy_fwd_ret` on
`[const, vix_change, dxy_ret]` jointly. The coefficient and p-value on `vix_change` — USD/JPY's own residual
sensitivity to VIX changes, after netting out the dollar's own broad contemporaneous move — is the object of
interest. A genuinely new statistical tool for this track (multiple regression, not univariate correlation).

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

For each block, fit the OLS model above and extract the `vix_change` coefficient's own sign and p-value (using
robust/HAC standard errors is not applied here — a disclosed simplification, since the object of interest is
whether the coefficient survives at all next to `dxy_ret`, not a fully robust standard-error estimate; a future
follow-up could use Newey-West standard errors if this result proves decisive enough to warrant it).

**Two possible, both informative outcomes, stated in advance — this is explicitly NOT a standard single-
direction SUPPORTED/NOT-SUPPORTED test, disclosed clearly**:

- **"Fully explained" outcome**: the `vix_change` coefficient is NOT significant (p ≥ 0.05) in BOTH blocks once
  `dxy_ret` is included — USD/JPY's own C-hypothesis relationship is fully accounted for by the general
  dollar-dominance effect, with no leftover JPY-specific signal.
- **"Residual JPY effect" outcome**: the `vix_change` coefficient is significant AND negative (the classic
  safe-haven direction) in at least the development block — a genuine, previously-masked JPY-specific effect
  exists once the dollar's own broad move is controlled for.
- **"Residual same-direction effect" outcome**: the `vix_change` coefficient remains significant AND positive
  — USD/JPY carries some genuine additional (not merely dollar-broad-driven) anomalous sensitivity beyond the
  general dollar effect.

Per RESEARCH_RULES.md 0.20, the specific pattern found is reported and disclosed honestly as-is; no directional
"SUPPORTED" claim is pre-committed to a single sign, since the informative content here is *which* of the
three outcomes above obtains, not a binary pass/fail against one predicted sign. This hypothesis is logged
against the variant budget and its own dev/validation split exactly as every other hypothesis, with its
own decision rule stated precisely as above rather than forced into the track's usual single-sign template.

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_BB_dxy_controlled_vix_decomposition"`, phase 5, trial 28 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw statistical decomposition only — no entry timing, execution modeling, cost analysis, or position sizing.
**`dxy_ret` is a contemporaneous, same-window covariate, not a forecasting-usable predictor** — this analysis
answers "what does the data show once the dollar's own broad move is accounted for," not "can this be traded
in real time," a distinction stated explicitly so this decomposition is never later mistaken for a tradable
signal. No claim is made about causality between the dollar's broad move and USD/JPY's own move (both may be
jointly driven by a common underlying flow) — this is a decomposition of correlation structure, not a causal
identification.
