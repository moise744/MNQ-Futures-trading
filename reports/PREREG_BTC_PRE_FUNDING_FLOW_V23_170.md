# PREREG v23.170: Bitcoin perpetual pre-funding-settlement flow (owner: "find other strategies")

**Written 2026-10-18, before any pre-settlement window return was computed.**

**Mechanism (forced flow, like the MNQ auctions):**
- Binance BTCUSDT perpetual funding settles at 00:00, 08:00 and 16:00 UTC.
- Holders of the paying side avoid the payment by closing just before the settlement: longs when funding is positive, shorts when it is negative.
- This predicts a drift against the paying side in the minutes before settlement, and possibly a rebound after it.
- **Novelty:** the crypto project tested funding extremes against **8-72 h forward** returns; the pre-settlement minutes were never tested. Retail crypto lore claims this, so the staleness gate applies.

**Point-in-time:** the signal uses the **previous** settlement's realised funding rate (known 8 hours earlier), never the rate of the settlement being traded.

**Data:** Binance BTCUSDT perpetual 1-minute klines and the funding history, 2020-2025, in halves 2020-22 / 2023-25. 2026 not fetched.

**Signal and trade:**
- f = the previous settlement's funding rate.
- **High:** f > the causal top-tercile cut (prior 270 settlements ≈ 90 days, minimum 90) → SHORT.
- **Low:** f < the causal bottom-tercile cut → LONG.
- Middle: no trade.
- Enter at the open of the bar 30 minutes before settlement (T−30 m). Exit at the close of the bar T−1 m (just before settlement; no funding is paid or received).
- **Costs:** taker 5 bp per side = **10 bp round trip** (Binance VIP0 USDT-M). Maker 2 bp per side = 4 bp is reported as the best case.

**PASS (all required):**
1. pooled mean net (10 bp cost) > 0, one-sided p < .05;
2. net > 0 in both halves;
3. above the 95th percentile of a sign placebo (1,000 runs).

**Reported, not gated:**
- gross;
- the maker-cost net;
- the post-settlement rebound window (T → T+30 m, opposite direction);
- each side (high-funding shorts, low-funding longs);
- by year;
- each settlement hour (00 / 08 / 16 UTC).

**Falsification:** the same rule on a placebo time 4 hours away from any settlement (04:00 / 12:00 / 20:00 UTC, previous funding as the signal) should show nothing.

**If it passes:** freeze it as BPF1 and run a one-shot on 2026 Jan-May (fresh fetch). Also flagged for the owner: Rwanda (BNR) crypto restrictions and exchange access are owner decisions.

**No rescue.**
