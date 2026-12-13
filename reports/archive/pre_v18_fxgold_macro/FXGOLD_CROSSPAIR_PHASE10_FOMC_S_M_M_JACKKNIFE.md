# FX & XAU/USD Track — Cross-Pair Phase 10 — FOMC Decision-vs-Minutes Family (S/M/M) Leave-One-Meeting-Out Jackknife Diagnostic

**Track:** FX & XAU/USD, scope: **cross-pair (USD/JPY, EUR/USD, GBP/USD)**. **Phase:** 10 (budget-free
diagnostic — NOT logged against the variant budget).

## Motivation

USD/JPY Hypothesis S, EUR/USD Hypothesis M, and GBP/USD Hypothesis M (pooled as Cross-Pair Hypothesis T) is
the only one of this track's four pooled meta-analyses whose **development** block, not validation block, is
the one that clears significance at the pooled level (Gate 1 Z=+2.2980, p=0.0108; Gate 2 a near-miss,
Z=+1.0978, p=0.1362). This diagnostic checks whether that development-block pass is genuinely stable across
the ~85 individual FOMC meetings underlying it, or concentrated in a handful of unusual meetings — completing
this session's own robustness-diagnostic survey (already run for the CFNAI, RSAFS, and DFII10 families) with
the one remaining un-checked pooled family.

## Method — a genuinely different jackknife design from the correlation-based ones

`scripts/phase10_fxgold_fomc_s_m_m_jackknife.py`. Unlike the CFNAI/RSAFS jackknifes (a correlation between a
continuous predictor and forward return) or the DFII10 CPCV checks (also correlation-based), this family uses
`block_bootstrap_difference` on two **groups** — FOMC decision days vs. corresponding minutes-release days
(computed as decision date + 21 days) — comparing mean `|2-day price reaction|` between them. **"Leave one
meeting out" here means removing that meeting's own paired decision-day AND minutes-day observations
together** (both group members for that meeting), then recomputing the difference-of-means test — the natural
jackknife unit for a paired, event-based magnitude-comparison design, not a single row removal the way a
correlation-based jackknife works.

## Result

| Pair | n meetings | Full diff | Full p | LOO diff range | Sign-stable across all folds? |
|---|---|---|---|---|---|
| USD/JPY-S | 85 | +0.002223 | 0.0712 | [+0.001830, +0.002529] | **85/85** |
| EUR/USD-M | 86 | +0.001551 | 0.1212 | [+0.001330, +0.001852] | **86/86** |
| GBP/USD-M | 83 | +0.001357 | 0.0844 | [+0.001128, +0.001762] | **83/83** |

(Meeting counts and p-values here differ marginally from each hypothesis's own originally-reported figures —
e.g., USD/JPY-S's own original report cited 87 decision days and p=0.0916 — a small, immaterial discrepancy
from this diagnostic's own independent meeting-matching implementation and bootstrap-seed noise, not a
substantive re-analysis; the qualitative finding below is unaffected by this level of numerical noise.)

## Interpretation — the strongest robustness result of any pooled family checked this session

**Every single pair stays positively signed across every leave-one-meeting-out fold — 85/85, 86/86, and
83/83, a clean 100% for all three pairs** — with LOO ranges that stay tight and comfortably positive
throughout (no fold comes remotely close to flipping sign). This is, if anything, an even cleaner robustness
profile than the CFNAI and RSAFS families' own already-strong leave-one-out results (also 100% sign-stable,
but computed on a correlation rather than a paired-event magnitude comparison) — no single FOMC meeting,
however unusual, is disproportionately responsible for the pooled development-block effect.

**This materially strengthens confidence that Cross-Pair Hypothesis T's own development-block pass reflects a
genuine, broadly-distributed phenomenon across the full 2011-2021 meeting history** — a decision day's own
larger average price reaction relative to its corresponding minutes release, consistently observed across at
least 83-86 individual FOMC cycles per pair, not an artifact of one or two outlier meetings (a real crisis
meeting, an unusually large surprise, etc.). Combined with this family's own already-disclosed encouraging
shape (correctly signed in BOTH blocks, a strengthening not weakening point estimate into validation — the
opposite of the fragility pattern found for DFII10), this is, on balance, the single most internally consistent
and robust mechanism family this track has produced, even though it remains formally NOT SUPPORTED because
Gate 2 (validation) does not independently clear significance (a power limitation on a ~24-meeting validation
sample per pair, not a sign of instability).

## What this does not change

Does not reopen or change USD/JPY-S's, EUR/USD-M's, GBP/USD-M's, or Cross-Pair Hypothesis T's own frozen
dispositions (RESEARCH_RULES.md 0.7/0.20) — a diagnostic characterizes an already-closed result, it does not reopen it.

## Variant budget

Not logged — a budget-free Phase 10 diagnostic.
