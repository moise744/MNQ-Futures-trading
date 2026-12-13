# Event family 2 (v22.511) and intraday momentum on high-volatility days (v22.512), 2026-09-28

No MBO data. Trusted data only: Databento MNQ, the MBO-reconstructed 2026 minute bars, FRED VIXCLS, and the investing.com calendar.

## v22.511: remaining scheduled events (`scripts/event_scalp_family2.py`) -- all NULL

| Test (pre-registered) | DEV mean (n) | VAL mean (n) | Holm |
|---|---|---|---|
| 10Y/30Y auction 13:00, 3-min reaction → continue to 13:30 | -1.2 (72) | +3.6 (48) | 1.0 |
| Crude inventories 10:30 → 10:45 continuation | -0.7 (155) | -2.6 (100) | 1.0 |
| Powell speaks/testifies, 5-min reaction → +30 min | +5.2 (53) | +1.0 (27) | 1.0 |
| Monthly OPEX: fade the 09:30-14:00 move into the close (pin) | -3.0 (35) | -14.0 (35) | 1.0 |
| Month-end last hour: fade month-to-date (rebalancing) | +3.8 (32) | -17.8 (34) | 1.0 |

The minute-scale event space is now covered. The only event lead remains mega-cap earnings (v22.510).

## v22.512: intraday momentum on high-volatility days (`scripts/intraday_momentum_highvol.py`)

**Motivation:** literature-pre-specified, not a rescue. Gao, Han, Li & Zhou (2018) find intraday momentum is stronger on high-volatility days. v22.508 showed morning→afternoon continuation only in the volatile years.

**Mechanism** (named loser): when VIX is high, dealers are typically short gamma and volatility-targeting and risk-parity funds de-risk intraday. Both hedge in the direction of the move, so the morning direction keeps being pushed into the close. The losers are liquidity providers who fade the morning move.

**Pre-registered design:**
- Four tests: G1/G2 (first 30 min → last 30 min) and G3/G4 (morning 09:30-12:00 → 12:00-close).
- Each is conditioned on the causal top tercile of either the prior-day VIX (FRED) or the first-30-minute range / ATR.
- Terciles are expanding, starting after 250 days, so 2020 is excluded.

**Pre-registered result: none survives (Holm ≥ .74).**
- First-30 → last-30 is negative or ~0 everywhere; Gao et al.'s version does not hold on MNQ, even on high-volatility days.
- **G3 (morning → afternoon | high prior-day VIX): +18.5 DEV (p .19, n=105), +37.3 VAL (p .49, n=40), +73.1 fresh 2026 (p .10, n=21).** By year: +26, +18, -3, +6, +49, +73.

**Follow-up** (post-hoc, disclosed): fixed VIX thresholds, which also restore 2020.
- Dose-response:

  | Condition | Mean (pt) | n | p |
  |---|---|---|---|
  | VIX > 20 | +15.2 | 582 | .012 |
  | VIX > 22.5 | +19.0 | 400 | .018 |
  | VIX > 25 | +25.6 | 264 | .019 |
  | VIX > 30 | +38.5 | 95 | .11 |

- VIX > 20 by block:
  - DEV +12.3 (p .03, n=445, median +16, 57% win);
  - VAL +16.1 (p .45, n=108);
  - fresh 2026 +56.5 (p .09, n=29).
- VIX > 20 by year: 2020 +12.8, 2021 -3.0, 2022 +18.5, 2023 -8.6, 2024 -5.7, 2025 +47.9, 2026 +56.5.
- Tail dependence: without the top 5 days the mean is +8.9; the 5%-winsorized mean is +13.8 (p .001).
- Direction and overlap:
  - Long +46 vs short +10.
  - On capitulation-flag days (NDC2/D2N) +56.5 vs +14.1 on other days.
  - It partly overlaps our capitulation family and has a long skew.

**Classification: MARGINAL.**
- For: dose-response in VIX; sign-consistent across DEV, VAL and fresh 2026.
- Against: VAL not individually significant; negative in the calm high-VIX years 2021/2023/2024; tail-heavy; partly the capitulation effect.

**Frozen forward rule, disclosed as a post-hoc threshold choice:** if the prior-day VIX close > 20, trade the sign of 09:30→11:59 from 11:59 to 15:59. Not a scalp: a half-session hold.

No variant budget consumed.
