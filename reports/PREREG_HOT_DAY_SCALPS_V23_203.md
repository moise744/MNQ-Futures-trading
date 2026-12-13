# PRE-REGISTRATION v23.203: "hyper-scalping" on hot MNQ days (repeated breakout scalps in the trend direction)

Written 2026-11-01, before any number. Owner request: learn from a hyper-scalper (Relentless Trader). His elements, translated:
- trade only "hot" instruments → **ODM1 signal days** (big opening move, top tercile, causal);
- many quick trades in the move's direction → **repeated breakout scalps**;
- cut losers fast, aim for about 2:1 → **tight structural stop and a 2R target**.

**Prior tests (disclosed):** generic minute scalps sit at the cost floor (v23.94 library, v23.116 $10 stops, v23.130/131 MBO). This test is new because of the **hot-day gate** plus **repeated in-trend breakouts**.

**Rule HSC, mirrored for short days.** Run on every ODM1 signal day, direction = sign of the opening move. From 09:35 to 11:59 NY, one position at a time:
- **Trigger:** a 1-minute close above the highest high of the previous 5 bars.
- **Entry:** at the next bar's open.
- **Stop:** 1 tick below the lowest low of the last 5 bars, including the trigger bar. Risk r = entry − stop; skip if r ≤ 1 tick.
- **Target:** entry + 2r.
- **Time stop:** 15 bars, exit at that bar's close.
- **Exit order:** checked bar by bar; if a bar touches both the stop and the target, the stop counts first (conservative). A gap through either level fills at the open.
- **Re-arm:** a new trigger may start only after the previous exit bar.
- **Costs:** 1.5 pt (MNQ) / 0.942 bp × price (CFD), the same as ODM1.

**Control:** the same rule on non-signal days (opening move below the causal 2/3 quantile, direction = its sign). This tests whether "hot" matters.

**Data:** era A USATECH CFD 2012-19 (frozen-quote sessions dropped); era B MNQ 2020-25. Inspected data, two-era discovery.

**Pass (all must hold):**
1. HSC mean net R per trade > 0 in both eras.
2. Positive in at least 3 of 4 sub-periods.
3. HSC minus control > 0 in both eras.
4. One-sided t-test p < .05, pooled over both eras, on day-clustered daily R sums.

**Also reported:**
- trades per hot day; win rate; average win / average loss in R and $ per MNQ micro;
- the share of the cost in gross;
- money per day at 1 micro.

**If it fails:** no rescue (no other lookbacks, targets, windows or time stops).
