# OHLC-Based Technical Edge Discovery Program — MNQ Phase A, Fourth Screen: Range Compression → Directional Break

**RESEARCH_RULES.md v19.3, Part I §25 Phase A (range compression/expansion). Discovery-phase screen — NOT a
pre-registered hypothesis, no variant budget consumed.** Genuinely distinct construction from the prior three:
a multi-bar rolling-range volatility-contraction regime, tested for whether the eventual break out of it is
directionally informative — none of the first three screens used a rolling range/volatility-contraction
statistic as the conditioning variable.

## Mechanism, named loser (Part II §II.6)

A compressed range plausibly reflects genuine balance/indecision between buyers and sellers. A break out of it
is a candidate signal that one side has begun to win, with participants still positioned for continued balance
(e.g. range-bound mean-reversion traders caught leaning the wrong way) the structurally slow/wrong-footed
counterparty once directional participation resumes. Tested without assuming a break is informative at all —
per Part I §11, a break failing and reverting (the opposing, equally plausible "false breakout" mechanism,
with late breakout-chasers as the losing counterparty instead) is tested for explicitly, not assumed away.

## Construction

`scripts/mnq_phaseA_range_compression_evidence_gathering.py`. RTH-only, pure OHLC. Trailing 15-bar high-low
range as a fraction of a causal, shifted 20-day average 1-bar range (no lookahead). "Compression" = bottom
decile of this ratio's own historical distribution. Among compressed bars, the next bar's own close breaking
above the 15-bar high (up-break) or below the 15-bar low (down-break) defines a directional break; bars that
stay inside the range are excluded. Forward 5/10/15-minute return, measured from the break bar, signed onto
the break's own direction. Same dev 2020-2022 / validation 2023-2025 split. Compression events are
substantially rarer than the prior screens' own signal bars — 4,085 dev breaks, 4,063 validation breaks
(roughly 12x fewer than the rejection-candle screen's own sample).

## Result — dev leans fade-the-breakout, validation is a full sign flip to noise

| Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 4,085 | -0.000031 | contradicts (fade) | **0.0493** |
| Dev (2020-2022) | 10m | 4,085 | -0.000070 | contradicts (fade) | **0.0033** |
| Dev (2020-2022) | 15m | 4,085 | -0.000038 | contradicts (fade) | 0.2440 |
| Val (2023-2025) | 5m | 4,063 | +0.000004 | confirms | 0.8100 |
| Val (2023-2025) | 10m | 4,063 | +0.000012 | confirms | 0.6273 |
| Val (2023-2025) | 15m | 4,063 | +0.000007 | confirms | 0.8667 |

**Development leans toward the "false breakout" mechanism, not continuation** — a break out of a compressed
range tends to fade at 5m and 10m (both significant, p=0.049 and 0.003), with 15m directionally consistent but
not significant. **Validation is a full sign flip**, weakly leaning the opposite way (confirms/continuation)
at all three horizons, none remotely significant. This is a genuine, complete sign reversal between blocks —
not a fade of the same-signed effect (screen 1) and not a patternless flip within the same block across
sub-conditions (screen 2), but a clean flip of the entire block-level result.

## Classification (Part I §23)

**MARGINAL**, at the weaker end — real development-block evidence exists at two of three horizons for the
fade/false-breakout mechanism, but validation does not merely fail to confirm it, it points the other way
entirely, and the sample size here (~4,000 per block) is an order of magnitude smaller than every prior Phase A
screen, meaning the development result itself carries less statistical weight to begin with despite crossing
the 0.05 threshold. Not escalated, not re-tested with a different compression window or percentile this
session (Part II §II.7/§15).

## What this adds to the emerging picture

Four genuinely distinct Phase A constructions now tested, four different failure shapes: (1) dev-significant,
validation fades but stays same-signed; (2) dev-significant, validation patternless across sub-conditions; (3)
no dev signal at all; (4) dev-significant, validation fully sign-flips. None has survived the split-sample
discipline. The recurring theme across the three that did show a development-block effect (1, 2, 4) is a
short-term reversal/fade-type mechanism decaying under validation — worth keeping in mind as a possible
regime-specific property of the 2020-2022 window itself (elevated, event-driven volatility) rather than a
property of any individual candidate's own construction, though this remains undecided, not concluded.

## Next steps

- This specific construction (15-bar/20-day-ATR compression ratio, bottom decile, immediate next-bar break) is
  closed for now.
- Phase A's own manual-candidate list (price behavior, momentum, reversal, breakouts, compression/expansion,
  candle structure) has now been sampled across four genuinely distinct constructions with a consistent null
  result under validation. A reasonable next step is either one more genuinely distinct Phase A candidate
  (e.g. session-open-relative behavior, or a momentum-continuation test using a different lookback/horizon
  combination than screen 2's own streak-count design) or moving to Phase B (market structure — swing
  structure, structural breaks, prior-day/session levels) per the program's own research order.
