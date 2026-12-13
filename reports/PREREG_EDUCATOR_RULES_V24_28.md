# PRE-REGISTRATION v24.28: the "five commandments" day-trading rules (David Green / "Unseen Warrior" video), tested on MNQ (2026-11-12)

Owner request: "let's learn from these ... maybe we are doing wrong ... apply to see what he says". Source: a pasted video transcript (an educator source, §6 source hierarchy level 6: a hypothesis generator, never evidence). Written before any number below is computed. Databento MNQ only (2020-25; Jan-May 2026 descriptive).

## The claims, turned into testable rules
| # | His rule | Our exact version |
|---|---|---|
| C1 | Scale out: sell half at +1R and move the stop to break-even; sell 25% more at +2R and move the stop to +1R ("never turn a winning trade into a losing trade") | **Ladder L:** 50% off at +1R (stop → entry), 25% off at +2R (stop → +1R), last 25% exits at its stop or 15:59. Target fills only if price trades through. Applied to the frozen ODM1 entries with the same initial 1R stop (R = 0.25 × ADR20) and compared with ODM1-T (1R chandelier trail) |
| C2 | A stop on every trade: 1% of price (his) or the average daily range (his mentor's) | **S1%:** ODM1 entries with a fixed stop at 1% of the entry price, otherwise hold to 15:59; compared with the ADR-based ODM1-T |
| C3 | Daily goal, then stop; never turn a winning day into a losing day (stop after giving back 20%); stop after 3 losing trades | **Daily rules on a many-trades-a-day strategy:** the v23.203 breakout-scalp engine run on every RTH day (09:35-15:00, the opening-move direction), 2:1 bracket, 15-bar time stop. Rules: G = stop when the day's P&L ≥ +4R (his "risk 50 to make 200"); L3 = stop after 3 losing trades; GB = after reaching +4R keep trading but stop after giving back 20% of the peak; G+L3 combined; versus no rule |
| C4 | Reversal swing trade: 3 days in one direction and RSI below 20 / above 80 → trade the reversal | **RSW:** after 3 consecutive up (down) RTH closes with RSI(14) > 80 (< 20) → short (long) at the next RTH open; stop 1 × ADR20; exit at the 3rd session's close. Also RSI(2), because RSI(14) rarely reaches 20/80 after only 3 days (both declared now; family of 2). Trades crossing a year boundary are dropped (the Databento series is roll-adjusted per year) |
| C5 | Journaling, instrument "personality" | Process advice, not testable here; the project already keeps a full ledger, and "instrument personality" matches our finding that ODM1 works only on the Nasdaq-100 (v23.106) |

## Counterparty block (§37)
| Question | Answer |
|---|---|
| Statistical | Do these rules raise net money per trade or per day on MNQ, or only change the shape of the results? |
| Economic | C1-C3 are money-management rules. Theory (and §22) says they cannot create an edge when trades are independent: they change how often you trade and the spread of daily results. C4 claims a short-term overextension reverts |
| Counterparty | For C4: late trend chasers who buy the third up day. For C1-C3 there is no counterparty claim: they are about the trader's own behaviour (overtrading, revenge trading) |
| What makes them wrong / vulnerable | C4: an overextended run with no new buyers left |
| Execution | Market entries, 1.5 pt round trip per trade (each partial exit is charged its share of the cost, i.e. no extra cost assumed for splitting, which flatters C1 slightly) |
| Testable prediction a noise pattern would not make | **C3 can only help if trades within a day are dependent** (a loss makes the next trade worse). We test that directly: the win rate after a loss vs after a win, same day. If they are equal, daily stop rules reduce losses only by trading less of a negative strategy |

## Pass bars (per claim)
- **C1, C2:** better mean net R per trade than ODM1-T in both halves (2020-22, 2023-25) AND not worse per-trade Sharpe. Otherwise FAIL (what it does to win rate and worst trade is reported).
- **C3:** a rule "helps" if it raises mean R per trading day in both halves versus no rule, while per-trade expectancy of the trades taken is reported alongside; the serial-dependence check is reported in full.
- **C4:** mean net per trade > 0 with one-sided p < .05, positive in both halves (each RSI version; Holm over 2).

## No rescue
No other ladder, goal size, loss count or RSI level is tried after seeing results.
