# MNQ/XAU-USD v22.346-353 Segment Synthesis — Candlestick-Family Fresh Base Mechanisms

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.353+)
**Status:** Framework-only synthesis — no new hypothesis tested, no result altered, not logged against any variant budget. Mirrors the established checkpoint precedent (v20.7, v21.7, v22.14/22/31/48, v22.176, v22.281/289, v22.313/316, v22.320, v22.344).

## 1. Scope

This synthesis consolidates the second sub-phase of the segment begun at v22.334 (the first sub-phase, reference-level filter recipe + Roll-spread conditioning + first 8 fresh base mechanisms, was synthesized at v22.344). This sub-phase (v22.346-353, 8 dated entries) is dominated by classical candlestick-pattern and level-based BASE mechanisms, continuing the fresh-base-mechanism hunt per the segment synthesis's own "next steps" recommendation.

## 2. Tally

| Version | Construction | Classification |
|---|---|---|
| v22.346 | Single isolated Doji → next-bar resolution | NULL, decisively (n≈38k/block) |
| v22.347 | Morning Star / Evening Star (3-bar reversal) | NULL, decisively (n≈2,988/block) |
| v22.348 | Harami (2-bar body-in-body) | NULL, decisively (n≈17-19k/block) |
| v22.349 | Tweezer Top/Bottom (matched adjacent extremes) | **PROMISING/EXPLORATORY (statistical existence) — REJECTED (cost)** |
| v22.350 | Belt Hold (single-bar, opens at own extreme) | NULL, decisively (n≈33k/block) |
| v22.351 | Inside-Outside (contraction-then-expansion, MNQ) | MARGINAL (REVERSAL, dev decisive, validation fades) |
| v22.352 | Inside-Outside cross-tested on XAU/USD | NULL — does not replicate |
| v22.353 | Prior calendar week's high/low breakout | NULL, power-limited |

**8 screens: 1 statistical-existence-promising-but-cost-rejected, 1 MARGINAL, 6 clean NULL.**

## 3. Central findings

**The Tweezer Top/Bottom candidate (v22.349) is the single most thoroughly-corroborated gross-statistics finding this program has produced since the book-grounded chapter** — a genuine two-gate pass at 10m, 6/6-year replication with zero dissent, and a clean parameter-robustness pass, all on an enormous sample (n≈76,000/block). It is also decisively rejected on tradability: MFE/MAE sits at essentially exact parity in both blocks, and the gross edge (0.23-0.33 points/trade) is far too small to clear the disclosed 1.5-point round-turn cost, with net-of-cost means significantly negative (not merely non-significant) in both blocks. This is a textbook instance of the book's own competitive-equilibrium account (v22.0): a genuinely real, statistically decisive pattern that has been priced down to almost exactly the market-making break-even point.

**Every other single-bar/2-bar/3-bar candlestick construction tested this sub-phase was a clean, decisive NULL** (Doji resolution, Morning/Evening Star, Harami, Belt Hold) — four genuinely distinct classical patterns, all showing essentially zero detectable effect on very large samples, consistent with the staleness gate's own expectation for widely-taught, decades-old (or centuries-old, in the case of Japanese candlestick theory) named patterns.

**The Inside-Outside contraction-then-expansion sequence (v22.351) actively contradicts, not merely fails to confirm, the classical "breakout continuation" reading** — development is decisively significant for REVERSAL, not continuation, at all 3 horizons — but this does not survive validation (a fade, not a sign flip) and does not replicate on XAU/USD at all (v22.352). This joins the swing-break "retest and hold" finding (v22.337, from the prior sub-phase) as a second instance this segment of a widely-taught discretionary continuation belief being decisively contradicted in development, though neither clears the full two-gate standard.

**The prior-week-level breakout (v22.353) closes out the weekly-timeframe level family** (joining Monday-range-week-breakout v22.127, both NULL) — MNQ shows no detectable reaction to breaking either kind of weekly reference level, in sharp contrast to the genuine, well-replicated daily-level absorption mechanism underlying `MNQ_CAA1`.

## 4. Segment-level running tally (v22.334 onward)

14 fresh base mechanisms plus 2 cross-instrument replications now tested since v22.334: 3 MARGINAL (swing-break retest-hold v22.337, overnight confirmed-breakout continuation v22.340, Inside-Outside reversal v22.351), 10 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer v22.349). Zero two-gate directional passes with surviving tradability; zero formal registrations. MNQ-OHLC ledger unchanged at 3/60, XAU-OHLC at 1/60.

## 5. Next steps, offered not decided

- Continue fresh base-mechanism hunting, moving away from candlestick-family constructions specifically (now well-sampled: single-bar, 2-bar, 3-bar geometries all tested) toward structural/session/level constructions per §16's own MARKET STATE → EVENT → REACTION target shape.
- Consider whether the Tweezer candidate's own decisive statistical existence (even though untradable as specified) is worth a brief note in MEMORY.md, given it is among the cleanest gross-statistics findings this program has produced — currently judged not materially changing the program-level "no new tradable edge found" picture, since Question C is decisively closed.
- `MNQ_CAA1`/`XAUUSD_ARLB1` remain entirely frozen and untouched throughout.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — synthesis, not a hypothesis test.
