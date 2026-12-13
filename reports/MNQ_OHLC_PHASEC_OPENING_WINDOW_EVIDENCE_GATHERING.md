# OHLC-Based Technical Edge Discovery Program — MNQ Phase C, First Screen: Opening-Range Breakout

**RESEARCH_RULES.md v19.10, Part I §25 Phase C (time — session open, opening window). Discovery-phase screen — NOT a
pre-registered hypothesis, no variant budget consumed.** The program's first Phase C candidate, following
Phase A's five-screen round and Phase B's three-screen round (all closed). Genuinely distinct from every prior
screen: conditions on time-of-day specifically (the first 15 minutes of RTH), not a rolling statistic or a
swing-point structure.

## Mechanism, named loser (Part II §II.6), staleness gate applied explicitly (Part II §II.7)

The opening 15 minutes reflects the market's own initial price discovery after the overnight session; a break
of that range is a classic, widely-known signal many participants explicitly trade on. **This is exactly the
kind of famous, easily-interpreted public pattern the staleness gate (Part II §II.7) warns about** — if
genuinely priced away by widespread use, no edge should remain, or any edge exists only briefly before being
absorbed. Tested without assuming either continuation or fade in advance (Part I §11).

## Construction

`scripts/mnq_phaseC_opening_window_evidence_gathering.py`. RTH-only, pure OHLC. Opening range = high/low of the
first 15 one-minute bars (09:30-09:44 ET), fully known (no lookahead) once the window closes. The first bar
from 09:45 onward whose close breaks above/below that range defines the event, first break per day per
direction only. Forward 5/10/15/30-minute return signed onto the break's own direction. Same dev 2020-2022 /
validation 2023-2025 split. A much rarer signal than any prior screen — 1,131 dev breaks, 1,139 validation
breaks (roughly 1.5 per trading day, since a day can register both an up- and a down-break).

## Result — a clean null

| Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 1,131 | -0.000021 | fade | 0.5687 |
| Dev (2020-2022) | 10m | 1,131 | -0.000135 | fade | 0.1033 |
| Dev (2020-2022) | 15m | 1,131 | -0.000110 | fade | 0.3033 |
| Dev (2020-2022) | 30m | 1,131 | -0.000144 | fade | 0.3207 |
| Val (2023-2025) | 5m | 1,139 | -0.000042 | fade | 0.1367 |
| Val (2023-2025) | 10m | 1,139 | -0.000003 | fade | 0.8153 |
| Val (2023-2025) | 15m | 1,139 | +0.000025 | continuation | 0.6233 |
| Val (2023-2025) | 30m | 1,139 | -0.000001 | fade | 0.9733 |

No cell in either block reaches significance at any of the four horizons tested. The lean is weakly toward
"fade" (contradicting the breakout's own direction) in most cells, but not consistently — validation's own 15m
horizon flips to a weak continuation lean, and none of this is remotely close to significant regardless of
sign. This is consistent with the staleness-gate expectation for a widely-known pattern.

## Classification (Part I §23)

**NULL.** No development-block signal exists to be skeptical about, at any of the four horizons tested. This
is a reasonably powered null (n≈1,130 per block is smaller than most prior screens but still meaningfully more
than Phase A's own prior-day-level screen), and its outcome is consistent both with the staleness gate's own
expectation and with market intuition (a level this widely watched should not carry a large, easily-captured
edge on a 1-minute-resolution dataset). Not escalated, not re-tested with a different opening-window length
(e.g. 5 or 30 minutes instead of 15) in this same session (Part II §II.7/§15).

## Next steps

- This specific construction (15-minute opening window, RTH-only) is closed for now.
- Continue Phase C with a genuinely distinct time-of-day candidate (e.g. day-of-week effects, or the
  closing-window's own behavior) per Part I §25's own research order.
