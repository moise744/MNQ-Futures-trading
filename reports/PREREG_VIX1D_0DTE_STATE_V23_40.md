# VIX1D (0DTE-implied one-day volatility) as an MNQ state (pre-registered 2026-10-02, before computing)

**Why (§29 item 3: options at 0DTE resolution, the top-ranked missing layer).**
- CBOE VIX1D is the only free window onto 0DTE option pricing.
- The VIX1D/VIX ratio measures how rich *today's* expected move is relative to the month: 0DTE demand.

**PIT rule (methodology-availability bias, §4.12).**
- VIX1D launched on 2023-04-24. Values before that date are a CBOE back-calculation that no trader could see, so they are **excluded**.
- The prior-day CLOSE (first-known after 16:15 ET) is used for session d.
- Data: `data/cboe/vix1d_history.csv` (cdn.cboe.com, retrieved 2026-10-02) and FRED VIXCLS.
- Sample: 2023-04-25 → 2025-12-31 (S2 2026 is not computed on).

**State:** R = ln(VIX1D_close(d−1) / VIX_close(d−1)).

**Tests (family of 3, Holm).**
- **M1 (magnitude, Question A):** Spearman(R, RTH range(d) / causal 20-day mean range), with a HAC regression controlling for VIX itself. Predicted > 0 beyond VIX.
- **D1 (direction):** Spearman(R, RTH open→close(d)), two-sided.
- **I1 (state × reaction; mechanism: when 0DTE options are rich, customers are net long 0DTE gamma, dealers are short and hedge with the move, so the opening move continues):** HAC regression Y = close(10:00 → 15:59) on F = open → close(09:59), R, and F×R. Predicted F×R > 0.

**Screens:** halves (2023-04..2024-06 / 2024-07..2025-12), years, and a trade version for I1 (follow F on high-R days, causal top tercile vs the prior 120 sessions, net 1.5 pt).

**Sealed:** none clean apart from S2 (2026 Jan-May, ~100 sessions); S3 predates VIX1D. Any candidate is VALIDATION PENDING / UNDERPOWERED.


## RESULT (2026-10-02, `scripts/vix1d_state_mnq.py`; 667 sessions 2023-04-25..2025-12-31)
- **M1 magnitude:** Spearman +0.262; HAC beyond VIX +0.115/SD (p < .0001); halves +0.29 / +0.24. Frozen as V1DM1, then **failed S2** (see `FREEZE_V1DM1_V23_40.md`).
- **D1 direction:** +0.064 (p .097), halves +0.06 / +0.06 -> NULL/weak.
- **I1 (opening move x R):** F x R +16.6 (one-sided p .035), halves +17.1 / +16.7. But the trade version (follow the first 30 minutes on high-R days) nets -0.7 (halves +17.9 / -13.4). The interaction is a magnitude effect, not a tradable direction -> EXPLORATORY, not selected.
- Holm .000 / .097 / .069.
