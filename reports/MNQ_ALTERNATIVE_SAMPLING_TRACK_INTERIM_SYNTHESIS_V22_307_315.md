# MNQ Alternative-Sampling Directional Discovery Track — Interim Synthesis (v22.307-315)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.315+)
**Status:** Consolidated interim synthesis, 8 screens. Framework-only — no new hypothesis tested, no result altered, not logged against any variant budget.

## 0. The question this track was opened to answer

Has this program's own consistent use of fixed 1-minute clock bars been hiding directional OHLC information that becomes visible when the market is sampled by activity rather than time?

## 1. Full screen tally

| # | Screen | Bar type | Mechanism category | Classification |
|---|---|---|---|---|
| 1 | Streak persistence | Volume | Directional persistence | NULL (sign-flip instability) |
| 2 | Extreme-move reversal | Volume | Reversal vs. continuation (flagship) | MARGINAL |
| 3 | Speed continuation | Volume | Activity-adjusted continuation (no time-bar analogue) | MARGINAL (FAST 1-bar) / NULL (SLOW) |
| 4 | Failed breakout | Volume | Failed move / rejection | MARGINAL |
| 5 | Extreme-move reversal | Dollar | Reversal vs. continuation (flagship) | MARGINAL |
| 6 | Extreme-move reversal | BVC-imbalance | Reversal vs. continuation (flagship) | MARGINAL |
| 7 | Compression→expansion | Volume | Duration-regime transition | NULL |
| 8 | Acceptance vs. rejection | Volume | Close-location quality at a fresh extreme | MARGINAL (reversal tendency) / NULL (discrimination) |

**Zero of the eight screens cleared the two-gate standard.** Two were clean NULLs from the outset (no real development signal to begin with); the remaining six all showed the identical shape this program has documented across 300+ prior screens on fixed time bars — a real, sometimes individually-significant development-block effect that fades or flips sign in validation.

## 2. What this track has actually established

**Category coverage against the owner's own requested list**: directional persistence (✓ tested), failed moves and subsequent response (✓ tested), acceptance vs. rejection (✓ tested), compression → expansion (✓ tested), activity-adjusted continuation (✓ tested, the one genuinely bar-native construction with no time-bar equivalent at all). Not yet directly isolated as their own dedicated construction: exhaustion → reversal as a standalone mechanism (touched on indirectly via the flagship reversal candidate and the acceptance/rejection screen, but not tested as its own explicit construction), repeated tests (not yet tested in volume-bar space — the closest analogue, level-fatigue, was tested on time bars, v22.109/110, both NULL), sequence/price-path structure (not yet tested).

**The single most informative result remains the 3-way bar-type comparison (screens 2, 5, 6)**: holding the flagship mechanism fixed and varying only the sampling metric, the development-block signal grew progressively stronger and cleaner as the metric moved from total activity (volume) toward one-sided order-flow pressure (dollar → BVC-imbalance) — a sensible, theoretically coherent gradient that activity-based sampling specifically, and only, made visible. This is a genuine, positive finding about WHAT activity sampling reveals in-sample. But it did not translate into out-of-sample robustness for any of the four representations tested (including the original time-bar version).

**A second recurring pattern, now confirmed a third time across representations (screen 8, alongside v22.29 and v22.173 on time bars)**: MNQ's own directional constructions built on "a fresh extreme was just set" carry a real, small, non-discriminable mean-reversion lean in development that does not survive validation — and critically, attempts to sharpen this with a confirming variable (volume divergence, A/D-line divergence, and now volume-bar close-location quality) consistently fail to separate a stronger or weaker sub-effect. This is now a well-established texture of this specific base phenomenon, independent of sampling representation.

## 3. Honest assessment

This is consistent with, not a contradiction of, the book-grounded competitive-liquidity-erosion account this program has relied on since v22.0: naive constructions built on a pattern's own recent, easily-detectable structure are exactly what competitive, adaptive liquidity provision exists to price in and erase. This lesson evidently generalizes across BOTH the construction dimension (which mechanism is tested) AND the sampling dimension (how bars are drawn) — a fresh finding for this specific track, not previously directly demonstrated.

**The track has not yet produced a candidate that clears this program's own two-gate standard.** Per the owner's own explicit instruction, this is being documented honestly rather than forced. It is not yet, however, a complete or conclusive answer to the track's own founding question — three requested mechanism categories (exhaustion→reversal as its own dedicated construction, repeated tests in volume-bar space, and sequence/price-path structure) remain untested, and the track's own infrastructure (volume, dollar, and BVC-imbalance bars, all boundary-case validated) is available for further work at low marginal cost per additional screen.

## 4. Recommendation, not decided

Continue with the three remaining untested mechanism categories before considering the track closed. If those also show the same instability pattern, an honest NULL closure for the track's own founding question ("does activity sampling reveal a robust, cost-surviving directional imbalance MNQ's own fixed-time-bar representation was hiding") would be well-supported and should be written up plainly, per the owner's own explicit acceptance of that outcome.

Full pytest suite reconfirmed 274 passed throughout this batch. Not logged against any variant budget. `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.
