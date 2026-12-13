# OHLC-Based Technical Edge Discovery Program — MNQ Phase B, Second Screen: Trend-Structure Transition

**RESEARCH_RULES.md v19.8, Part I §25 Phase B (market structure — trend and consolidation transitions). Discovery-phase
screen — NOT a pre-registered hypothesis, no variant budget consumed.** Genuinely distinct from the first Phase
B screen (a single break of one confirmed swing level): this one conditions on the *state* of the local trend
structure itself (higher-high/higher-low vs. lower-high/lower-low), and on the transition out of that state.

## Mechanism, named loser (Part II §II.6), both tested, neither assumed (Part I §11)

A genuine higher-high/higher-low (or mirror-image lower-high/lower-low) sequence is a signal many
trend-following and momentum participants condition on. **Transition-continuation**: a break of trend
structure genuinely signals exhaustion, with trend-following participants still positioned for the old trend
the losing counterparty as it unwinds. **Transition-failure/reclaim**: structure transitions are noisy and
often revert back into the prior trend, with early countertrend entrants the losing counterparty.

## Construction

`scripts/mnq_phaseB_trend_structure_transition_evidence_gathering.py`. RTH-only, pure OHLC. Reuses the same
fractal-confirmed swing-point detection (K=3, no-lookahead confirmation lag) as the first Phase B screen.
Local trend state at each bar: UPTREND if the two most recently confirmed swing highs and lows both step up
(higher-high AND higher-low); DOWNTREND is the mirror image; anything else is NEITHER. A transition bar is the
first bar where the state changes out of UPTREND or DOWNTREND. Forward 5/10/15-minute return signed onto the
transition's own implied direction. Same dev 2020-2022 / validation 2023-2025 split. 13,213 dev transitions,
13,298 validation transitions — a broadly similar frequency to the first Phase B screen's own swing breaks.

## Result — a clean null, with inconsistent signs across both blocks

| Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 13,213 | +0.000019 | confirms (continuation) | 0.1487 |
| Dev (2020-2022) | 10m | 13,213 | +0.000017 | confirms (continuation) | 0.3193 |
| Dev (2020-2022) | 15m | 13,213 | -0.000004 | contradicts (reclaim) | 0.8567 |
| Val (2023-2025) | 5m | 13,298 | -0.000007 | contradicts (reclaim) | 0.6160 |
| Val (2023-2025) | 10m | 13,298 | -0.000003 | contradicts (reclaim) | 0.8580 |
| Val (2023-2025) | 15m | 13,297 | +0.000013 | confirms (continuation) | 0.4880 |

No cell in either block reaches significance, and the sign itself is inconsistent both within and between
blocks — development leans continuation at 5m/10m then flips at 15m; validation leans reclaim at 5m/10m then
flips to continuation at 15m. This is a genuinely patternless result, structurally similar in shape to Phase
A's own second screen (consecutive-bar streaks), but without even a directionally-consistent lean anywhere.

## Classification (Part I §23)

**NULL.** No development-block signal exists to be skeptical about, and no consistent direction emerges across
horizons or blocks. Notably, this trend-*state*-transition construction shows no relationship at all, in
contrast to the first Phase B screen's own single-*level*-break construction, which did show a real (if
ultimately year-concentrated) signal — a useful within-family contrast suggesting the swing-structure screen's
own signal, such as it is, is specific to the immediate level-break event itself, not a more general property
of "market structure changing." Not escalated, not re-tested with a different trend-state definition (e.g.
requiring three confirmed swings instead of two) in this same session (Part II §II.7/§15).

## Next steps

- This specific construction (two-swing HH/HL vs. LH/LL trend-state transition) is closed for now.
- Two Phase B candidates now tested: swing-structure break (real but year-concentrated signal, downgraded to
  MARGINAL after replication) and trend-structure transition (clean null). Continue Phase B with a further
  distinct candidate (e.g. reclaim-of-a-broken-level specifically, tested as its own event distinct from the
  break) or move toward Phase C (time-of-day) per the program's own research order if Phase B is judged
  sufficiently sampled after one more candidate.
