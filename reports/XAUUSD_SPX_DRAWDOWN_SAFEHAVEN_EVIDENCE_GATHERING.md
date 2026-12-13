# XAU/USD: Does an SPX Extreme Drawdown Predict a Safe-Haven Flow into Gold?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.139)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used). **Tested purely on independent merit** — not chosen for, or evaluated against, any existing candidate's own historical losing months, per the owner's own explicit standing instruction (2026-09-06) against portfolio-level overfitting.

## 1. Construction

A genuinely fresh, independently-motivated cross-asset mechanism: does a multi-day S&P 500 extreme decline (already-owned data, full 1970-2026 coverage) predict a forward XAU/USD move via a "flight to safety" account? `scripts/xauusd_spx_drawdown_safehaven_evidence_gathering.py`. Distinct from the already-NULL multi-day extreme-move-IN-GOLD-ITSELF construction (v22.130) and from the MNQ-vs-SPX relative-strength screen (v22.44, which tested MNQ's own return, not gold's).

**Mechanism, named loser**: SAFE-HAVEN account (flight to gold during equity stress) vs. CORRELATED-LIQUIDATION account (margin calls force selling across all assets including gold, as in March 2020's own initial phase), both tested equally.

## 2. Result — pooled two-block test

| Block | 3d | 5d |
|---|---|---|
| Dev (n=94) | not sig., correlated-liquidation-leaning | not sig., correlated-liquidation-leaning |
| Validation (n=94) | **p=0.0073**, safe-haven | **p=0.0073**, safe-haven |

This hits the exact dev-insignificant/validation-significant asymmetry Part I §10 flags as suspicious — an immediate year-by-year replication check was run before drawing any conclusion.

## 3. Year-by-year replication (required per Part I §10)

| Year | n | mean | p | Lean |
|---|---|---|---|---|
| 2020 | 32 | +0.003524 | 0.671 | safe-haven |
| 2021 | 33 | −0.004557 | 0.353 | correlated-liquidation |
| 2022 | 32 | −0.004258 | 0.115 | correlated-liquidation |
| 2023 | 33 | +0.003123 | 0.631 | safe-haven |
| 2024 | 32 | +0.005334 | 0.351 | safe-haven |
| 2025 | 32 | **+0.022419** | **0.0000** | safe-haven, significant |

**The pooled validation significance traces almost entirely to 2025 alone** — its own point estimate (+2.24%) is roughly 4-7x larger than any other year, and it is the only individually significant year. 2023 and 2024 lean the same (safe-haven) direction but are nowhere near significant on their own. Pre-2023, the pattern is inconsistent (2020 safe-haven, 2021-2022 correlated-liquidation) — essentially noise.

## 4. Classification

**MARGINAL, at the weaker end** — this is a close instance of the "pooled significance traces to a single unusual year" pattern this program has repeatedly calibrated against (the v19.30 placebo diagnostic's own lesson). 2025 was a genuinely unusual year for both gold (a sustained bull run, cf. `XAUUSD_ARLB1`'s own weekend-gap-fill screen also tracing to 2024-2025) and broader risk sentiment; whether this reflects a real, strengthening safe-haven relationship or a coincidental one-year concentration cannot be determined from this sample alone. Not escalated further this session, consistent with the anti-post-hoc-rescue discipline (Part I §12) — no cost check or MAE/MFE analysis is warranted for a candidate that does not clear even a lenient reading of the two-gate standard.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
