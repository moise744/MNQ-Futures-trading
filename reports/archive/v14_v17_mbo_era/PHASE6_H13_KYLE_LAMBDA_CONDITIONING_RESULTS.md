# Phase 6 — Idea #13 (Regime Master Switch): Kyle's λ Conditioning — Results

Pre-registration: `reports/PHASE6_H13_KYLE_LAMBDA_CONDITIONING_PREREGISTRATION.md`, written and committed
before any number below was computed. Four new, mechanically-selected out-of-sample 2020 days (third
Wednesday of Feb/May/Aug/Nov — 2020-02-19, 2020-05-20, 2020-08-19, 2020-11-18), none previously used in any
test this cycle. Tooling: `engine.features.regime.KyleLambdaEstimator` (unchanged), plus
`scripts/test_h18_flow_persistence.py`/`scripts/test_h22_queue_promotion.py`'s existing, unchanged `run()`
logic (given an additive, backward-compatible `return` of their already-computed results so this test can
read them programmatically).

## Results

| Day | \|λ\| | idea #18 @5s | idea #14/H22 @5s | net_continuation_lean(5s) |
|---|---|---|---|---|
| 2020-02-19 | 0.042 | not significant (p=0.893) | not significant (p=0.129) | **0** |
| 2020-05-20 | 0.067 | not significant (p=0.084) | not significant, prediction HOLDS (p=0.857) | **0** |
| 2020-08-19 | 0.039 | not significant (p=0.207) | not significant (p=0.881) | **0** |
| 2020-11-18 | 0.067 | not significant (p=0.679) | not significant (p=0.626) | **0** |

**Every one of the four new out-of-sample days produced `net_continuation_lean(5s) = 0`** — neither idea
#18 nor idea #14/H22 reached significance at the pre-registered 5s horizon on any of them. This is exactly
one of the three outcome buckets stated in the pre-registration before running ("net_continuation_lean is
0 for most/all days... read as 'the original 5-day pattern does not clearly replicate'").

## Pairwise rank-concordance check

With every day's lean score identically 0, **all 6 pairwise comparisons are ties** — the check has nothing
to discriminate against, by construction. `concordant=0, discordant=0, tied=6`. Per the pre-registered
bar (≥4/6 concordant to confirm, ≥4/6 discordant to falsify), **the result is NULL/INCONCLUSIVE**, exactly
as anticipated for this outcome shape.

## Why this happened — two findings worth separating

**1. This is not merely "the test came back null" — the |λ| values themselves tell a story.** The four new
days' |λ| cluster tightly: **0.039–0.067**, compared to the original 5-day exploratory range of
**0.040–0.285**. None of the four new days come anywhere close to the two largest original values
(2020-03-13: −0.203; 2020-03-20: −0.285) — both of which sit inside the March 2020 COVID stress window
already flagged elsewhere in this project as structurally atypical. **The mechanical day-selection rule
(third Wednesday of Feb/May/Aug/Nov) happens to avoid the crash window entirely**, and the resulting |λ|
values look much more like the original set's *calm* day (2020-01-02: −0.040) than its stress days. This
is a legitimate, if unlucky, consequence of a genuinely non-cherry-picked selection rule — not a
methodological error, but it means this particular sample of 4 days had very little of the very variation
(large vs. small |λ|) the test needed to have any chance of showing a rank pattern either way.

**2. This reframes the original candidate lead itself, in a useful way.** The exploratory report's
candidate pattern was framed as "λ magnitude predicts which mechanism wins that day." An equally
consistent, and now better-supported, alternative reading of the *same* original 5 points is: **|λ|
magnitude may simply be tracking crash/stress-regime intensity** (large during the acute COVID week,
modest on an ordinary trading day) **rather than a genuine day-to-day continuation-vs-reversion switch**
that varies meaningfully between two "normal" days. The four new days, all drawn from outside any acute
stress window, show both small |λ| *and* no significant mechanism result from either #18 or #14/H22 at
5s — consistent with "ordinary days just don't produce a strong, cleanly-classifiable regime signal from
any of these tools," not specifically with |λ| failing to predict a winner that exists. **This is a new,
more specific candidate hypothesis worth its own future test** (does |λ| separate stress days from calm
days more reliably than it separates which of two *non-stress* days favors #18 vs. #14/H22?) — flagged,
not run here.

## Secondary color, not scored (per pre-registration §3)

Away from the pre-registered 5s horizon, three of the four new days *did* show significant results at
other horizons — reported for completeness, not as evidence for or against H13: 2020-02-19 showed H22
significant at 30s but in the *wrong* direction (sticky > pulled, p=0.015); 2020-05-20 showed idea #18
significant at 30s in the *predicted* continuation direction (p=0.000); 2020-08-19 showed idea #18
significant at 100ms (wrong direction) and 30s (predicted direction). This scatter — significance
appearing at different horizons on different days, sometimes in the predicted direction and sometimes not
— is consistent with (not new evidence beyond) this cycle's already-established finding that both idea #18
and idea #14/H22 are individually power-limited (`reports/PHASE5_REPLICATION_RESULTS.md`).

## Interpretation

**H13, as pre-registered: NULL/INCONCLUSIVE.** The out-of-sample replication check could not run
meaningfully because the four new days lacked the |λ| variation and the mechanism-level significance
needed to produce any discriminating signal — not because the pattern was tested and found wrong, but
because this particular (legitimately, mechanically drawn) sample turned out to be too homogeneous a
"regime" to test the claim. **This is reported as a negative/inconclusive result, not reframed as a
success** — the pre-registration explicitly anticipated and pre-labeled this exact outcome shape before
running, precisely so it couldn't be spun after the fact.

The most useful thing this run adds beyond "inconclusive" is the **reframed candidate hypothesis** in
finding 2 above: |λ| magnitude may be a stress-regime intensity proxy rather than a fine-grained
continuation-vs-reversion switch between ordinary days. That is a sharper, more falsifiable claim than the
original exploratory pattern, and a better-motivated target for any future dedicated test.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold, and the one development-block
  reference point (2026-01-02, reported in the original exploratory table) is not touched again here.
- Does not validate or invalidate idea #13 as a deployable regime switch either way — this was always
  explicitly scoped as a directional replication check, not a real confirmation, even before running.
- Does not retroactively change idea #18's or idea #14/H22's own classifications
  (`reports/PHASE5_REPLICATION_RESULTS.md` stands as corrected).
- The reframed "stress-regime proxy" hypothesis is a candidate for future work, not a tested claim.

## Classification

**H13 (as pre-registered): NULL/INCONCLUSIVE.** Neither confirms nor falsifies the out-of-sample
replication of the exploratory λ-magnitude pattern — the sample drawn happened to lack the necessary
variation. A reframed, more specific candidate hypothesis (λ as a stress-intensity proxy, not a
day-to-day mechanism-dominance predictor) is offered as this session's actual research contribution,
flagged for a future dedicated, separately pre-registered test.

## Multiple-comparisons / variant-budget note

**Cumulative trial count: 6 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7 [H7a/H7b/H7c] =
trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial 6).
