# OHLC-Based Technical Edge Discovery Program — MNQ Phase A, Fifth Screen: Prior-Day High/Low Breakout

**RESEARCH_RULES.md v19.4, Part I §25 Phase A (breakouts — prior-day-high/low, explicitly named in Part I §5's own
family list). Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.** Genuinely
distinct from all four prior screens: conditions on an objectively measurable, well-known **session-level**
price reference (the prior RTH day's own high/low), not a rolling intraday statistic.

## Mechanism, named loser (Part II §II.6), both tested, neither assumed (Part I §11)

The prior day's high/low is a widely-observed reference level, plausibly a magnet for resting stop orders on
both sides. **Breakout-continuation**: stops triggered by the break add fuel to the move, with traders who
faded the level (expecting it to hold) the losing counterparty. **False-breakout/fade**: the level is
well-known enough that liquidity is deliberately provided just beyond it, with late breakout-chasers the
losing counterparty once the move fails.

## Construction

`scripts/mnq_phaseA_prior_day_level_breakout_evidence_gathering.py`. RTH-only, pure OHLC. Each day's prior RTH
day's own high/low is computed from the fully-completed prior session (no lookahead — known before the current
day's own open). The first bar each day whose close breaks above the prior-day high (up-break) or below the
prior-day low (down-break) is used, one break per direction per day. Forward 5/10/15-minute return signed onto
the break's own direction. Same dev 2020-2022 / validation 2023-2025 split. **A materially rarer signal than
every prior screen** — only 579 dev breaks and 564 validation breaks (roughly one every 1-2 trading days per
direction), since the prior-day high/low is broken at most twice per session by construction.

## Result — a clean null, but at meaningfully lower statistical power than prior screens

| Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 579 | -0.000142 | fade | 0.2233 |
| Dev (2020-2022) | 10m | 579 | -0.000278 | fade | 0.1580 |
| Dev (2020-2022) | 15m | 579 | -0.000195 | fade | 0.3353 |
| Val (2023-2025) | 5m | 564 | +0.000031 | continuation | 0.5187 |
| Val (2023-2025) | 10m | 564 | +0.000063 | continuation | 0.3120 |
| Val (2023-2025) | 15m | 564 | +0.000099 | continuation | 0.3607 |

No cell in either block reaches significance. Development leans weakly toward fade (all three horizons,
strongest at 10m, p=0.158); validation leans weakly the opposite way, toward continuation (strongest at 15m,
p=0.361) — a sign flip between blocks, but neither side is remotely close to significant, so this reads as
noise around zero rather than a real effect obscured by a sign change.

## Classification (Part I §23) — with an explicit power caveat

**NULL**, but a genuinely weaker null than the rejection-candle screen's own (which had ~48,000 observations
per block). At n≈570 per block, this test has materially less statistical power — a real effect of the same
small magnitude seen in earlier screens (a few basis points) would likely not have reached significance here
even if genuinely present. This is disclosed explicitly rather than treated as equally strong evidence: **this
result says "no effect was detected at this sample size," not "no effect exists."** Not escalated, not
re-tested with a looser or tighter level definition (e.g. overnight high/low instead of prior RTH-only
high/low) in this same session (Part II §II.7/§15).

## What this adds to the emerging picture

Five genuinely distinct Phase A constructions now tested. This one's own low signal frequency is itself a
useful, honestly-reported limitation of the "objectively measurable prior-day level" family as a Phase A
screening candidate at daily granularity — a higher-power test of the same underlying mechanism would need
either a longer sample period (not available — the corpus is capped at 2025-12) or a broader level definition
(e.g. also testing overnight and weekly levels, which occur at a similar or lower frequency and would not
solve the power problem on their own).

## Next steps

- This specific level definition (prior RTH-day high/low, first break only) is closed for now.
- Given five distinct Phase A constructions have now been tested with a consistent pattern of no
  validation-surviving effect, a natural point to move to **Phase B (market structure)** per the program's own
  research order (Part I §25) — swing structure, structural breaks, reclaim/loss of a prior level — rather than
  continuing to sample further individual Phase A candidates one at a time.
