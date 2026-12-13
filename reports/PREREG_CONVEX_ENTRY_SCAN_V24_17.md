# PRE-REGISTRATION v24.17 (hunt loop #5): convex-exit entry scan, i.e. new strategies with "small loss, big win" exits (family CXS), Databento only

Written 2026-11-05, before any number. Owner: "other things (not ODM1) that give higher return when right and lose less when wrong; research very well".

**Why it is new:** earlier whole-day scans (v23.137 Scan A, v24.12 VSM) and the v23.94 rule library used **fixed holding times** or each rule's own textbook exit. A convex exit (a fixed initial stop plus a trailing stop that lets winners run to the close) changes the payoff shape: many small losses and a few large wins. No scan has asked which **non-ODM1** entries have an edge under that exit.

**Exit (identical for every cell):** initial stop 1R from the entry; after each 1-minute close, stop = max(stop, best close − 1R); stop-first inside a bar (fill at the worse of the stop and the bar open); exit at the 15:59 close if not stopped; cost 1.5 pt. Two risk sizes: **R = 0.25 × ADR20** (ODM1-T's) and **R = 0.15 × ADR20** (tighter). ADR20 = median RTH range over the prior 20 sessions.

**Entries (all causal; entry at the next bar's open after the signal; none starts at 09:30 for the clock family, to stay away from ODM1):**
- **A, clock momentum:** window start 10:00, 10:30, …, 14:30 (10 starts) × length 15/30/60 min; trade if |move| > causal 2/3 quantile (prior 250 sessions); follow the move (30 entries).
- **B, opening-range breakout:** range of the first 15/30/60 minutes; the first close beyond it, from the end of the range to 14:00; follow (3 entries).
- **C, prior-day high/low break:** the first close beyond the prior RTH high or low between 10:00 and 14:00; follow (1 entry).
- **D, compression breakout:** from 10:30 to 14:00, the first bar whose close breaks the high/low of the prior 30 bars while that 30-bar range is < 0.15 × ADR20; follow (1 entry).
- **E, overnight gap:** |RTH open / prior RTH close − 1| > causal 2/3 quantile (year-boundary days dropped because of the per-year roll adjustment); enter at the 09:35 open; E1 follow the gap, E2 fade it (2 entries).

That gives 37 entries × 2 risk sizes = **74 cells**.

**Discovery (2020-2022):** net R per trade; one-sided t-test; BH-FDR at q = 0.10 over the 74 cells; survivors must also be positive in each of 2020, 2021 and 2022.

**Validation (2023-2025), survivors only:** mean > 0 with one-sided p < .05, Holm over the survivors; plus a random-direction placebo (the same entry bars, random side, 2,000 draws): the cell must beat the placebo's 95th percentile.

**Sealed one-shot (2026 Jan-May):** only the validated cell with the highest validation t; pass = mean R > 0 (a sign check, about 100 sessions).

**Reported for every cell:** trades, mean R, win rate, average win, average loss, so the payoff shape is visible.

**No rescue:** if nothing survives, convex exits do not create an edge for these entries, and the family is NULL.
