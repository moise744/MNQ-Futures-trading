# MNQ — Continuation After a High-Volume Level Test ("Absorption" Reframed)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.6)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 0/60 used throughout).
**Script:** `scripts/mnq_continuation_after_absorption_evidence_gathering.py`

## 1. A critical methodological caveat, stated up front

**This screen's own result is not a second, independent confirmation of anything — it is the mathematically necessary mirror image of v22.6's own already-reported result**, on the *identical* event population, with the entry direction inverted. For any pair of exactly opposite trade directions on the same price path: `mean_signed_return_continuation ≡ −mean_signed_return_fade` exactly, and `MFE_continuation ≡ MAE_fade` / `MAE_continuation ≡ MFE_fade` exactly (the favorable excursion of one direction is, by construction, the adverse excursion of the other). This screen was run to give the genuinely profitable direction its own name, report, and trade-level analysis — not because it constitutes fresh statistical evidence beyond what v22.6 already established. Treating this as a second independent two-gate pass, on top of v22.6's own, would double-count a single finding — exactly the kind of error this project's own discipline exists to prevent, and is flagged here explicitly rather than left implicit.

## 2. Construction

Identical MARKET STATE/EVENT/MICROSTRUCTURE-REACTION definitions as v22.6 (prior RTH day's own high/low, tested by top-tercile causal volume within a volatility-scaled tolerance, without breaking). ENTRY = *in the same direction as the test* (continuation/breakout-anticipation) rather than v22.6's own fade, at the test bar's own close. Same dev 2020-2022/validation 2023-2025 split, same event population.

## 3. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) | MAE/MFE ratio |
|---|---|---|---|---|---|
| Dev | 712 | +0.000100 (0.135) | +0.000175 (0.121) | **+0.000259 (0.0473)** | **1.142** |
| Val | 696 | +0.000026 (0.521) | +0.000093 (0.053) | **+0.000185 (0.0187)** | **1.086** |

Exactly the mirror image of v22.6, as expected: both blocks clear significance at 15m with the same (now positive/favorable) sign, and the MAE/MFE ratio is now favorable (above parity) in both blocks — the exact reciprocal of v22.6's own unfavorable ratios (0.876→1.142, 0.921→1.086).

## 4. Interpretation and classification

Because this is the identical statistical test as v22.6 with the label inverted, it is classified using the same evidentiary weight, not double-counted: **PROMISING/EXPLORATORY** — both gates clear, same sign, favorable MAE/MFE in both blocks, on a candidate whose own reference level (prior-day high/low) is genuinely objective and whose own volume-based trigger is genuinely OHLC+volume-native (no MBO required). This is one of the cleanest two-gate-passing directional candidates this 45+-screen program has produced, alongside the clustering-ratio magnitude finding (v22.1) — but unlike that one, this is a genuine **Question B (direction)** result, and per §6/§16's own economic-materiality framework, the next steps before this can be considered further are:

1. **Not yet done — robustness/parameter perturbation** (Part I §11): the 10% tolerance fraction and the top-tercile volume threshold were both chosen once, not perturbed. A genuinely robust mechanism should not depend on these exact values; nearby choices (e.g. 5%/15% tolerance, top-quartile/top-half volume) should be checked before this candidate is trusted further.
2. **Not yet done — replication** (Part I §11): a year-by-year check, given this project's own repeated finding that pooled two-block passes can still concentrate in one or two unusual years (the v20.9 placebo diagnostic's own lesson).
3. **Not yet done — realistic costs** (§17): the MAE/MFE ratios (1.142, 1.086) are real but modest; whether they survive MNQ's own realistic commissions, fees, and slippage has not yet been checked.

None of these were run in this screen to avoid conflating "report the correctly-signed candidate cleanly" with "declare it validated" — this screen's own job was the former only.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.

## 5. Addendum (2026-09-04) — year-by-year replication check

