# PRE-REGISTRATION v24.30 MF-1: fade stretches from VWAP on quiet-open days (medium frequency) — 2026-11-12

Owner request: "keep hunting for medium frequency trading ... do the research everywhere". Written before any MF-1 number is computed. Databento MNQ RTH 1-minute with volume (`reports/_intraday_cache/rth_days.pkl`).

## Novelty
- The VWAP stretch rule (v23.94 rule 17) was tested on **every** day with a time-weighted proxy: NULL, gross about 0.
- ODM1's tiers show a dose-response: the smallest third of opening moves (LOW) has no continuation (gross about 0, v23.194), while the largest third trends.
- **New: the interaction**, i.e. VWAP fades only on LOW-tier (quiet-open) days, with TOP days as the falsification control. The quiet-open state is known at 09:35, before any fade trade.

## Counterparty block (§37)
| Question | Answer |
|---|---|
| Statistical | On days whose first five minutes were quiet, do moves away from the session VWAP revert by more than costs? |
| Economic | Without an opening imbalance to work through, the day is more likely to be two-sided; liquidity providers and value buyers/sellers lean against moves away from the average price |
| Counterparty | **Breakout traders and stop orders that chase a move on a day with no follow-through**; their entries are absorbed by passive liquidity near VWAP |
| What makes them wrong / vulnerable | No trend day: the opening auction showed little imbalance |
| Execution | Market entry at the next bar's open; stop and target touch rules on 1-minute bars (stop first if both are touched; the VWAP target fills only if price trades through it by 1 tick); 1.5 pt per round trip |
| Prediction a noise pattern would not make | The fade is **better on LOW days than on TOP days** (where trends should run the fade over), with MID in between |

## Rules (fixed now)
- Tier (at 09:35): |09:30 open → 09:34 close| against the causal 1/3 and 2/3 quantiles of the previous 250 sessions (minimum 120): LOW / MID / TOP.
- ADR20 = median of the previous 20 sessions' (high − low) / open, in bp. **B = 0.15 × ADR20**, in points at the 09:30 open.
- VWAP = cumulative Σ(typical price × volume) / Σ volume from 09:30.
- From 10:00 to 14:59, when flat: if a 1-minute close is ≥ B above (below) VWAP, sell (buy) at the next bar's open. **Stop** = entry ± B (against the trade). **Target** = the VWAP of the bar (dynamic), filled only if price trades 1 tick through it. **Time stop** 60 bars, and flat by the 15:55 bar. Then the trade may re-enter after the exit bar.
- Unit: R = B. Net R per trade after 1.5 pt.

## Tests
- **Discovery 2020-22:** LOW-day mean net R per trade > 0 (one-sided p < .05 on **day-level sums**, since same-day trades are not independent), AND LOW > TOP (mean net R). Reported: MID, all days, trades per day, win rate, by year.
- **Validation 2023-25, one shot, frozen:** the same two conditions.
- **S2 2026 Jan-May:** one shot only if both pass (disclosure: the tier construction comes from the ODM1 family, which opened S2, so S2 is weaker evidence here).
- **Pass = discovery and validation.**

## No rescue
No other band width, stop, target, time window or tier cut is tried if this fails.
