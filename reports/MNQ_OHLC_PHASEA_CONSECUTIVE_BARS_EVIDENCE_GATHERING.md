# OHLC-Based Technical Edge Discovery Program — MNQ Phase A, Second Screen: Consecutive Same-Direction Bars

**RESEARCH_RULES.md v19.0, Part I §25 Phase A. Discovery-phase screen — NOT a pre-registered hypothesis, no variant
budget consumed.** Genuinely distinct construction from the first screen (`MNQ_OHLC_PHASEA_EXTREME_MOVE_
REVERSAL_EVIDENCE_GATHERING.md`, which used move *magnitude*) — this one tests directional *persistence
count*: after N consecutive same-direction 1-minute bars, does price tend to continue or reverse?

## Mechanism, named loser (Part II §II.6), both tested, neither assumed (Part I §11)

**Momentum persistence**: a genuine order-flow imbalance, underreacted to by slower participants who are the
losing counterparty to continuation. **Short-term exhaustion**: a streak represents forced or urgent flow
that runs out of counterparties to trade against, with late momentum-chasers the losing counterparty to
reversal.

## Construction

`scripts/mnq_phaseA_consecutive_bars_evidence_gathering.py`. RTH-only, pure OHLC, no volume. A causal running
count of consecutive same-direction closes (streak lengths 3, 4, 5 tested separately). Forward 5/10/15-minute
return, signed onto the streak's own direction (so up-streaks and down-streaks pool onto a common
"continuation-positive" scale). Dev 2020-2022, validation 2023-2025.

## Result — dev decisive at short streaks, validation genuinely patternless

| Streak | Horizon | Dev r̄ (signed) | Dev p | Val r̄ (signed) | Val p |
|---|---|---|---|---|---|
| 3 | 5m | -0.000027 | **0.0007** | -0.000006 | 0.413 |
| 3 | 10m | -0.000039 | **0.0007** | +0.000000 | 0.940 |
| 3 | 15m | -0.000035 | **0.0040** | +0.000003 | 0.774 |
| 4 | 5m | -0.000036 | **0.0020** | +0.000004 | 0.727 |
| 4 | 10m | -0.000048 | **0.0020** | +0.000014 | 0.297 |
| 4 | 15m | -0.000045 | **0.0153** | +0.000013 | 0.401 |
| 5 | 5m | -0.000031 | 0.056 | -0.000007 | 0.625 |
| 5 | 10m | -0.000053 | **0.0060** | +0.000006 | 0.752 |
| 5 | 15m | -0.000028 | 0.239 | +0.000009 | 0.683 |

**Development is decisively reversal-leaning at streak lengths 3 and 4** (significant at every horizon, all
p<0.02), with streak-5 directionally consistent but weaker (mixed significance). **Validation is genuinely
patternless** — unlike the first Phase A screen (where validation at least leaned the same direction as
development without reaching significance), here validation's own sign flips between reversal and
continuation depending on streak length and horizon, with zero cells reaching significance. This is a
materially weaker validation shape than the first screen's own result.

## A second, independent reason for skepticism: the effect sizes themselves are economically tiny

Even the development block's own "significant" mean signed returns are on the order of **0.00003–0.00005** in
log-return terms — roughly 3–5 basis points over a 5–15 minute holding period. This is disclosed explicitly,
separate from the validation question: per Part I §17's own costs-and-execution-realism requirement, an effect
this small is unlikely to survive realistic MNQ costs (spread, commission, slippage) even if it had cleared
validation — a second, independent reason this candidate would not have been tradable, not merely a
statistical one.

## Classification (Part I §23)

**MARGINAL**, at the weaker end of that category — real, statistically decisive development evidence exists
at two streak lengths, but validation shows no consistent pattern at all (not even a non-significant lean in
the same direction, unlike the first screen), and the underlying effect sizes are small enough to raise a
genuine economic-materiality doubt independent of the statistical one. **Not escalated, not re-run with a
different streak length or horizon in this same session** (Part II §II.7/§15's anti-data-mining discipline).

## Next steps

- This specific construction (consecutive-close-count streaks, RTH-only) is closed for now.
- Two Phase A candidates now tested (extreme-move magnitude, consecutive-bar count) both show the identical
  shape: a real, significant development-block reversal lean at short-to-medium horizons that does not survive
  validation. This is worth watching for as a recurring pattern across further Phase A candidates — if a third,
  fourth, and fifth genuinely different construction shows the same shape, that itself becomes a meaningful,
  reportable finding about this specific dev/validation regime split (2020-2022 vs. 2023-2025), independent of
  any single candidate's own result, and would be worth a resulting synthesis rather than treating each
  candidate as fully independent.
- A genuinely distinct next candidate: candle structure (body/wick ratios, rejection candles) or range
  compression/expansion, per Phase A's own remaining list.
