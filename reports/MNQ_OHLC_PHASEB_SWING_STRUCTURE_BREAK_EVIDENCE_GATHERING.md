# OHLC-Based Technical Edge Discovery Program — MNQ Phase B, First Screen: Swing-Structure Break (Reclaim/Fade)

**RESEARCH_RULES.md v19.5, Part I §25 Phase B (market structure — swing structure, structural breaks, reclaim/loss
behavior). Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.** The
program's first Phase B candidate, following Phase A's own five-screen manual round (all five closed, none
survived validation). **This is the first candidate in the program to show development AND validation
agreeing in both sign and significance at more than one horizon.**

## Mechanism, named loser (Part II §II.6), both tested, neither assumed (Part I §11)

A confirmed local swing point (a fractal-style price extreme, more locally relevant than Phase A's own
prior-day level) is a level market participants can plausibly observe and reference. **Break-continuation**:
a break signals the prevailing local structure has genuinely shifted, with participants still positioned for
the old structure (e.g. countertrend traders buying a broken swing low expecting support) the losing
counterparty. **Break-failure/reclaim**: a swing break is a common stop-hunt/liquidity-grab pattern that
reverts, with breakout-chasers the losing counterparty. Both tested, neither assumed in advance.

## Construction

`scripts/mnq_phaseB_swing_structure_break_evidence_gathering.py`. RTH-only, pure OHLC. A bar is a candidate
swing high/low (fractal method, K=3) if its own high/low is more extreme than the K bars on both sides; it
becomes CONFIRMED, and therefore usable, only K bars later — a genuine confirmation lag, handled explicitly to
avoid lookahead (the swing point is never treated as known before its own confirmation bar). The most recently
confirmed swing high/low is tracked at every bar; a structural break is the first bar whose close moves beyond
that confirmed level. Forward 5/10/15-minute return signed onto the break's own direction. Same dev
2020-2022 / validation 2023-2025 split used throughout the program. 20,725 dev breaks, 19,930 validation
breaks — a much higher-frequency signal than Phase A's own prior-day-level screen (roughly 36x more frequent),
since local swing points recur far more often than a single daily level.

## Result — development AND validation agree, same direction, at 5m and 10m

| Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 20,725 | -0.000030 | reclaim/fade | **0.0040** |
| Dev (2020-2022) | 10m | 20,725 | -0.000043 | reclaim/fade | **0.0020** |
| Dev (2020-2022) | 15m | 20,725 | -0.000067 | reclaim/fade | **0.0000** |
| Val (2023-2025) | 5m | 19,929 | -0.000019 | reclaim/fade | **0.0407** |
| Val (2023-2025) | 10m | 19,929 | -0.000029 | reclaim/fade | **0.0287** |
| Val (2023-2025) | 15m | 19,928 | -0.000013 | reclaim/fade | 0.4227 |

**At the 5-minute and 10-minute horizons, both development and validation are independently significant, both
lean the same direction (reclaim/fade — a swing-structure break tends to fail and price reverts back through
the broken level, not continue), and validation's own effect size, while smaller, is consistent with
development's.** The 15-minute horizon is significant in development (p=0.0000) but does not hold in
validation (p=0.4227), though it stays correctly signed. This is the first candidate across six Discovery-phase
screens run this session where the two-gate discipline (Part I §10) is genuinely satisfied, not merely
approached, at more than one horizon.

## Honest interpretation — encouraging, but explicitly not yet SUPPORTED

Two things temper this before it is treated as anything more than a promising lead:

**Effect sizes remain small.** Development's own 5m/10m effects (~3-4 basis points) and validation's (~2-3
basis points) are of the same small magnitude flagged as an economic-materiality concern in Phase A screen 2 —
these have not yet been checked against realistic MNQ costs (spread, commission, slippage; Part I §17), which
remains a genuinely open question, not resolved by statistical significance alone.

## Robustness / parameter-perturbation check (Part I §11, Part II §II.7)

