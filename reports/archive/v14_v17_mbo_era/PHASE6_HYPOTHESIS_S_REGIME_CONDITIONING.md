# Phase 6 — Regime/Condition Discovery on Hypothesis S: Trend-Regime Hypothesis for 2022 Disconfirmed

**Not a new Phase 5 hypothesis test.** Diagnostic work on an already-SUPPORTED hypothesis
(`PHASE5_HYPOTHESIS_S_RESULTS.md`), per RESEARCH_RULES.md's Phase 6 ("regime/condition discovery — when does a
validated mechanism actually work"). Investigates the one specific, stated-but-untested explanation both R's
and S's results docs carried forward for 2022's weak point.

## 1. The hypothesis being checked, and why it's disconfirmed

H_S's pre-registration (§0) proposed: 2022's sustained bear/rate-hiking trend may have given genuine downside
Value Area breakdowns real follow-through (continuation), unlike the more typical two-sided conditions in other
years — explaining why the reversion effect was flat that year. Tested directly using a causal trailing 60-
trading-day return as a trend-regime proxy, splitting H_S's own 171 effective bets:

| Regime | n | Mean 5d return | p |
|---|---|---|---|
| Downtrend (trailing 60d < 0) | 58 | +115.71 | **0.039** |
| Non-downtrend (trailing 60d ≥ 0) | 103 | +89.54 | **0.003** |
| Difference (non-downtrend − downtrend) | — | −26.17 | 0.693 (not significant) |

**Both regimes show a significant, positive reversion effect, with no meaningful difference between them.** If
anything, the downtrend regime's point estimate is numerically *larger*, the opposite direction the stated
hypothesis predicted.

**Cross-check — was 2022 actually downtrend-heavy?** Yes: 78.3% of 2022's bets occurred in a downtrend regime,
far more concentrated than any other year (11.9%-26.7% elsewhere). But since downtrend-regime bets show a
*stronger*, not weaker, effect in this data, **2022's downtrend-heavy composition predicts the opposite of what
actually happened** — it should have made 2022 stronger, not flat. The stated hypothesis is cleanly
disconfirmed by its own predicted mechanism running backward.

## 2. Interpretation

This is a genuine, useful negative finding — it rules out the one concrete, stated explanation for 2022's weak
point, rather than leaving it as an untested assumption. **2022's weakness remains unexplained.** This does not
threaten H_S's own pre-registered decision-rule result (§1 of `PHASE5_HYPOTHESIS_S_RESULTS.md` is unaffected —
the full-sample effective-bet result was already the primary test, and 2022's own within-year non-significance
was already disclosed descriptively, not hidden). It does mean the open question is still open: something about
2022 specifically weakened the effect, and simple directional trend is not it.

## 3. Disposition

**Diagnostic, exploratory (RESEARCH_RULES.md 0.20) — not logged against the variant budget as a new hypothesis test**,
consistent with how this project treats regime-discovery work on an already-validated result versus a fresh
accept/reject trial. Candidate follow-up directions, not pursued here: realized volatility regime (distinct
from directional trend) as of each bet, or the magnitude/velocity of the preceding decline rather than its mere
sign — both untested, genuinely different conditioning variables from what was checked here, not variants of
the same disconfirmed trend-sign hypothesis.
