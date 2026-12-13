# FX & XAU/USD Track — Cross-Pair Hypothesis DD Pre-Registration: DFII10 Real Yield, Pooled 3-Pair Stouffer Meta-Analysis

**Track:** FX & XAU/USD, ledger: **USD/JPY** (this hypothesis tests a pooled combination across all three
pairs, not any single pair — logged to the USD/JPY ledger per the same disclosed convention already used for
Hypothesis T's own pooled FOMC decision-vs-minutes meta-analysis). **Phase:** 5, trial 30 of the declared 40.
**Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — resolving the open question explicitly named in the just-closed DFII10 family's own results

USD/JPY Hypothesis CC, EUR/USD Hypothesis AA, and GBP/USD Hypothesis AA all tested the identical DFII10
(10-year TIPS real yield) construction and all three found correctly-signed, underpowered near-misses at the
primary 1-day horizon in both development and validation blocks — a genuinely notable 6-of-6 directional
consistency (no individual pair significant, but zero sign disagreements across three pairs and two blocks).
GBP/USD-AA's own results explicitly named a pooled cross-pair Stouffer combined-p-value test as the legitimate
way to determine whether this consistent-but-individually-underpowered pattern reflects a genuine, if modest,
real-yield effect or is a chance alignment. This hypothesis performs that test, directly modeled on this
track's own existing precedent (Hypothesis T, the FOMC decision-vs-minutes pooled meta-analysis) — no new
price data, a genuinely distinct statistical design per RESEARCH_RULES.md 0.19 (combining already-computed p-values
and effect directions, not a new correlation test).

## 2. Construction — frozen

**Stouffer's method** (weighted Z-score combination), applied separately to each of the two gates:

- **Gate 1 (development block)**: combine the three pairs' own already-computed development-block p-values
  and effect directions (USD/JPY-CC: r=+0.0246, p=0.3276; EUR/USD-AA: r=−0.0349, p=0.1076; GBP/USD-AA:
  r=−0.0204, p=0.5024 — each pair's own effect direction is first normalized so that "correctly signed"
  maps consistently, since USD/JPY's own sign convention is the mirror-opposite of EUR/USD's and GBP/USD's own).
  Weight equally (`n_i` per pair is comparable in each case, ~3,200-3,350 observations) per Stouffer's standard
  unweighted variant, matching Hypothesis T's own already-established convention.
- **Gate 2 (validation block)**: identical combination using each pair's own already-computed validation-block
  p-values (USD/JPY-CC: p=0.1472; EUR/USD-AA: p=0.1136; GBP/USD-AA: p=0.1244).

**Statistical tool**: Stouffer's Z-score method, `Z = Σz_i / sqrt(k)` where `z_i` is each pair's own one-tailed
z-score in the predicted direction and `k=3`, reused directly from Hypothesis T's own implementation (RESEARCH_RULES.md
0.11).

## 3. Decision rule

Gate 1 (combined dev-block Z): α=0.05, one-tailed in the predicted direction. Gate 2 (combined validation-block
Z): identical, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED as pooled, additional cross-pair evidence, distinct from and not reopening any of the
  three underlying per-pair hypotheses' own frozen dispositions (RESEARCH_RULES.md 0.7/0.20).

## 4. Disclosed methodological limitation, stated in advance (matching Hypothesis T's own disclosure standard)

Stouffer's method assumes independent samples. All three pairs are tested against the identical DFII10 series
and, for USD/JPY and the other two pairs, share substantially overlapping calendar dates and — to varying
degrees — a common USD-denominated pricing factor (per this session's own OLS-decomposition findings). The true
effective sample size is therefore smaller than the nominal three-pair weighting implies; any resulting p-value
should be read as suggestive, not a rigorously independent combined test, exactly as already disclosed for
Hypothesis T.

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_DD_dfii10_pooled_stouffer"`, phase 5, trial 30 of the declared 40, logged to the
USD/JPY ledger per this pre-registration's own disclosed convention (§1).

## 6. What this pre-registration explicitly does not claim

New, additional cross-pair evidence only — does not reopen or change any of the three underlying per-pair
hypotheses' own frozen NOT SUPPORTED dispositions (RESEARCH_RULES.md 0.7/0.20). No entry timing, execution modeling,
cost analysis, or position sizing.
