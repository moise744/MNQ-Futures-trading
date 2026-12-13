# MNQ Alternative-Sampling Directional Discovery Track — Synthesis (v22.307-312)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.312+)
**Status:** Consolidated synthesis of the first 6 screens of a new, owner-directed track. Framework-only — no new hypothesis tested, no result altered, not logged against any variant budget.

## 0. The question this track was opened to answer

Has this program's own consistent use of fixed 1-minute clock bars been hiding directional OHLC information that becomes visible when the market is sampled by activity rather than time?

## 1. Data-scope disclosure (established before any hypothesis work, still binding)

The project's own canonical MNQ corpus provides only `open/high/low/close/volume` per 1-minute bar — no trade-count field. Since MBO/order-book data is explicitly out of scope for this track:

- **Volume bars** and **dollar bars**: genuinely constructible from OHLCV alone — implemented.
- **Tick bars**: NOT genuinely constructible without a trade-count field — classified **BLOCKED** for this environment, not approximated.
- **Tick-imbalance bars**: approximated via a disclosed **BVC-based signed-volume proxy** (reusing the already-validated VPIN infrastructure), explicitly not a literal trade-level imbalance measure.

`engine/features/alt_bars.py` (causal, day-boundary-respecting, trailing-threshold construction) was boundary-case validated before any hypothesis was run (`scripts/alt_bars_boundary_case_validation.py`) — synthetic OHLC-aggregation correctness, day-boundary reset, threshold causality, and a real-data smoke test all passed.

## 2. The six screens

| # | Screen | Bar type | Mechanism | Classification |
|---|---|---|---|---|
| 1 | Streak persistence | Volume | Directional continuation/reversal | NULL |
| 2 | Extreme-move reversal | Volume | Reversal vs. continuation (flagship) | MARGINAL |
| 3 | Speed continuation | Volume | Fill-rate (activity-native, no time-bar analogue) | MARGINAL (FAST, 1-bar) / NULL (SLOW) |
| 4 | Failed breakout | Volume | Failed move / rejection | MARGINAL |
| 5 | Extreme-move reversal | Dollar | Reversal vs. continuation (flagship) | MARGINAL |
| 6 | Extreme-move reversal | BVC-imbalance | Reversal vs. continuation (flagship) | MARGINAL |

## 3. The central finding

**None of the six screens cleared the two-gate standard.** Every screen that showed any development-block signal reproduced the SAME shape this program has documented across 300+ prior screens on fixed time bars: a real, sometimes individually-significant development-block effect that fades or flips sign in validation. Volume-bar streak persistence (screen 1) even reproduced a specific, previously-documented INSTABILITY signature (both blocks individually significant, opposite signs) almost identical to the 1-minute sign-autocorrelation screen (v19.20).

**The 3-way bar-type comparison (screens 2, 5, 6) is the most informative single result**: holding the mechanism fixed (extreme-move reversal) and varying only the sampling metric (volume → dollar → BVC-imbalance), the development-block signal grew progressively stronger and cleaner as the metric became more directly tied to one-sided order-flow pressure (0/3 significant cells on the original time-bar version → 1/3 volume → 1/3 dollar → 2/3 imbalance) — a sensible, theoretically coherent gradient. **But validation never confirmed any of the four representations.** This is a genuinely informative negative result: activity-based sampling does change WHICH development-block signal is strongest, exactly as the underlying theory predicts, but it does not resolve the validation-stage instability that is this program's own single most consistent finding across every construction family and every sampling scheme tried to date.

## 4. Honest interim assessment

This is consistent with, not a contradiction of, the book-grounded account this program has relied on since v22.0 (Bouchaud/Bonart/Donier/Gould's own asymmetric-dynamical-liquidity resolution of the efficiency paradox): naive constructions built on a pattern's own recent, easily-detectable structure are exactly what competitive, adaptive liquidity provision exists to price in and erase — a lesson that evidently applies as much to activity-based sampling as it does to fixed-time sampling. Changing HOW bars are drawn changes which raw signal looks strongest in-sample; it does not by itself confer the kind of validation-stage robustness this program's own two-gate standard requires.

## 5. Next steps, not decided

(a) Continue testing genuinely distinct mechanism families (compression→expansion via bar-duration regime transitions, acceptance/rejection at value-area-style levels, repeated tests) on volume bars, per the owner's own explicitly requested category list — rather than continuing to re-test the same flagship mechanism on every remaining bar-type combination.
(b) If the pattern persists across several more genuinely distinct mechanisms, consider closing this track with an honest NULL conclusion for the underlying "does activity sampling reveal a robust, cost-surviving directional imbalance" question, per the owner's own explicit instruction that this is a fully acceptable outcome if reached honestly.
(c) A cost-net check has not yet been run on any MARGINAL finding from this track, since none has cleared the two-gate standard that this program's own standing discipline requires before trade-level/cost analysis is worth computing.

Full pytest suite reconfirmed 274 passed throughout this batch. Not logged against any variant budget. `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.
