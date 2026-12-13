# PRE-REGISTRATION v24.42: the levels traders use, on MNQ: bounce or break, stop chosen by the data (Databento, discovery 2020-22, check 2023-25) (2026-11-28)

**Owner (2026-11-28):** "people use levels... every day they make or lose money, but at the end of the month gain something; why not us?"

**Novelty check (done):**
- Classic floor pivots (P/R1/S1), prior-day close, overnight high/low and prior-week high/low have never been tested on MNQ as **plain bounce/break trades with a stop**.
- Earlier level work covered only: absorption at levels (CAA1 family, v22.23/24, v22.502, v22.533), prior-day high/low breaks with no stop (v23.94), round numbers on FX (FXI-39, NULL).
- **Round numbers are excluded on MNQ:** the Databento series is roll-adjusted per year, so "round" levels in it are not the real prices traders saw (a known data limit, v23.89).

Written before any result.

## §37 counterparty block

| Question | Answer |
|---|---|
| Statistical | Does a first touch of a widely watched level produce a tradable bounce, or a tradable break? |
| Economic | Many traders place resting orders and stops at the same visible levels, so liquidity clusters there |
| Counterparty | **Bounce:** breakout traders who buy the touch and get absorbed by resting orders. **Break:** faders whose stops sit just beyond the level and are forced out |
| Prediction a noise pattern would not make | The reaction beats random-direction entries at the same minutes, and holds in 2023-25 |
| Execution | Market order at the next 1-minute open, 1.5 pt cost, stop/trail on 1-minute data |

## Levels (10; prior data only; the same calendar year as the trade day)

| Level | Definition |
|---|---|
| PDH / PDL / PDC | Prior RTH high, low and close |
| ONH / ONL | High / low 18:00 → 09:29 (24-hour bars) |
| PP | Classic floor pivot (PDH + PDL + PDC)/3 |
| R1 / S1 | 2·PP − PDL and 2·PP − PDH |
| PWH / PWL | High / low of the prior Monday-Friday RTH week |

## Rules (frozen)

**Classifying levels:**
- at 09:34, a level above the 09:34 close is a resistance level, one below it is a support level;
- touches are counted from 09:35 to 15:00;
- the first touch only, one trade per level per day.

**Bounce:**
- for a level above the 09:34 close: the first bar whose high ≥ the level → short at the next open;
- for a level below it: the first bar whose low ≤ the level → long at the next open.

**Break:** the first bar that closes beyond the level → trade in the break direction at the next open.

**Risk and exit:**
- stop k × ADR20 points;
- a chandelier trail of the same distance on closes;
- exit at the latest 15:59;
- stop-first within a bar;
- k ∈ {0.10, 0.15, 0.25} (the data chooses).

**Cells:** 10 levels × 2 reactions × 3 k = **60 cells**.

## Discovery 2020-2022

A cell survives if all hold:
- mean net R > 0, one-sided t-test;
- BH q < .10 across the 60 cells;
- its k-neighbour(s) in the same level/reaction positive;
- above the 95th percentile of random-direction entries at the same bars (200 seeds).

## Check 2023-2025 (survivors only, one shot)

- mean R > 0;
- Holm-adjusted one-sided p < .05 across the survivors;
- above the random 95th percentile.

2026 Jan-May descriptive. A pass → S1 forward only (ODM1-family logic: 2026 not used for selection).

**Reported:** per cell n, R, win rate, and $/yr at $15 risk.

## No rescue

Levels, windows, ks and gates are frozen.
