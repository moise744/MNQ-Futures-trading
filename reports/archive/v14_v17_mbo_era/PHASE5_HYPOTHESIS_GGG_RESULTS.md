# MNQ Phase 5 — Hypothesis GGG Results: NOT SUPPORTED — Correctly Signed, Cost-Clearing, But Weaker Out-of-Sample

**Result: NOT SUPPORTED — correctly signed and cost-clearing on both blocks, but the validation-block effect
shrank substantially from the dev block and fell short of significance (p=0.096), a different pattern from
FFF's own near-miss (where the validation estimate was actually larger).** Executed exactly as pre-registered
in `reports/PHASE5_HYPOTHESIS_GGG_PREREGISTRATION.md`. Script: `scripts/phase5_hypothesis_ggg_real_yield_mnq.py`.

## 1. Result

| Block | n | r | p | Mean edge (pts) | vs. 2.0pt floor |
|---|---|---|---|---|---|
| Dev (2020-2023) | 1,037 | −0.1679 | 0.0000 | +25.35 | Clears |
| Validation (2024) | 260 | −0.1091 | **0.0960** | +12.15 | Clears |

**Gate 1 (dev correlation, predicted negative): PASS. Gate 2 (dev cost floor): PASS. Gate 3 (validation
correlation): FAIL.** Decision: **NOT SUPPORTED**.

## 2. A different failure pattern than FFF's own near-miss

Unlike FFF (where the validation-block point estimate was *larger* than dev, and the shortfall was purely a
small-sample power problem), GGG's validation-block correlation is **weaker** than dev (r=−0.109 vs −0.168)
and the mean edge roughly halved (12.15 vs 25.35 pts). The validation sample here is much larger (n=260,
since real-yield changes occur on nearly every trading day, unlike FFF's magnitude-threshold-conditioned
subset) — so this shortfall is not primarily a power problem the way FFF's was; it looks more like a genuine,
if partial, shrinkage of the effect out-of-sample. Both remain correctly signed and cost-clearing, so this is
not a clean falsification either — a real, disclosed middle case.

## 3. Interpretation

This tests FFF's own stated mechanism (real yields set the discount rate on long-duration growth-stock cash
flows) more directly than FFF itself did (isolating DFII10 rather than the breakeven composite). That it
shows the SAME sign, on both blocks, as the theoretically-predicted direction, is a mild point in favor of the
mechanism being real — but the out-of-sample shrinkage means it does not clear this project's own bar. Taken
together with FFF, this "rates → MNQ discount-rate channel" family now has two correctly-signed, cost-clearing,
dev-block-significant, but validation-block-short results — a consistent pattern worth naming, not two
unrelated coincidences, but not yet a validated finding either.

## 4. Disposition

NOT SUPPORTED, closed per its own frozen rule. Not re-tested with a different specification. If revisited in
the future, a natural next step (not undertaken now) would be to test whether COMBINING the two signals
(requiring agreement between breakeven-implied direction and raw DFII10 direction) concentrates the effect —
but that would itself be a new hypothesis requiring its own fresh trial and split, not a free re-interpretation
of these two results.

## 5. Variant budget

MNQ trial, spending 1 of 2 remaining. **MNQ track: 84 of 85 used, 1 remaining.**

## 5b. NOVELTY-CHECK GAP AND A SUBSTANTIVE CROSS-REFERENCE FINDING (added 2026-08-14)

**GGG's own pre-registration did not reference Hypothesis SS** (`PHASE5_HYPOTHESIS_SS_PREREGISTRATION.md`/
`_RESULTS.md`), an earlier MNQ trial testing the same underlying variables (DFII10 real-yield change vs. MNQ
return) — a real novelty-check gap, the same category of miss this project's own feedback memory already
warns about (the H37/H21 precedent). **This is not a duplicate trial requiring correction under RESEARCH_RULES.md
0.22**, because the two use a genuinely different timing construction: SS pairs today's real-yield change with
**tomorrow's** forward return (`close[i+1] − close[i]`, cleanly forward-looking); GGG pairs it with **today's**
own contemporaneous return (`close[i] − close[i-1]`). Both are legitimate, distinct hypotheses.

**But the comparison is substantively important**: SS's own primary (1-day, forward-shifted) result was
**NOT SUPPORTED** (r=−0.0275, p=0.4392, n=958) — essentially no relationship — while GGG's contemporaneous
version showed a strong dev-block correlation (r=−0.1679, p=0.0000). **This is direct, empirical evidence for
the "same-day contemporaneous news confound" caveat already disclosed (but never directly tested) throughout
this session's entire macro-correlation family** (FFF, GGG, JJJ, KKK, LLL, and XAU/USD's H43-H47): once the
real-yield/MNQ relationship is properly forward-shifted to remove any same-day informational overlap, most or
all of the apparent relationship disappears. This does not retroactively invalidate GGG's own already-correct
NOT SUPPORTED disposition — if anything it reinforces it, and suggests the entire family's own contemporaneous
constructions may be capturing shared-news co-movement rather than a genuinely anticipatory signal, a
possibility worth taking seriously in any future session revisiting this mechanism space.

## 6. CORRECTION NOTE (added 2026-08-14, does not change the disposition above)

This trial's own reported mean-edge/Gate-2 figures used the same "pooled, every-qualifying-day-independent"
P&L construction later found to silently assume overlapping positions (`reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_
SEQUENTIAL_BACKTEST_CORRECTION.md`). GGG's own signal fires on 83.4% of dev-block days — the same severity of
overlap risk as JJJ. **This does not change GGG's own NOT SUPPORTED disposition** — the construction bug can
only make a pooled figure look better than a real single-position account would achieve, never worse, so a
corrected sequential re-check would very plausibly make this already-marginal validation result look weaker,
not stronger. Not re-verified in full given the disposition is already closed and the correction cannot
reverse it. Flagged here for completeness, per this project's own standing correction-disclosure discipline.
