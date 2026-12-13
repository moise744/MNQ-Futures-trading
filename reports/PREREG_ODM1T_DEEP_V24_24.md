# PRE-REGISTRATION v24.24: ODM1-T deep study — executable stops, edge health, $500 feasibility (2026-11-09)

Written before any number below is computed. Owner request: "try ODM1-T very deeply to see what we can improve on it". Databento MNQ only (2020-25; Jan-May 2026 descriptive because the ODM1 family touched it earlier; MBO 1-second trade-price panels for 2020 and 2026 used for prices only). **The entry rule is frozen; nothing here changes the signal.**

## Why these three questions (not more filters)
About 64 exit/management variants, 17 state filters (v23.140-v23.160), 7 ML studies (ML-001..007), sizing studies and entry variants (limit, pullback, delay) are already on record. The one untested gap is **implementation**: the research rule moves the stop after every 1-minute close for up to 6.5 hours (16:35-22:59 Kigali), which a manual trader cannot do reliably. A broker's native trailing stop trails the best *price* (tick by tick), not the best *close*, so it behaves differently.

## Counterparty block (§37)
| Question | Answer |
|---|---|
| Statistical | Does an executable stop method keep ODM1-T's result? Has ODM1-T weakened recently? |
| Economic | ODM1's continuation is unchanged; the question is how much of it survives a stop method a person or broker can run |
| Counterparty | Faders of the open (the hypothesis, v24.22 not supported in order flow, MECHANISM UNRESOLVED). For stops: CME stop orders rest with the exchange or broker and are not shown in the public book, so "stop hunting" of an individual micro stop is not a plausible mechanism; the risk is being stopped by ordinary noise if the trail is too tight |
| Execution | The whole study is execution: native trailing vs manual check-ins vs the research rule, at 1-minute and 1-second resolution |
| Testable prediction | If ODM1-T's profit comes from the trades that survive past 30 minutes (v23.138), then any method that trails on intrabar highs (tighter) loses mainly in that group; a method that updates less often loses little |

## Part A: executable stop methods (frozen entries; R = 0.25 x ADR20; mean net R per trade)
- **A0 research rule:** trail = best 1-minute close − 1R, updated each minute (baseline; must reproduce +0.1355R on 444 trades 2020-25).
- **A1 broker native trailing stop, 1R** off the best price reached. At 1-minute resolution the order of high and low inside a bar is unknown, so report a bracket: *optimistic* (the bar's low is checked before its high updates the trail) and *conservative* (high first). **A1b:** the same at 1.25R (pre-declared single alternative, because a price-based trail sits closer than a close-based one).
- **A2 manual check-ins every N minutes**, N = 5, 15, 30, 60: at each check-in the trader sets stop = best close so far − 1R (only tightening); the resting stop in between does not move.
- **A3 second resolution (2020 + 2026 MBO trade prices):** A0 (trail updated at each minute end), A1 and A1b on ticks (trail = best traded price − R, checked every second, fill at the next second's price).
- **Decision rule (implementation choice, not an edge test):** an executable method (A1, A1b or A2) is **recommended** if its mean R is within 0.03R of A0 in both halves (2020-22, 2023-25) and its second-resolution result (A3, where applicable) is not worse than A0's by more than 0.03R. If several qualify, the simplest (fewest actions) wins. If none qualifies, report the cost in R of each executable method.

## Part C: edge health (descriptive)
- Mean R by year 2020-2026 (2026 = Jan-May), rolling 100-trade mean R, long vs short by half, 2024-26 vs 2020-23 difference with a bootstrap CI. A drop is reported, not acted on (the kill switch governs forward use).

## Part D: $500 feasibility (descriptive engineering)
- 1R in dollars per micro by year and its distribution in 2025-26; share of signal days where 1R x 1 micro ≤ $25 / $50 / $100 (5% / 10% / 20% of $500) and those days' mean R (a volatility state; v23.123 found ODM1-T flat across VIX states, so no improvement is expected).
- Monte Carlo of a rule "take the trade only if 1 micro's 1R ≤ X% of equity" from $500, X = 5 / 10 / 20, 36 months, whole-month bootstrap of 2020-25 trades, realistic edge (−0.06R): median, 10% worst, P(≤ $125).

## No rescue
Entries are frozen; no new filter is adopted from Parts C or D. Any later change is forward-only.
