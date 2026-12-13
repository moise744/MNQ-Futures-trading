# Bitcoin weekend move → MNQ Monday (pre-registered 2026-10-01, before fetching or computing)

**Why (§29, layer G cross-market; new vs the Null Ledger).**
- The weekend is the only regular window when BTC trades and MNQ is closed (Fri 17:00 → Sun 18:00 ET).
- The earlier BTC screen (`BTC_MNQ_SPILLOVER_EVIDENCE_GATHERING.md`) used Yahoo daily data (now banned as evidence) and a calendar-day lag, and never isolated the weekend.

**Two mechanisms, both named:**
- **under-reaction:** the Sunday open only partly prices the weekend information, so Monday RTH continues it;
- **over-reaction:** weekend crypto moves are retail/leveraged noise, so the MNQ Sunday-open gap reverts by the Monday close.

Two-sided.

**Data.**
- Binance BTCUSDT 1-hour klines (official API, not Yahoo), 2019-12 → 2025-12. A crypto venue price; labelled as such.
- MNQ 1-minute OHLCV (full sessions, roll-adjusted corpus). Weeks with a Friday or Monday holiday are excluded. Weekends that span a contract roll (MNQ gap more than 3% in absolute size) are excluded and the count is reported.

**Definitions (fixed now; all ET, DST-aware).**
- BTC_wk = ln(BTC close of the hour ending Sun 18:00 / BTC close of the hour ending Fri 17:00).
- GAP = MNQ first trade price at or after Sun 18:00 (first bar) / Fri last bar before 17:00 − 1.
- MON = MNQ Monday RTH 09:30 open → 15:59 close, in points.
- Also: SUNNIGHT = MNQ Sun first bar → Mon 09:29 close.

**Tests (family of 3, Holm).**
- **B1 premise (descriptive, not counted):** corr(BTC_wk, GAP) > 0.
- **B2:** Spearman(BTC_wk, MON).
- **B3:** HAC regression MON ~ BTC_wk + GAP: does BTC carry information beyond MNQ's own gap? Coefficient on BTC_wk.
- **B4:** Spearman(BTC_wk, SUNNIGHT): does the overnight continue or revert the weekend information before the RTH open? (mechanism, overnight)

**Screens:** halves (2020-22 / 2023-25) with the same sign; years; a trade version (sign set from the first half only, checked on the second) net of 1.5 pt.

**Discovery:** 2020-2025 only. Weekends of 2026 are not fetched (S2 sealed).


## RESULT (2026-10-01, `scripts/btc_weekend_mnq.py`): NULL
- 260 weekends 2020-2025 (Binance BTCUSDT 1h; MNQ 2020-2025 corpus only, sealed 2026 bars not loaded); 0 roll exclusions.
- **B1 premise:** BTC weekend move vs MNQ Sunday-open gap rho +0.339 (p < .0001). The weekend information is priced at the Sunday open.
- **B2:** BTC weekend -> Monday RTH: rho -0.065 (p .30); halves -0.08 / -0.04; years flip (2021 -0.27, 2022 +0.13) -> NULL.
- **B3:** with MNQ's own gap as a control, BTC coefficient -4.4 pt/SD (p .71). **BTC adds nothing beyond MNQ's gap.**
- **B4:** BTC weekend -> Sunday night (Sun 18:00 -> Mon 09:29): rho +0.10 (p .10); halves +0.05 / +0.16 -> NULL/weak.
- Holm .59 / .71 / .30. Trade (sign from H1): +5.0 / -7.6 -> fails.
- **Side observation (post-hoc, NOT pursued):** MNQ's own Sunday-open gap reverses on Monday RTH (-34.7 pt/SD, HAC p .014). It belongs to the exhausted gap family (Null Ledger) and likely overlaps the archived Monday-RTH strategy. Recorded only.
