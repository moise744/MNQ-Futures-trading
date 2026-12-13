# FX & XAU/USD Track — Cross-Pair Phase 5 — Hypothesis LL Pre-Registration: CPI Volatility Impact, Pooled 3-Pair Stouffer Meta-Analysis

**Track:** FX & XAU/USD, scope: **cross-pair (USD/JPY, EUR/USD, GBP/USD)**. **Phase:** 5, trial 38 of USD/JPY's
own declared 40 (logged to the USD/JPY ledger per this track's own established convention — Hypotheses T and
DD were logged there too). **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20). A pooled meta-
analysis of three already-closed, individually pre-registered results — USD/JPY Hypothesis GG, EUR/USD
Hypothesis II, GBP/USD Hypothesis HH — combining them via Stouffer's weighted Z-score method. **No new price
data is collected or re-analyzed**; this is a meta-analysis of already-frozen results, a genuinely distinct
statistical design from any individual per-pair test (RESEARCH_RULES.md 0.19), directly named as the well-motivated
next step in GBP/USD-HH's own results.

## 1. Motivation

The three already-closed CPI-magnitude tests show a genuinely notable pattern: USD/JPY-GG is a decisive null
in both blocks (dev p=0.9500, validation p=0.3652); EUR/USD-II and GBP/USD-HH both show a weak/near-miss
development block alongside a strong, nearly-identical validation-block pass (EUR/USD p=0.0004, GBP/USD
p=0.0008, point estimates within 4% of each other). A pooled test asks whether the *combined* evidence across
all three pairs clears significance at each gate — informative regardless of whether any individual pair does,
exactly the question this track's own established pooled-meta-analysis precedent (Hypotheses T, DD, JJ) was
designed to answer.

## 2. Construction — frozen, reusing the already-established signed one-tailed Stouffer method

**Methodological note, frozen here before combining**: this family's own dev-block inputs are NOT uniformly
correctly signed (EUR/USD-II's own dev result was wrong-signed) — matching Hypothesis JJ's own situation, not
Hypotheses T's or DD's (whose inputs were all correctly signed on the block being combined). Per the same
correction already disclosed and applied in JJ's own pre-registration, each input is converted to a properly
SIGNED one-tailed p-value in its own predicted direction before combining: `p_one = p_two/2` if correctly
signed, `p_one = 1 − p_two/2` if wrong-signed — the standard, correct Stouffer construction for directionally-
mixed inputs, not the two-sided-p-value shortcut valid only when every input already agrees in sign.

**Inputs, reused verbatim from each pair's own already-closed results** (no re-analysis):

Development block (Gate 1):
- USD/JPY-GG: p_two=0.9500, correct=True, n=4,360 (147 CPI + 4,213 ordinary days)
- EUR/USD-II: p_two=0.5872, correct=**False**, n=4,367 (147 CPI + 4,220 ordinary days)
- GBP/USD-HH: p_two=0.3756, correct=True, n=4,349 (147 CPI + 4,202 ordinary days)

Validation block (Gate 2):
- USD/JPY-GG: p_two=0.3652, correct=True, n=937 (36 CPI + 901 ordinary days)
- EUR/USD-II: p_two=0.0004, correct=True, n=937 (36 CPI + 901 ordinary days)
- GBP/USD-HH: p_two=0.0008, correct=True, n=929 (36 CPI + 893 ordinary days)

**Statistical tool**: Stouffer's weighted Z-score method, weight = √n per pair, matching Hypotheses T/DD/JJ's
own already-established convention exactly.

## 3. Statistical test and decision rule

Gate 1 (dev, pooled): combined Z-score, α=0.05, one-tailed. Gate 2 (validation, pooled): identical method, run
and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED (a pooled raw-edge finding only, 0.2).

## 4. Variant-budget logging

`hypothesis_id="FXGOLD_CROSSPAIR_LL_cpi_pooled_stouffer"`, phase 5, trial 38 of USD/JPY's own declared 40
(the same disclosed logging convention used for Hypotheses T, DD, JJ — a single trial logged to one ledger, not
a merge of the three pairs' own separate budgets, per RESEARCH_RULES.md 0.24 pt.8's never-pooled-budget rule).

## 5. What this pre-registration explicitly does not claim

Does not reopen or change any of the three underlying per-pair hypotheses' own frozen dispositions (RESEARCH_RULES.md
0.7/0.20) — new, additional cross-pair evidence, distinct from the individual claims. The same Stouffer
independence-assumption caveat already disclosed for Hypotheses T/DD/JJ applies here too: the three pairs are
not fully independent samples (they share a common CPI-release calendar and, to some degree, a common global
dollar-strength driver), so the combined p-value should be read as suggestive, not a rigorously independent
test. Raw edge / volatility-magnitude finding only — no direction, no cost analysis, no execution modeling.
