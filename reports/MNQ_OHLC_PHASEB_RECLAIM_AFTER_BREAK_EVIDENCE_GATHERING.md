# OHLC-Based Technical Edge Discovery Program — MNQ Phase B, Third Screen: Reclaim After a Swing-Structure Break

**RESEARCH_RULES.md v19.9, Part I §25 Phase B (market structure — reclaim/loss of a prior level). Discovery-phase
screen — NOT a pre-registered hypothesis, no variant budget consumed.** Genuinely distinct from both prior
Phase B screens: screen 1 tested the break event itself; screen 2 tested the broader trend-state transition.
This screen tests a specific downstream event — after a level is broken, does price then *reclaiming* that
same level carry its own distinct directional signal, separate from the break's own.

## Mechanism, named loser (Part II §II.6), both tested, neither assumed (Part I §11)

A reclaim is a more advanced stage of the same stop-hunt/liquidity-grab story tested in screen 1 — if the
original break was a trap, participants who entered on the break itself (believing it genuine) are now
underwater once price reclaims the level, and are a structurally forced/slow counterparty as they exit.
**Reclaim-confirms-failure**: the reclaim is the real signal, and price continues in the reclaim's own
direction, away from the failed breakout. **Reclaim-is-also-noise**: the reclaim itself is not informative, and
price resumes the original break's own direction instead.

## Construction

`scripts/mnq_phaseB_reclaim_after_break_evidence_gathering.py`. RTH-only, pure OHLC. Reuses the same
fractal-confirmed swing-point break detection (K=3) as Phase B screen 1. After a confirmed break, the first
subsequent bar (within a 30-bar window, and before the tracked level itself updates to a new confirmed swing
point) whose close crosses back through the broken level is the reclaim event. Forward 5/10/15-minute return
signed onto the reclaim's own implied direction. Same dev 2020-2022 / validation 2023-2025 split. 11,057 dev
reclaims, 11,262 validation reclaims — roughly half the frequency of the original breaks (screen 1), since not
every break is subsequently reclaimed within the 30-bar window.

## Result — development partially significant, validation fades while staying same-signed

| Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 11,057 | +0.000041 | confirms reclaim | **0.0033** |
| Dev (2020-2022) | 10m | 11,057 | +0.000021 | confirms reclaim | 0.2967 |
| Dev (2020-2022) | 15m | 11,057 | +0.000055 | confirms reclaim | **0.0253** |
| Val (2023-2025) | 5m | 11,261 | +0.000007 | confirms reclaim | 0.5853 |
| Val (2023-2025) | 10m | 11,261 | +0.000010 | confirms reclaim | 0.6013 |
| Val (2023-2025) | 15m | 11,261 | +0.000013 | confirms reclaim | 0.5687 |

**Development is significant at 5m and 15m** (not 10m), consistently leaning toward "the reclaim confirms its
own direction" — i.e., a reclaim of a broken level is itself informative, and price continues in the reclaim's
own direction rather than resuming the original breakout. **Validation stays correctly signed at all three
horizons but clears no significance anywhere**, with point estimates roughly 3-6x smaller than development's
own. This is the same overall shape as Phase A's first screen (extreme-move reversal): a real if partial
development effect that fades, rather than reverses, under validation.

## Classification (Part I §23)

**MARGINAL.** Development shows genuine, if partial (2 of 3 horizons), significance; validation does not
contradict it — it stays correctly signed throughout — but does not independently confirm it either. Per Part
I §10, since validation does not clear significance at any horizon, this candidate does not pass both gates and
is not described as encouraging; per this session's own pre-specified rule, a year-by-year replication check is
reserved for candidates that do pass both gates, so it is not run here — the candidate is already correctly
disqualified from PROMISING/EXPLORATORY without it. Not escalated, not re-tested with a different reclaim
window (e.g. 15 or 60 bars instead of 30) in this same session (Part II §II.7/§15).

## What this adds to the emerging picture

Three genuinely distinct Phase B constructions now tested from the same swing-point infrastructure: the break
itself (real but year-concentrated signal, downgraded to MARGINAL after replication), the broader trend-state
transition (clean NULL), and the reclaim-of-a-broken-level (MARGINAL, dev-partial/validation-fades). Of the
three, only the original break event showed anything resembling a validation-block pass at all, and even that
did not survive a finer split. This is a reasonably thorough sampling of the swing-point family specifically.

## Next steps

- This specific construction (30-bar reclaim window, K=3 swings) is closed for now.
- Phase B has now been sampled with three genuinely distinct constructions (level break, trend-state
  transition, reclaim-after-break), covering the core "market structure" ideas named in Part I §5. A reasonable
  next step is either one further genuinely distinct Phase B candidate (e.g. session-high/session-low reclaim,
  distinct from the swing-point family entirely) or moving to Phase C (time-of-day) per the program's own
  research order (Part I §25).
