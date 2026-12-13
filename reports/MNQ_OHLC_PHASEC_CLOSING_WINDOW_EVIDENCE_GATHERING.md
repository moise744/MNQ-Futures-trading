# OHLC-Based Technical Edge Discovery Program — MNQ Phase C, Third Screen: Closing-Window Behavior

**RESEARCH_RULES.md v19.12, Part I §25 Phase C (time — closing window). Discovery-phase screen — NOT a pre-registered
hypothesis, no variant budget consumed.** Genuinely distinct from both prior Phase C screens (opening-range
breakout, an intraday breakout event; day-of-week, a single full-session daily observation): this tests whether
the final 15 minutes of RTH shows a systematic directional relationship with the day's own preceding move — the
natural mirror of the first Phase C screen.

## Mechanism, named loser (Part II §II.6), both tested, neither assumed (Part I §11)

The final 15 minutes of RTH is a well-documented period of concentrated activity (imminent session handoff,
closing-auction-related flow, day-trader position flattening). **Momentum-into-close**: the day's own
prevailing move continues as late participants chase it, or as directional flow mechanically concentrates near
the close. **Profit-taking-reversal**: day-session participants unwind winning positions before the close,
reversing the day's own move.

## Construction

`scripts/mnq_phaseC_closing_window_evidence_gathering.py`. RTH-only, pure OHLC. Pre-close return = RTH open to
15:45 ET; closing return = 15:45 to RTH close (16:00 ET, the final 15-minute window). Correlation between the
two, one observation per trading day. Same dev 2020-2022 / validation 2023-2025 split. 750 dev days, 744
validation days with both windows present.

## Result — a clean null, with the sign itself flipping between blocks

| Block | n | r | Lean | p |
|---|---|---|---|---|
| Dev (2020-2022) | 750 | +0.0606 | momentum-into-close | 0.1373 |
| Val (2023-2025) | 744 | -0.0564 | reversal-into-close | 0.2433 |

Neither block reaches significance, and the point estimate itself flips sign between blocks (weak momentum
lean in development, weak reversal lean in validation) — a genuinely patternless result, with no suspicious
asymmetry (Part I §10) to route to further scrutiny, since neither block clears significance in the first
place.

## Classification (Part I §23)

**NULL.** No development-block signal exists, and the sign instability between blocks argues against treating
either lean as meaningful. Not escalated, not re-tested with a different closing-window length (e.g. 5 or 30
minutes instead of 15) in this same session (Part II §II.7/§15).

## What this adds to the program's own record

The mirror-image pair to Phase C's own first screen (opening-range breakout, also NULL) — both ends of the RTH
session show no detectable directional relationship to their own immediately preceding price action at this
resolution, in contrast to Phase C's second screen (day-of-week), which did show a real if ultimately
single-year-concentrated tendency. Phase C is now reasonably sampled across three genuinely distinct
time-of-day constructions (opening window, day-of-week, closing window).

## Next steps

- This specific construction (15-minute closing window, correlation with pre-close return) is closed for now.
- Phase C judged sufficiently sampled after three distinct constructions. Move to Phase D (volatility regimes,
  compression/expansion, technical-setup × volatility-regime interactions) per Part I §25's own research order.
