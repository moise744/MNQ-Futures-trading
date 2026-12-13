# Phase 10 — Monday-RTH Effect: PSR/DSR/CPCV/PBO on the Assembled Strategy

Fills the explicitly-disclosed gap in `strategies/monday_rth_effect_mnq/STRATEGY_DETAILS.md` ("no full
PSR/DSR/PBO/CPCV pass has been run on this assembled strategy"), now that the 2025 one-shot holdout has
confirmed the raw effect (`MONDAY_RTH_STRATEGY_2025_HOLDOUT_RESULTS.md`). Diagnostic Stage-2 strategy
validation on an already-assembled strategy — **not a new hypothesis test, not logged against the MNQ variant
budget** (same convention as every other Phase 10 CPCV/PBO diagnostic this project has run). Script:
`scripts/phase10_monday_rth_effect_full_validation.py`.

## 1. Result summary

| Check | Result | Reads as |
|---|---|---|
| PSR (vs. benchmark 0) | **0.9970** | Clears 0.95 — strong evidence per-trade Sharpe > 0 |
| Thread-level DSR (7 looks: PP/QQ/RR/UU + V1/V2/V3) | **0.9378** | **Does NOT clear 0.95** — close, but short |
| CPCV: fraction of 28 combinatorial paths with mean > 0 | **96.4%** | Direction is highly stable across sub-samples |
| CPCV: mean of path means vs. full-sample mean | +25.15pt vs +25.14pt | Near-identical — no sign of an overfit-driven artifact |
| CPCV: fraction of paths individually significant+material | **32.1%** | Modest — individual 2-group sub-samples are often underpowered alone |
| PBO (V1 vs V2 vs V3 stop-design selection) | **0.5429** | Close to chance — see §3 for why this is not as alarming as it sounds |

## 2. PSR vs. thread-level DSR — a real, disclosed distinction, not a contradiction

PSR (0.9970) asks "is this specific return series' Sharpe ratio distinguishable from zero, given its own
sample size, skew, and kurtosis" — and the answer is a clean yes. **DSR asks the harder question**: "given
that N genuinely distinct looks were taken en route to this specific design (here: the four raw-edge
hypotheses PP→QQ→RR→UU that found and decomposed the pattern, plus the three stop-design variants V1/V2/V3
compared head-to-head in strategy assembly — 7 looks total), does the best-observed Sharpe among them still
clear the bar once benchmarked against what pure chance would produce from that many tries?" **The answer here
is a near-miss, not a clean pass: DSR = 0.9378**, short of the conventional 0.95 threshold. This is the same
kind of honest, disclosed near-miss this project has already reported for H_S (p=0.0560, technically NOT
SUPPORTED under its own frozen rule but not a clean null) — Monday-RTH sits in a comparably nuanced evidentiary
position, not a clean "validated" claim on this specific metric.

**Scope note on this DSR figure, stated explicitly**: this is a *thread-level* DSR (7 looks specific to this
discovery chain), not the *project-wide* DSR benchmark used for H_S (all ~89 logged MNQ trials). The
project-wide aggregate script (`phase5_aggregate_dsr_analysis.py`) has itself become stale since v17.4/17.8 —
several fold_or_split values used by trials logged since then (e.g. "2020-2024 combined (dev+validation)", the
FFF-LLL family's own split string) are not yet in its `YEARS_BY_SPLIT` dict, so running it fresh today would
either crash or silently misclassify recent trials. Modernizing that shared script is a separate, disclosed
maintenance item — not performed here to avoid scope creep on a focused Monday-RTH validation pass. The
thread-level figure is narrower but arguably more directly relevant to the question actually being asked here
("was this specific design's apparent quality a product of how many ways *this thread* could slice the data"),
and — being a smaller trial count (7 vs. ~89) — is *less conservative* than the project-wide benchmark would
be, a real limitation of this specific number, disclosed rather than glossed over.

## 3. CPCV — the pattern is genuinely stable, not overfit

96.4% of the 28 combinatorial 2-group paths show a positive mean edge, and the mean of path means (+25.15pt)
lands almost exactly on the full-sample estimate (+25.14pt) — the single strongest sign an effect is not an
artifact of a specific lucky sub-sample. The weaker figure (32.1% of paths individually clearing significance
*and* materiality) reflects that each 2-group path only contains ~76 trades — genuinely underpowered on its
own, the same reason the 52-trade 2025 holdout alone didn't reach significance either (§2 of the holdout
results doc). This is a sample-size limitation of the combinatorial sub-slices, not evidence against the
effect — read together with the 96.4% directional-stability figure, not in isolation.

## 4. PBO — a real, disclosed near-chance result, but not the alarming reading it looks like at first

A PBO near 0.5 conventionally signals "the in-sample-best variant has no real advantage out-of-sample" — but
the *specific* reason it lands there here is informative and was checked, not assumed: **V1 (no binding
stop) and V2 (RTH-only ATR stop) are nearly economically identical** — both stops rarely bind (0.4%/0% bind
rate on their own respective samples), so their Sharpe ratios are nearly indistinguishable (0.1622 vs. 0.1639)
and IS-vs-OOS selection between the two is close to a coin flip by construction, not evidence of a fragile
overall strategy. **V3 (the fixed, tighter stop) is the one variant that is robustly and consistently worse**
— it was picked as in-sample-best in only 3 of 70 splits, exactly matching the already-disclosed head-to-head
finding that V3 decisively worsened every metric (`MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md` §4). Read
honestly: this PBO figure says "choosing between two structurally-equivalent execution variants is noise" (an
unsurprising, low-stakes finding, since both produce the same near-identical strategy in practice), not "the
underlying Monday-RTH pattern's own existence is in doubt" — that question is addressed by §1's PSR/CPCV
figures and the 2025 holdout, not by this specific PBO check.

## 5. What this changes in the strategy's own stated evidentiary status

`strategies/monday_rth_effect_mnq/STRATEGY_DETAILS.md` and `MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md` are
updated to reflect: PSR strongly supportive; CPCV directionally stable; thread-level DSR and PBO both land as
genuine, disclosed near-misses rather than clean passes. Combined with the 2025 holdout's own independent
replication (p=0.0028 on the full combined sample), the overall picture is **materially stronger evidence than
before this pass, but still not an unqualified "fully validated" claim** in the strictest sense this project's
own DSR bar demands — the same honest, disclosed nuance already applied to H_S, extended here to a second
MNQ candidate rather than either overstating or discarding the result.

## 6. Variant budget / holdout accounting

Not logged against the MNQ variant budget (89/95, 6 remaining, unaffected) — this is Stage-2 validation of an
already-closed discovery thread, not a new hypothesis test. The 2025 one-shot holdout is unaffected by this
entry (already spent, per the prior results doc); no further look at 2025 was taken here — every check in this
report reuses the same combined 2020-2025 trade series already computed and reported.
