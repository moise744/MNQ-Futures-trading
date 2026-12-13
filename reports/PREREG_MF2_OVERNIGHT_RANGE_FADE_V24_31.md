# PRE-REGISTRATION v24.31 MF-2: overnight (Asia hours) range fade on MNQ — 2026-11-12

Written before any MF-2 number is computed. Databento MNQ 24-hour 1-minute bars (`reports/_intraday_cache/mnq_1m_24h.pkl`, part `old` = 2020-2025; part `new` = 2026, sealed).

## Novelty
Overnight MNQ was tested for session-open momentum (v23.104), the overnight drift (v23.85) and the end-of-day reversal held overnight (OER1). A repeated, several-times-a-night **mean-reversion** trade inside the Asia hours has not been tested.

## Counterparty block (§37)
| Question | Answer |
|---|---|
| Statistical | Between 20:00 and 02:00 New York, do moves away from the night's VWAP revert by more than costs? |
| Economic | Asia hours are thin and mostly without US news; a single aggressive order moves price further than its information justifies, and liquidity providers lean against it |
| Counterparty | **Liquidity takers in a thin book** (hedgers, Asian-session participants adjusting positions) who pay a price impact that mean-reverts |
| What makes them wrong / vulnerable | Impact without information; the night's average price is the fair anchor |
| Execution | Market entry at the next bar's open; stop first inside a bar; VWAP target only on a 1-tick trade-through; **2.0 pt** round trip (overnight cost, §20) |
| Prediction a noise pattern would not make | The fade beats its mirror (following the same moves), and works better in the quiet middle of the night (21:00-01:00) than near the European pre-open (01:00-02:00) |

## Rules (fixed now)
- Night = 20:00 to 02:00 New York (dated by the 20:00 date), Monday-Thursday nights only (no weekend or holiday gaps inside a night).
- Data guard: a night is skipped if any 1-minute close-to-close move exceeds 1% (roll or bad-tick protection).
- VWAP of the night from 20:00 (typical price × volume). **B = 0.25 × median of the previous 20 valid nights' 20:00-02:00 range**, in points.
- From 20:30 to 01:30, when flat: a 1-minute close ≥ B from the VWAP → fade at the next bar's open; stop = entry ± B against the trade; target = the current VWAP (trade-through); time stop 60 bars; flat by 02:00. Re-entry allowed after an exit.
- Unit R = B; net of 2.0 pt.
- **Mirror (falsification):** the same entries in the opposite direction (follow), with the same stop/target distances measured from entry.

## Tests
- **Discovery 2020-22:** fade mean net R per trade > 0 with one-sided p < .05 on night-level sums, AND fade > mirror, AND positive in at least 2 of 3 years.
- **Validation 2023-25:** one shot, the same conditions, only if discovery passes. **S2 2026:** one shot only if both pass.
- Descriptive: trades per night, win rate, the 21:00-01:00 vs 01:00-02:00 split, MAE.

## No rescue
No other window, band, stop or target is tried if this fails.