`scripts/mnq_phaseB_swing_structure_robustness_check.py`. Pre-specified before running: re-test the identical
construction at K=2 and K=5 (one step down, one step up from the original K=3), reporting the 5m/10m horizons
that passed both gates at K=3, unmodified otherwise — an anti-artifact check on the already-found result, not
a search for a better-looking K.

| K | Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|---|
| 2 | Dev | 5m | 27,595 | -0.000036 | reclaim/fade | **0.0000** |
| 2 | Dev | 10m | 27,595 | -0.000043 | reclaim/fade | **0.0013** |
| 2 | Val | 5m | 26,564 | -0.000008 | reclaim/fade | 0.2660 |
| 2 | Val | 10m | 26,564 | -0.000004 | reclaim/fade | 0.7147 |
| 3 (original) | Dev | 5m | 20,725 | -0.000030 | reclaim/fade | **0.0040** |
| 3 (original) | Dev | 10m | 20,725 | -0.000043 | reclaim/fade | **0.0020** |
| 3 (original) | Val | 5m | 19,929 | -0.000019 | reclaim/fade | **0.0407** |
| 3 (original) | Val | 10m | 19,929 | -0.000029 | reclaim/fade | **0.0287** |
| 5 | Dev | 5m | 13,743 | -0.000023 | reclaim/fade | 0.0613 |
| 5 | Dev | 10m | 13,743 | -0.000050 | reclaim/fade | **0.0040** |
| 5 | Val | 5m | 13,465 | -0.000024 | reclaim/fade | **0.0333** |
| 5 | Val | 10m | 13,465 | -0.000041 | reclaim/fade | **0.0127** |

**The result passes the check in the specific sense Part I §11 cares most about: sign stability.** All 12
cells across K∈{2,3,5}, both blocks, both horizons, lean reclaim/fade — none flip to continuation anywhere in
the perturbation range. This is not the "razor's-edge" pattern §11 explicitly warns about (a mechanism that
works at one exact parameter and fails, or reverses, immediately next to it). **Exact statistical significance
does vary by K, in a way worth reporting honestly rather than smoothing over**: K=2 clears both development
horizons decisively but loses validation significance entirely (though the validation point estimates stay
correctly signed, just very close to zero); K=5 nearly misses development significance at 5m (p=0.061) but
clears validation cleanly at both horizons; only K=3, the original choice, clears both gates at both horizons
simultaneously. This pattern — direction always correct, significance fluctuating with K near the edge of
detectability — is consistent with a real, small, noisy effect being present across the tested range, not with
an artifact isolated to one specific parameter. It does not, however, mean every K is equally strong evidence;
K=3's own result remains the specific finding being carried forward, with K=2 and K=5 read as directional
corroboration rather than independent equally-strong confirmations.

## Replication check — year-by-year (Part I §11): the pooled significance was substantially a 2020 effect

`scripts/mnq_phaseB_swing_structure_replication_by_year.py`. The identical frozen K=3 construction, unmodified,
re-tested split by individual calendar year (2020-2025) rather than the original two-block boundary, at the
5m/10m horizons that passed both original gates.

| Year | n breaks | 5m mean signed ret | 5m p | 10m mean signed ret | 10m p |
|---|---|---|---|---|---|
| 2020 | 6,917 | -0.000048 | **0.0420** | -0.000087 | **0.0007** |
| 2021 | 6,781 | -0.000005 | 0.6327 | -0.000017 | 0.3127 |
| 2022 | 7,027 | -0.000037 | 0.0587 | -0.000022 | 0.4120 |
| 2023 | 6,702 | -0.000020 | 0.1920 | -0.000025 | 0.1880 |
| 2024 | 6,666 | -0.000020 | 0.1893 | -0.000025 | 0.2880 |
| 2025 | 6,562 | -0.000018 | 0.3473 | -0.000037 | 0.1420 |