`scripts/mnq_continuation_after_absorption_replication_by_year.py`. Per item 2 above (replication, Part I §11), and this program's own recurring lesson that a pooled two-block pass can still concentrate in one or two unusual years (v20.9's own placebo diagnostic). Scoped narrow: 15-minute horizon only (the one horizon that cleared significance in both original blocks), one cell per year, 2020-2025.

| Year | n | mean_signed_ret | p | MAE/MFE ratio |
|---|---|---|---|---|
| 2020 | 228 | +0.000392 | **0.0493** | 1.235 |
| 2021 | 235 | +0.000106 | 0.651 | 1.106 |
| 2022 | 249 | +0.000372 | 0.286 | 1.158 |
| 2023 | 246 | +0.000093 | 0.454 | 0.997 |
| 2024 | 218 | +0.000224 | **0.0220** | 1.139 |
| 2025 | 232 | +0.000255 | 0.138 | 1.119 |

**6 of 6 years positively signed — no dissenting year, no sign flip anywhere** — and the MAE/MFE ratio is at or above parity in every single year (2023's own 0.997 is the only year not strictly favorable, and it is essentially exactly at parity, not unfavorable). Only 2 of 6 years individually clear conventional significance (2020, 2024), which is unsurprising given the modest per-year sample (~230 events); the more informative signal here is the complete absence of sign instability or ordering reversal that has characterized most of this program's own other conditioning/regime-split attempts this session (contrast directly with v22.2's own regime split, where the tercile ordering flipped outright between blocks).

**This is now the most robustly-replicated directional candidate this 45+-screen program has produced**: a genuine two-gate pass (dev/validation) *plus* 6/6-year sign consistency *plus* 6/6-year MAE/MFE at-or-above parity. Still not escalated beyond PROMISING/EXPLORATORY — this remains Discovery-phase work, and the outstanding items from §4 above (robustness/parameter perturbation, realistic costs) are unaffected by this replication check and still required before any further escalation. But this candidate's own overall evidentiary shape is genuinely the strongest directional finding in the program's own record to date.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.

## 6. Addendum (2026-09-04) — parameter-robustness check

`scripts/mnq_continuation_after_absorption_robustness_check.py`. Per Part I §11's own threshold-artifact-risk discipline. Grid: tolerance fraction ∈ {0.05, 0.10 (original), 0.15, 0.20} × volume tercile ∈ {0.50 (top half), 0.667 (original, top tercile), 0.75 (top quartile)}, 12 combinations, 15-minute horizon, pooled 2020-2025 (out-of-sample generalization already separately established by §4/§5 above; this check is specifically about parameter sensitivity).

| tol_frac | vol_tercile | n | mean_ret | p | sig | MFE/MAE |
|---|---|---|---|---|---|---|
| 0.05 | 0.500 | 1,276 | +0.000209 | 0.0160 | YES | 1.093 |
| 0.05 | 0.667 | 1,245 | +0.000218 | 0.0150 | YES | 1.094 |
| 0.05 | 0.750 | 1,205 | +0.000205 | 0.0280 | YES | 1.073 |
| 0.10 | 0.500 | 1,431 | +0.000179 | 0.0100 | YES | 1.096 |
| **0.10** | **0.667 (original)** | 1,408 | +0.000229 | 0.0020 | YES | 1.118 |
| 0.10 | 0.750 | 1,381 | +0.000243 | 0.0010 | YES | 1.116 |
| 0.15 | 0.500 | 1,535 | +0.000167 | 0.0180 | YES | 1.098 |
| 0.15 | 0.667 | 1,513 | +0.000188 | 0.0110 | YES | 1.105 |
| 0.15 | 0.750 | 1,490 | +0.000186 | 0.0070 | YES | 1.099 |
| 0.20 | 0.500 | 1,622 | +0.000136 | 0.0500 | no | 1.081 |
| 0.20 | 0.667 | 1,610 | +0.000159 | 0.0340 | YES | 1.086 |
| 0.20 | 0.750 | 1,584 | +0.000168 | 0.0250 | YES | 1.086 |

**All 12 cells positively signed — no exceptions. 11 of 12 individually significant** (the one miss, tol=0.20/vol_tercile=0.50, lands at p=0.0500, exactly the boundary, not a collapse). **The MFE/MAE ratio is favorable in all 12 cells and remarkably stable** (1.073–1.118, a narrow band). The originally-chosen combination (tol=0.10, vol_tercile=0.667) sits comfortably within this stable region — one of the stronger cells, not an isolated peak the mechanism depends on. This is a clean pass of the threshold-artifact-risk check: the effect does not depend on one improbably precise parameter choice.

Combined with §4/§5 above, this candidate has now cleared: a genuine two-gate dev/validation pass, 6-of-6-year replication with zero sign instability, and a fully robust 12-cell parameter grid with zero sign instability. This is the most thoroughly-evidenced Discovery-phase candidate this program has produced. The one remaining outstanding item before further escalation is realistic costs (§17).

## 7. Addendum (2026-09-04) — realistic-cost check

`scripts/mnq_continuation_after_absorption_cost_check.py`. Per §17: an edge is never called tradable merely because its gross statistical result is significant. Assumed round-turn cost, disclosed as engineering judgement (Part VI), not independently verified: $3.00 = 1.5 MNQ index points ($2/point contract multiplier) — a deliberately conservative single figure (representative mid-range retail commission/fees plus 1 tick of assumed slippage), not a sensitivity sweep. Computed on real point-value forward returns at the 15-minute horizon (not log returns), so results are directly interpretable as MNQ points and dollars.

| Block | n | Gross mean (p) | Net mean (p) | Cost as % of gross |
|---|---|---|---|---|
| Dev | 712 | +3.987 pts (**0.0347**) | +2.487 pts (0.244, not sig) | 37.6% |
| Val | 696 | +3.976 pts (**0.0200**) | +2.476 pts (0.139, not sig) | 37.7% |
| Pooled (reference) | 1,408 | +4.120 pts (**0.0013**) | +2.620 pts (**0.0440**) | 36.4% |

**Honest, nuanced result — this does not fully clear the two-gate standard net of costs, but it does not fail cleanly either.** The disclosed cost assumption consumes roughly 37% of the gross edge in every cut. The *point estimate* of the net edge is real, positive, and remarkably stable across all three cuts (≈2.5 points, not collapsing toward zero and not reversing sign) — but **individually, neither the development nor the validation block clears conventional significance net of costs** (only the larger pooled sample does, p=0.044). This reads as a genuine statistical-power limitation at the current per-block sample size (~700 trades), not a sign-instability or magnitude-degradation problem of the kind that has characterized most of this program's own other candidates — the net point estimate barely moves between dev, validation, and pooled. But per this project's own explicit, repeatedly-learned lesson that pooled-only significance is not sufficient on its own (Part I §10, the very discipline this candidate's own workup has otherwise satisfied at every other stage), **this candidate's own net-of-cost tradability claim is not yet established at the two-gate standard**, even though its gross statistical case remains exceptionally strong (two-gate pass, 6/6-year replication, 12/12-cell parameter-robustness pass, all sign-consistent) and its net point estimate is directionally and materially consistent with a real, small, cost-surviving edge.

**This is now the specific, concrete gap between this candidate and any case for moving toward formal pre-registration** (which would consume MNQ-OHLC variant budget, 0/60 used) — not a fresh weakness discovered late, but the natural next question once every earlier stage had already been cleared. Not decided here: whether to (a) treat the pooled net-significant result plus the exceptionally stable and consistent gross/net evidentiary record as sufficient justification to proceed to formal pre-registration despite the individual-block net-of-cost power shortfall, (b) seek a higher-quality, more selective subset of this same event population (at the cost of Part I §12's own anti-post-hoc-narrowing discipline, which would require any such narrowing to be independently motivated, not fitted to the data already seen), or (c) hold this candidate here as the program's own best-documented Discovery-phase result and continue mechanism-inventory work elsewhere.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
