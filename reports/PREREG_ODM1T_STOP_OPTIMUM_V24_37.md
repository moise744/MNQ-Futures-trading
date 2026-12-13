# PRE-REGISTRATION v24.37: let the data choose ODM1-T's stop and trail (Databento only) (2026-11-27)

**Owner (2026-11-27):** "don't be limited by the stoploss I said, let the research find the optimal stoploss." The owner keeps a fixed dollar risk per trade, so a wider stop = a smaller position. Stops are therefore compared by **net R per trade** (= $ per trade at a fixed dollar risk ÷ that risk), never by points.

**Why new:** earlier stop/trail grids (v23.132, v23.137 scan B) selected on the 2012-19 CFD, which is now excluded (v24.5). On Databento only, the stop width has never been chosen by a pre-registered rule.

**Disclosure:** 2023-25 is not untouched for this question. v23.137 printed era-B results for 81 settings including R widths, and many ODM1-T tests used it. So a "pass" here sends a stop to the forward record only; it is never a confirmation.

Written before any result of this grid has been computed.

## §37 counterparty block

| Question | Answer |
|---|---|
| Statistical | Which stop/trail width maximises net R per trade on ODM1 entries? |
| Economic | ODM1 is a trend-day trade. A stop inside ordinary noise is hit by random wiggles (v23.116); a stop too wide gives back too much. There should be an interior optimum near the noise scale |
| Counterparty | Faders of the strong open (unchanged from ODM1) |
| Prediction a noise pattern would not make | A smooth, single-peaked R curve across neighbouring widths, with the same shape in 2020-22 and 2023-25, and not a lone spike |
| Execution | Market entry at 09:35; stop/trail on 1-minute closes as in the frozen engine; exit at 15:59 at the latest; cost 1.5 pt |

## Grid (frozen; 27 cells)

- **Entries:** the frozen ODM1 TOP-tier entries (`odm1t_mid_tier.tiers`), Databento MNQ 2020-2025; 2026 Jan-May descriptive only.
- **Initial stop** k × ADR20 (ADR in bp of price): k ∈ {0.10, 0.15, 0.20, 0.25, 0.35, 0.50, 0.75, 1.00, 1.50}.
- **Trail** (chandelier on closes, as in the frozen engine): distance = m × the initial stop, m ∈ {1, 2}; or **none** (the fixed stop only, hold to 15:59).
- **Unit:** R = net bp ÷ (k × ADR20). Boundary: k 0.25, m 1 must reproduce ODM1-T (+0.1355 R, 444 trades).

## Selection and check

- **Select** on 2020-22: the cell with the highest mean net R, **only among cells whose two grid neighbours in k (same trail) are both positive** (a robustness gate against a lone spike).
- **Check once** on 2023-25: the selected cell's mean R > the ODM1-T base (k 0.25, m 1), paired one-sided t-test, p < .10; and its mean R > 0 in 2023-25.

**Also reported:**
- the full grid in both halves;
- per year;
- win rate, average win/loss, worst trade in R;
- the longest losing run;
- $/yr at $15 risk;
- the position size at $15 risk at today's price (wider stops may need size steps below a broker's minimum).

## No rescue

Grid, gate and test are frozen. A fail keeps ODM1-T's 0.25 × ADR stop.
