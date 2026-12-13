# Evidence-Gathering: The "Lunch Effect" (Morning Trend Resumes Afternoon After Quiet Midday) — Directionally Suggestive, Not Significant

**Not a pre-registered hypothesis test.** Real, specifically-named practitioner/academic concept (QuantPedia
has a dedicated article, "Lunch Effect in the U.S. Stock Market Indices"; also present in this project's own
video-transcript reading notes). Genuinely distinct from the already-tested `LIQUIDITY_CONDITIONED_BREAKOUT_
EVIDENCE_GATHERING.md` candidate — that conditioned an ordinary breakout signal's reliability on the
low-liquidity lunch window; this tests whether the *morning trend itself* resumes in the afternoon,
conditional on lunch being genuinely quiet.

## 1. The claim

Mechanism (0.6): lunch (~11:30–13:30 ET) is MNQ's thinnest-liquidity window (already sanity-checked in the
liquidity-conditioned-breakout candidate — volume dips ~45% from the open). A quiet lunch (low range) reflects
genuine consolidation, not a change of view; once higher-liquidity afternoon flow returns, the morning trend
should be more likely to resume. A volatile/reversing lunch instead suggests the morning trend was already
breaking down. MNQ 1-minute bars, 2020-2023, 998 usable days.

## 2. Results

**Check 1 (unconditional morning→afternoon continuation)**: clean null, r=+0.029, p=0.475.

**Check 2 (does the relationship strengthen specifically when lunch is quiet — the actual claim)**:
**directionally consistent but not significant** — quiet-lunch half r=+0.066 (p=0.174), volatile-lunch half
r=+0.006 (p=0.916). The quiet-lunch correlation is meaningfully larger than the volatile-lunch one, in the
predicted direction, but neither individually clears conventional significance.

**Check 3 (economic significance, quiet-lunch subset, trading rule)**: mean P&L=+5.656pt/trade, **p=0.083** —
borderline, positive, but not significant.

**Check 4 (year breakdown, quiet-lunch subset)**: only 2022 individually significant (r=+0.267, p=0.035,
n=63 — a small subsample). 2020/2021/2023 all null with mixed signs.

## 3. Follow-up refinement: continuous interaction regression (more statistically efficient than the median split)

Not a new candidate — a more efficient test of the same claim, replacing the arbitrary quiet/volatile median
split with a continuous interaction term: `afternoon_ret ~ morning_ret + lunch_range_z + morning_ret ×
lunch_range_z` (lunch_range standardized). Theory predicts a **negative** interaction coefficient (higher
lunch range weakens the morning→afternoon continuation link).

**A useful cautionary result in its own right**: naive OLS shows the interaction coefficient at −0.0743 with
p=0.002 — looks decisive. But naive OLS p-values don't account for the autocorrelation in overlapping/adjacent
trading days. The **block-bootstrap version of the same coefficient gives p=0.0828** — borderline, not
significant, CI=[−0.150, +0.011] just barely spanning zero. This is the same gap between naive and
properly-blocked significance testing this project has repeatedly needed to guard against.

**Year breakdown of the interaction coefficient**: 2020 −0.121 (p=0.004), 2021 −0.064 (p=0.103), 2022 −0.133
(p=0.018), 2023 **+0.123** (p=0.126, the only sign flip, itself not significant). **Three of four years point
the theory-consistent direction** — more internally consistent than most other candidates this session,
though still short of a robust, pooled-significant result.

## 4. Disposition — SUPERSEDED 2026-08-10, now formally tested and closed

**No longer open.** This candidate was elevated to a genuine, pre-registered Phase 5 hypothesis (Hypothesis T,
`reports/PHASE5_HYPOTHESIS_T_PREREGISTRATION.md` / `_RESULTS.md`), using the exact continuous-interaction
construction from §3 above, tested for the first time on the 2024 validation block (out-of-sample from
everything explored here). Result: **NOT SUPPORTED, borderline** — interaction coefficient −0.0659,
block-bootstrap p=0.0504 (just short of α=0.05), correctly signed and consistent in magnitude with this
document's own −0.0743/p=0.0828 estimate. Formally closed per its own pre-registered decision rule; see
Hypothesis T's own results report for the full write-up, including why two consistent-but-short-of-significance
independent samples is a materially different picture from a clean null. Original disposition text (superseded,
preserved below for history): "Still open, not closed — directionally suggestive at every construction tried
(median split and continuous interaction), consistently short of significance, and now with better within-year
consistency (3/4 years same-signed) than typical for this session's closed candidates. This looks more like a
genuine power/sample-size limitation than an artifact-driven false lead — worth prioritizing for revisit if
this project's corpus is ever extended beyond the current 2020-2023 development block. No variant-budget cost
(both the original and this follow-up remain Discovery-phase, no decision rule applied)."
