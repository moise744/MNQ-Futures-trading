# MNQ Phase 10 — Hypothesis YYY (1-Minute Rejection-Wick, Wrong-Signed Continuation Finding): CPCV/PSR Robustness Check

**Budget-free diagnostic, not a new hypothesis test — no variant-budget cost.** Reuses Hypothesis YYY's own
already-frozen, already-closed dev-block construction exactly as specified
(`scripts/phase5_hypothesis_yyy_1min_rejection_wick_reversal.py`), purely to check whether its decisive
wrong-signed dev-block result (mean=−0.2430pt, p=0.0090, n=29,836) is a stable pattern across the dev block's
own sub-periods — the same convention already applied to Hypothesis XXX
(`PHASE10_HYPOTHESIS_XXX_CPCV_ROBUSTNESS.md`). **This is a stability check only; it does not reopen, re-sign,
or act on YYY's own frozen decision rule (NOT SUPPORTED, per RESEARCH_RULES.md 0.7) in any way.** Script:
`scripts/phase10_hypothesis_yyy_cpcv.py`.

## 1. Results

**PSR** (is the dev-block Sharpe distinguishable from zero): per-trade Sharpe −0.0163, **PSR=0.0030** — very
strongly confirms the negative direction is not noise-around-zero (a PSR this close to 0, rather than near 1,
is the expected signature of a genuinely negative Sharpe at this sample size, consistent with the already-known
p=0.0090 significance).

**CPCV path-stability** (8 chronological groups, all C(8,2)=28 combinatorial 2-group paths, evaluated for
significance/materiality **in the observed negative direction** — not YYY's own originally-predicted positive
direction, since this diagnostic exists to characterize the actual finding, not to re-litigate the frozen rule):

| Metric | Value |
|---|---|
| Mean of path means | −0.2430pt (matches the full-sample single estimate exactly) |
| Std of path means | 0.2047pt |
| Min / Max path mean | −0.6201pt / +0.1394pt |
| Fraction of paths negative-signed (matching direction) | 89.3% |
| Fraction of paths individually significant in that direction | **28.6%** |
| Fraction of paths meeting both significant AND material (<−0.5pt) | **14.3%** |

**Year-by-year breakdown**:

| Year | n | Mean | p |
|---|---|---|---|
| 2020 | 7,511 | −0.0319pt | 0.792 |
| 2021 | 7,524 | −0.1705pt | 0.236 |
| 2022 | 7,400 | **−0.5551pt** | **0.012** |
| 2023 | 7,401 | −0.2187pt | 0.145 |

## 2. Interpretation — a striking cross-hypothesis parallel: 2022 is, once again, where the real signal lives

**This is the same concentration pattern already found for XXX**, now confirmed independently on a completely
different construction (wick-dominance reversal vs. Bollinger-band touch, opposite predicted directions,
disjoint signal logic). 89.3% of CPCV paths land on the correct (negative) sign, but only 28.6% are
individually significant alone — most of the pooled dev-block effect is not, by itself, distinguishable from
noise in an arbitrary sub-slice. The year breakdown makes the source explicit: **2022 alone** is both
significant and, at −0.5551pt, more than **double** the pooled dev-block mean in magnitude; 2020 shows
essentially nothing; 2021 and 2023 are weak, non-significant intermediate cases.

**This is now the third independent construction this session pointing to 2022 as an unusually informative
regime for MNQ's own 1-minute price action** — after (1) H_S's own already-documented volatility-regime
sensitivity (2022 H1 independently confirmed as an 89.9th-percentile-realized-volatility outlier,
`PHASE6_HYPOTHESIS_S_VOLATILITY_REGIME.md`), and (2) Hypothesis XXX's own near-miss Bollinger/ATR-stop signal
(`PHASE10_HYPOTHESIS_XXX_CPCV_ROBUSTNESS.md`), both entirely independent hypotheses. **Notably, a
straightforward realized-volatility median-split regime filter was already tested directly on XXX's own
construction (Hypothesis AAAA) and FAILED out-of-sample** (`PHASE5_HYPOTHESIS_AAAA_RESULTS.md`) — so whatever
made 2022 different for these signals is evidently not fully captured by a simple trailing realized-volatility
level alone. This is an honest, disclosed open question, not a resolved one: three independent signals all
concentrating their real information content in the same single calendar year is a genuinely notable pattern
worth naming explicitly for any future MNQ research session, but it does not, on its own, constitute a validated
regime-conditioning rule — the one direct attempt to operationalize it (AAAA) already falsified the simplest
candidate explanation.

## 3. Disposition

**Does not change YYY's own frozen disposition (NOT SUPPORTED — wrong-signed relative to its own predicted
reversal direction)** — that decision stands exactly as reported, and this diagnostic does not elevate the
observed negative-direction finding to any kind of validated continuation claim (RESEARCH_RULES.md 0.7). What this adds
is a second, independently-derived data point in the "2022 was an unusually informative year for MNQ's 1-minute
microstructure" pattern — recorded here as an open research observation for a future session, not acted on
further in this one, since AAAA already showed the most obvious operationalization (a volatility-level filter)
does not generalize.

## 4. Variant budget

**No cost.** Budget-free Stage 2/robustness diagnostic on an already-closed hypothesis's own already-computed
dev-block signal, matching the precedent already established for XXX, H_S, and Monday-RTH. **MNQ track: 104 of
105 used, 1 remaining — unchanged by this entry.**
