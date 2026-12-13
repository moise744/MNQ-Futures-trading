# Month-end balanced-fund rebalancing pressure → MNQ (pre-registered 2026-09-30, before computing)

**Why (§29; layer J scheduled flows × a PIT state).**
- Unconditional month-end was NULL (v22.511). The rebalancing *need* has never been used as a state.
- Mechanism: pensions and balanced funds with fixed stock/bond weights must sell equities near month-end (and more so at quarter-end) after stocks have outperformed bonds, and buy after they have underperformed.
- The losers are liquidity providers taking the other side of predictable, price-insensitive flow; front-runners compete for it.
- Staleness risk (§4.12): the idea is publicly documented, e.g. Harvey, Mazzoleni & Melone, "The Unintended Consequences of Rebalancing" (2025). So it is presumed priced until shown otherwise.

**State (PIT).**
- R = stock MTD return − bond MTD return.
- Stock = MNQ RTH close-to-close from the last close of the prior month.
- Bond ≈ −8 × ΔDGS10 (10-year yield change in % points, duration 8) over the same span, using only yields dated ≤ the day before the decision date. DGS10 is first-known after the close of the next business day, so this is conservative.

**Windows** (T = last trading day of the month).
- **W1 (mechanism, multi-session):** R measured through close(T−4); outcome close(T−4) → close(T).
- **W2 (intraday, MOC flows):** R through close(T−1); outcome on T, 15:00 → 15:59 close.
- **W3 (intraday, full session):** R through close(T−1); outcome on T, 09:30 open → 15:59 close.
- Predicted sign: **negative** for all three (outperformed stocks get sold).

**Family.**
- 3 primary Spearman tests (W1-W3), Holm.
- Secondary (pre-stated): quarter-end months only.
- **Falsification / placebo (pre-stated):** the same construction at mid-month (T = the 12th trading day of the month) should show no effect.
- Trade view for W2/W3: short if R > 0, long if R < 0, net 1.5 pt.

**Samples.**
- Discovery = MNQ month-ends 2020-01 to 2025-12 (72; 24 quarter-ends).
- S2 (2026) is not computed on.
- S3 (CFD 2012-2019, 96 month-ends; DGS10 available) is reserved for a one-shot confirmation. Power is to be checked before spending.

**Selection bar:** predicted sign in both halves (2020-22, 2023-25); placebo ≈ 0; for a trade version, net > 0 in both halves.


## RESULT (2026-09-30, `scripts/monthend_rebalancing_mnq.py`): NULL
- 71 month-ends in 2020-2025 (24 quarter-ends).
- **W1** (close T-4 -> close T): rho -0.110 (p .36). Halves -0.12 / -0.12: the predicted sign, but weak. The trade version flips (+42.9 / -24.5 bp).
- **W2** (last-day 15:00->close, MOC window): rho +0.081 (p .50). **Wrong sign.**
- **W3** (last-day open->close): rho -0.054 (p .66). Halves +0.11 / -0.29, sign flip.
- Holm 1.0 for all three.
- **Quarter-ends, where the mechanism should be strongest:** W1 +0.03, W2 +0.09, W3 -0.06. Nothing.
- Placebo (mid-month): no effect, as expected (Holm >= .77).
- Reading: no detectable rebalancing-pressure effect on MNQ at any horizon. If it exists, it is front-run or too small for this sample (low power at n=71). But the pre-stated strongest subset shows zero, so this is NULL, not UNDERPOWERED/PROMISING.
- S3 not spent.
