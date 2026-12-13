# PREREG v23.142: ODM1-T on mornings after mega-cap earnings (overnight loop, angle 3)

**Written 2026-10-18 ~01:05 Kigali, before running.**

**Event:** the first RTH session whose 09:30 open comes after an SEC EDGAR 8-K item 2.02 acceptance by AAPL, MSFT, AMZN, GOOGL or META. The same 5 names are used in both eras; files from `data/sec_earnings_8k/`, with PIT acceptance times.

**Groups:** POST-EARN days vs OTHER days, among ODM1-T trades.

**Prediction (one-sided): POST-EARN < OTHER.** Earnings mornings are news-driven opens. ODM1 lost on CPI/NFP/OPEX mornings (v23.105): news-type opens do not continue the same way.

**Pass:**
- OTHER − POST-EARN > 0 in at least 3 of 4 sub-periods (the event is rare, about 10-20 trades per sub-period, so 4/4 is not demanded);
- one-sided Welch p < .05 (pooled).

**Reporting:** counted in the overnight family. A pass is forward-only (a possible "skip" rule).

**No rescue.**
