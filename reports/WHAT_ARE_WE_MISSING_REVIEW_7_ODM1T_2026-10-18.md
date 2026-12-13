# §30 review #7: "What are we missing?" for ODM1-T (2026-10-18, after the overnight loop)

**Milestone:** 20 overnight angles (v23.140-v23.159) plus the ledger family correction (v23.160).
- 17 conditioning tests; after Holm, 0 survive.
- One realism check (v23.157) found no optimism in the 1-minute engine.

## The ten questions, for ODM1-T

1. **Information not measured.** Exchange opening-auction imbalance (the NOII feed), options order flow at the open, and intraday ETF creation/redemption flows. None of these are free or owned.
2. **Participant behaviour not observed.** Who trades the 09:30-09:34 move:
   - leveraged-ETF and index-fund rebalancing;
   - systematic trend followers;
   - retail.
   Needs account-type or auction data, which is not owned.
3. **Historically unavailable data.** MNQ MBO 2021-25, and NQ futures before 2019 with exchange volume. Both are purchase-only, and the owner rule is no purchases.
4. **Exists but not reconstructed point-in-time.** Timestamped consensus for 08:30 releases (only the calendar timing is owned).
5. **Horizon ignored.** None left:
   - entries from 09:35 to 10:00 tested (v23.107);
   - exits from 11:00 to 15:59 tested (v23.107, v23.134);
   - next day tested (v23.118).
6. **Interactions not investigated.** Two-way interactions were deliberately not mined. Each single state is about zero, so pairs would be a combinatorial search with high false-discovery risk.
7. **States not conditioned on.** Tested so far:
   - volatility level and change; trend; gap; pre-open move; pre-market range and volume;
   - prior-range breakout; closing push; streaks; weekday; month; holidays; news.
   Untested: options gamma at the open (GEX daily is owned). Gamma × opening momentum was NULL for the morning → afternoon move (v23.63), so the prior is low.
8. **Execution information missing.**
   - Real fills and slippage on a demo account, and the bid/ask spread at 09:35 and at stop triggers. The MBO panel has trade prices only, and stop slippage at the next second is already modelled.
   - **The forward record (S1) is the gap.**
9. **Earlier validated edges and their information.** The archived edges came from order flow, options and insider data. ODM1 is the only edge in the current framework built on price alone.
10. **Framework assumption that may suppress discovery.** The all-4-sub-periods-same-sign bar is strict; with about 100-200 trades per sub-period it has low power for differences of about 5 bp. This is deliberate: it guards against the 2020s-only patterns that failed seven times. It is not relaxed (neutrality, §0).

**Manufacturing check (Step 12):**
- No rule was changed after results.
- The one pass (breakout) was demoted after a robustness check and the family correction.
- No sealed set was used for discovery; 2026 was used descriptively only, as already disclosed.
- **Clean.**

## Conclusion

ODM1-T has no state filter in the owned layers, and further conditioning screens on owned data have low information value. The single highest-value step is unchanged: start the S1 forward record. That needs a demo account and 1-minute MNQ exports from June 2026 (24-hour session) dropped into `data/forward_bars/inbox/`. After that, `scripts/odm1t_daily.py` runs it with the pre-fixed kill switch.

Conclusion stays B/C: no D.
