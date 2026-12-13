# Mega-cap after-hours earnings → MNQ next RTH session (pre-registered 2026-10-01, before computing)

**Why.**
- EARN (v22.510) covered only 15:59 → 16:54 on the earnings day.
- The natural next horizon, the following RTH session, was never tested.
- After-hours MNQ is thin. If the overnight reaction to mega-cap news over- or under-shoots, the next session should show reversal or continuation **beyond the ordinary overnight-gap behaviour**.

**Events.**
- SEC EDGAR 8-K Item 2.02 filings of the 10 largest NDX names (`data/sec_earnings_8k/megacap_8k_item202_2020_2026.csv`), accepted after 16:00 ET (AMC) on day d.
- Next session = the next MNQ RTH day.
- Several filings on the same evening count as one event.
- Discovery = 2020-2025 only (2026 events excluded: S2).

**Variables (MNQ OHLCV, 2020-2025 corpus only).**
- R = close(d, 15:59) → close(d+1, 09:29). The overnight reaction, known before the open.
- N = open(d+1, 09:30) → close(d+1, 15:59).

**Tests (family of 2, Holm).**
- **E1:** HAC regression over ALL sessions: N ~ R + R × EVENT + EVENT. The coefficient on R × EVENT is two-sided. It asks whether the overnight move behaves differently after earnings than on ordinary nights.
- **E2:** Spearman(R, N) on event days only, two-sided (descriptive magnitude, with the baseline Spearman on non-event days alongside).

**Screens:** halves (2020-22 / 2023-25); a trade version (direction = sign of the event-day relation estimated on 2020-22 only, checked on 2023-25) net of 1.5 pt.

**Sealed:** the 5-name 2011-2019 filing file with the S3 CFD (close → next open → close is measurable on the CFD) is reserved, untouched.


## RESULT (2026-10-01, `scripts/earnings_nextday_mnq.py`): NULL
- 177 mega-cap after-hours earnings nights (241 AMC filings, 2020-2025) among 1,168 sessions.
- **E1:** R x EVENT = -5.5 pt/SD (HAC p .79); halves +23.4 / -10.8. After earnings, the overnight reaction neither continues nor reverses differently from ordinary nights -> NULL.
- **E2:** event-night Spearman(R, N) +0.021 (p .79) vs baseline -0.005; halves +0.11 / -0.00 -> NULL.
- Holm 1.0 / 1.0. Trade (sign from H1): +15.8 / -21.0 -> fails.
- **Side observation (the EVENT control term, not a pre-registered test, NOT pursued):** the RTH session after a mega-cap earnings night averaged -33 pt vs other days (p .044). It exists only in 2024-25 (yearly differences +14, +11, +5, -10, -92, -142; halves +3 vs -7 and -68 vs +10). That is an era pattern of the kind S3 has rejected three times. Recorded only.
- S3 (2011-19 filings + CFD) not spent.
