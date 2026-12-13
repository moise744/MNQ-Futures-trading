# PRE-REGISTRATION v24.43: the big pattern scan on MNQ: candles, chart shapes, support/resistance, multi-timeframe and mathematical models (Databento; discovery 2020-22, check 2023-25) (2026-11-28)

**Owner (2026-11-28):** "do all possible: multiple timeframe analysis, patterns like engulfing, W shape, V shape, U shape, inside bars, support and resistance, mathematical models... think in all angles."

**Earlier related work (not repeated as-is):**
- v22.508: 18 educator setups;
- v23.94: 24 classic rules, no stop, 1-minute;
- FXI-35: 12 daily entries;
- v24.17: clock / ORB / prior-day / compression with a trail.

**New here:** candle and chart patterns on 5/15/60-minute bars, each with a stop and trail scaled to its own timeframe, plain and **multi-timeframe-aligned** versions, and four mathematical models, all in one family with one multiplicity correction and a same-day random-entry control.

Written before any result.

## §37 counterparty block

| Question | Answer |
|---|---|
| Statistical | Does any widely taught pattern carry net R > 0 after costs, beyond random entries in the same direction on the same day? |
| Economic | Patterns are where many discretionary traders act at once. If their orders are predictable, the other side profits |
| Counterparty | **Continuation patterns:** traders who fade the move. **Reversal patterns:** trend chasers who are late |
| Prediction a noise pattern would not make | The pattern beats same-day, same-direction random entries and survives the 2023-25 check |
| Execution | Market order at the next 1-minute open after the pattern's bar closes; 1.5 pt cost |

## Data and timing

**Data:** Databento MNQ RTH 1-minute 2020-2025, resampled to 5-minute (78/day), 15-minute (26/day) and 60-minute (6/day, 09:30-15:29) bars.

**Pattern history:** runs across days on the RTH-only series (disclosed: overnight gaps sit between sessions).

**Signals:**
- only on bars whose entry falls between 09:40 and 15:00;
- none in a year's first 3 sessions (per-year roll adjustment).

**ATR:** ATR14 of the pattern's timeframe, at the signal bar.

## Patterns (13; direction d = +1 bullish / −1 bearish)

| ID | Pattern | Definition |
|---|---|---|
| P1 | **Engulfing** | Bar body opposite to the prior bar and covering it; body larger |
| P2 | **Inside-bar breakout** | Bar i−1 is inside bar i−2; bar i closes beyond bar i−2's high/low → follow |
| P3 | **Pin bar / hammer / shooting star** | Wick ≥ 2× body and ≥ 60% of the range, close in the outer third, range ≥ 0.5 ATR → reversal |
| P4 | **Morning / evening star** | Big bar (body ≥ 0.6 ATR), small bar (body ≤ 0.3 ATR), then a bar closing past the big bar's body midpoint the other way |
| P5 | **Three soldiers / crows** | 3 same-colour bars, each closing beyond the last, bodies ≥ 0.3 ATR → continuation |
| P6 | **W double bottom / M double top** | In the last 30 bars, two fractal swing lows within 0.3 ATR of each other, ≥ 5 bars apart, with a swing high between; signal on the close above that neckline (mirror for M) |
| P7 | **V reversal** | Fall of ≥ 3 ATR from the 20-bar high to a low within ≤ 10 bars, then a close retracing ≥ 50% → long (mirror) |
| P8 | **U / rounding bottom** | Quadratic fit to the last 20 closes; curvature × 100 ≥ 0.5 ATR, vertex in bars 5-15, last close above the window's first close → long (mirror = rounding top) |
| P9 | **Support / resistance break** | Close beyond the most recent confirmed fractal swing high/low (2 bars each side) → follow; first break per swing |
| P10 | **Mean reversion (math, Ornstein-Uhlenbeck z)** | z = (close − mean60)/sd60; z goes below −2.5, then back above −2 → long (mirror) |
| P11 | **Holt trend flip (math, double-exponential smoothing)** | Level/slope smoothing (α 0.2, β 0.1); the slope changes sign with \|slope\| ≥ 0.05 ATR → follow |
| P12 | **Trending regime breakout (math, variance ratio)** | 20-bar Donchian close-breakout, only when VR(4) over 100 bars > 1.1 → follow |
| P13 | **Mean-reverting regime fade (math, variance ratio)** | 20-bar Donchian close-breakout faded, only when VR(4) < 0.9 |

## Variants

- **Timeframe:** 5, 15, 60 minutes.
- **Multi-timeframe:** PLAIN, or ALIGNED (only in the direction of the daily trend: prior close vs its 20-day average, known at the open).
- **Stop:** m × ATR_tf with m ∈ {1, 2}, a chandelier trail of the same distance on 1-minute closes, exit at the latest 15:59. Trades are non-overlapping within a cell.

**Cells:** 13 × 3 × 2 × 2 = **156**.

## Discovery 2020-2022

A cell survives if all hold:
- mean net R > 0, one-sided t-test;
- BH q < .10 over the 156 cells;
- its other-m twin also > 0;
- above the 95th percentile of a **same-day, same-direction random-minute control** (200 seeds; removes drift and day effects).

## Check 2023-2025 (survivors only, one shot)

- mean R > 0;
- Holm one-sided p < .05;
- above the control's 95th percentile.

2026 descriptive. A pass → S1 forward only.

## No rescue

All definitions and thresholds are frozen. The FX/gold run (FX-Majors-trading, 2015-20 discovery) mirrors this pre-registration.
