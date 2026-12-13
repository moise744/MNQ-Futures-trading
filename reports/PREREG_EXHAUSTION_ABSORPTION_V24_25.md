# PRE-REGISTRATION v24.25: aggressor exhaustion + passive absorption + replenishment → reversal (family EXA, MBO) — 2026-11-11

Written before any EXA number is computed. Owner request (2026-11-11): "even if it will need MBO, let's use what we have … think in all angles", with the six-step sequence: sellers aggress → heavy selling at a price → price stops falling → bid liquidity replenishes → selling pressure fades → price turns up.

## Novelty (§28) and honest priors
- **v23.130 M2** tested a single 30-second condition (heavy one-sided aggression with ≤ 1 tick of movement) and a 60/180-second fade: NULL. **v22.454** tested 5-minute absorption bins: NULL. **v24.22** (opening absorption) and **v23.169 C3** (absorption at CAA1 levels, EXPLORATORY) are related, not the same.
- **New here:** a **multi-stage, minute-scale sequence** (climax → stall → absorption → replenishment → fading aggression → confirmation), with the entry only *after* the turn is visible, and holds of 5-60 minutes. That last point matters, because v23.131 showed order-flow information decays within seconds. A sequence that needs a visible turn only has a chance if the reversal unfolds over minutes.
- **Prior: low.** Most order-flow constructions on MNQ have been null at retail speed.

## Counterparty block (§37)
| Question | Answer written before the test |
|---|---|
| Statistical | After a selling (buying) climax that stalls while passive buyers (sellers) absorb it and re-load, does MNQ reverse over the next 5-60 minutes by more than costs? |
| Economic | Forced or impatient aggressors (stop-outs, margin liquidations, momentum chasers) push price past fair value; a large passive participant absorbs them; once the forced flow is spent, nothing keeps price there |
| Counterparty | **The exhausted aggressors**, who sell because they must (stops, liquidation, a parent order with a deadline), and lose the overshoot. Our side is the same as the **absorbing passive buyer** |
| What makes them wrong / vulnerable | They sell into a bid that does not break: volume per tick of decline is high, the bid keeps re-loading (adds exceed cancels), and the selling rate falls |
| Execution | Enter on the confirmation (price trades above the stall-window high) at the next second's traded price, 1-second latency; delay curve 5 / 30 / 60 s; stop 1 tick beyond the climax extreme; 1.5 pt round trip |
| **Prediction a noise pattern would not make** | The reversal is **larger when absorption and replenishment are stronger** (dose-response), and the MBO-confirmed events beat the **price-only twin** (the same climax-stall-confirmation price pattern without the order-flow conditions) |

## Data and sets
- `reports/_mbo_cache/sec_panel/<date>.parquet`: 1-second RTH panels (`lp` last price, `bv`/`sv` aggressor volume, `addb`/`canb`/`adda`/`cana` passive adds and cancels per side).
- **Discovery: 2020 (MBO), all panel days.** **Sealed one-shot: 2026 Jan-May** (no order-flow family on exhaustion has computed on it; the 2026 panel was used only for trade-price execution checks).

## Definitions (fixed now; shown for the sell side, buy side mirrored)
1. **Imbalance** I5(t) = Σ over the last 300 seconds of (sv − bv).
2. **Climax:** I5 crosses above the causal threshold Q = the 99th percentile of I5 over the previous 20 panel days' RTH seconds, AND price is at its lowest point of the last 30 minutes. At most one event per side per 30 minutes.
3. **Climax low L** = the lowest price from the climax onward until the stall.
4. **Stall:** 60 consecutive seconds with no new low. The **stall window** is those 60 seconds.
5. Conditions measured over the stall window:
   - **fading:** sell aggressor volume rate ≤ 50% of the climax window's rate;
   - **replenishment:** bid adds − bid cancels > 0;
   - **absorption** A = climax-window sell volume ÷ (ticks fallen in the climax window + 1), compared with the causal 20-day median (A ≥ median).
6. **Confirmation:** within 5 minutes after the stall, price trades above the stall-window high. **Entry:** the next second's traded price (1-second latency). If there is no confirmation, there is no trade.
7. **Stop:** 1 tick below L. **Exits:** 5 / **15 (primary)** / 30 / 60 minutes after entry, or the stop if hit first; the 16:00 close at the latest. Net of 1.5 pt.
- **Price-only twin (falsification F1):** steps 2-4 and 6 with the same price definitions, but without the imbalance threshold and without the step-5 conditions (the climax = a new 30-minute low after a decline of at least the same causal 99th-percentile 5-minute drop).

## Tests (discovery 2020)
- **T1 (primary):** mean net points per trade at 15 minutes > 0, one-sided p < .05; positive in both halves of 2020 (H1 Jan-Jun, H2 Jul-Dec); positive ex-March 2020.
- **T2-T4:** the 5, 30 and 60-minute exits; Holm over T1-T4 for reporting.
- **F1:** EXA mean > price-only twin mean.
- **F2 (dose):** the top-absorption-tercile mean ≥ the bottom tercile (among EXA events).
- **Pass = T1 and F1 and F2.** Then: freeze, and one shot on 2026 (pass = mean net > 0 and > the twin).
- Descriptive: per-side, events per day, MAE/MFE, the delay curve, the stop-hit rate, R multiple.

## No rescue
No other threshold, window, stall length or exit is tried if this fails. A different construction is a new family.