**This materially changes the honest picture.** All 12 cells (6 years × 2 horizons) still lean reclaim/fade —
the direction is remarkably consistent, never once flipping to continuation in any individual year. But **only
2020 is individually significant at either horizon** (p=0.042 and p=0.0007); every other year — 2021, 2022,
2023, 2024, and 2025, five of the six years tested — is not significant on its own, with several p-values well
above 0.30. This means the original dev-block significance (2020-2022 pooled, p=0.0040/0.0020) was carried
disproportionately by 2020 alone, and the original validation-block significance (2023-2025 pooled,
p=0.0407/0.0287) is a **pooling artifact of three individually-insignificant years combined for sample size**,
not evidence that the effect is reliably present in any single one of those years on its own.

**What is still genuinely worth taking seriously**: a simple, more conservative sign-consistency check, using
one independent observation per year rather than pooled overlapping bars — 6 out of 6 years lean reclaim/fade
at the 10-minute horizon. Under a true null (no effect, each year's sign a coin flip), the probability of 6/6
same-signed years by chance is (1/2)^6 ≈ 0.016 — itself a modestly significant result, and a materially more
honest one than the original pooled-block framing, since it does not depend on any single year's own outsized
contribution. **The most defensible reading**: there is a real, small, consistently-directional tendency, but
its *magnitude* is not stable through time — it was strong and individually significant during 2020's own
unusual regime (the COVID crash and V-shaped recovery) and has been small, noisy, and individually
undetectable at this sample size in every year since, including the entire out-of-sample validation period on
its own, year by year.

## Classification (Part I §23) — downgraded from the prior PROMISING/EXPLORATORY read

**MARGINAL**, not PROMISING/EXPLORATORY. This is a downgrade from this report's own earlier assessment, made
honestly once the replication check was actually run — exactly the discipline Part I §10/§11 exist to enforce,
including against the program's own most encouraging finding so far. The direction-only sign-consistency
result (6/6 years, p≈0.016) is real evidence of *something*, and is carried forward as the specific residual
claim — not "SUPPORTED," not "NULL," but a genuine, small, temporally uneven directional tendency that the
original two-block statistical framing overstated in strength. **Explicitly not SUPPORTED**: the pooled p-values
that originally drove the PROMISING/EXPLORATORY classification substantially reflect one unusual year (2020),
not a broadly reproducible year-over-year effect; effect sizes remain small and untested against realistic
costs; and — most importantly for any live-deployment consideration — the mechanism has not been shown to work
with individually-adequate statistical power in ANY of the five most recent years (2021-2025), which is exactly
the period closest to current market conditions.

## What this adds to the program's own record

This is the clearest demonstration yet, within this program, of exactly the lesson carried forward from the FX
Macro Nowcasting program (Part I §10's own stated origin): a result that looks encouraging pooled — even a
result that already passed one honest dev/validation split — can still substantially overstate itself until
checked against a second, finer split. The pre-committed replication step (agreed before this candidate's own
results were seen at yearly granularity) is what caught this, not a post-hoc rescue or a post-hoc rejection —
both the original PROMISING/EXPLORATORY read and this downgrade are reported in full, not silently corrected.

## Next steps

- This specific construction (K=3, RTH-only, reclaim/fade direction) remains closed at MARGINAL. A cost-net
  analysis is no longer the natural next step, since the effect's own statistical reliability year-to-year is
  now the more binding open question, not its economic materiality.
- If the sign-consistency finding is judged worth pursuing further, the honest framing for any future work is
  "a small, temporally-uneven directional tendency, strongest in unusually volatile regimes" — not "a scalping
  edge" — and any further work should test that specific, narrower claim (e.g. explicitly conditioning on a
  volatility regime, per Part I §5's own volatility-as-conditioning-variable guidance) rather than re-testing
  the same unconditional construction.
- Continue Phase B with a genuinely distinct market-structure candidate (e.g. higher-high/higher-low trend
  structure and its own transitions, or reclaim-of-a-broken-level behavior specifically, distinct from the
  break itself).
