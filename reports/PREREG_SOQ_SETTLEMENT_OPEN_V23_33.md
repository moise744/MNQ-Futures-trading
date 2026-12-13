# Settlement-at-the-open (SOQ) days → MNQ opening reversal (pre-registered 2026-10-01, before computing)

**Why (layer J scheduled flows; new: 0 prior reports. v22.511 tested only the monthly-OPEX afternoon pin).**
- On two scheduled days the settlement value is set by the **opening prints**:
  - (a) the **3rd Friday** of each month: AM-settled SPX/NDX options (and, quarterly, index futures) settle on the Special Opening Quotation;
  - (b) **VIX expiration Wednesday**: VIX derivatives settle on SPX option prices at the open. Griffin & Shams (2018) document settlement-driven distortion.
- Settlement-motivated orders are price-insensitive at 09:30, so they plausibly push prices temporarily. **The prediction is that the first-minutes move REVERSES afterwards more than on ordinary days.**
- The losers: settlement-driven order flow.

**Events (PIT: both calendars are fixed in advance).**
- 3rd Friday of each month (a holiday moves it to the Thursday).
- VIX expiration = the Wednesday 30 days before the next month's 3rd-Friday SPX expiry (if that Friday is a holiday: the Wednesday 30 days before the preceding business day). Computed by rule, with spot checks against the known 2023 dates (Jan 18, Feb 15, Mar 22, Apr 19, May 17, Jun 21, Jul 19, Aug 16, Sep 20, Oct 18, Nov 15, Dec 20).

**Variables (MNQ RTH cache, 2020-2025 only).**
- F = open(09:30) → close(09:34), the first-5-minutes move.
- Y1 = close(09:34) → close(10:30).
- Y2 = close(09:34) → close(15:59).

**Tests (family of 4, Holm; HAC OLS over all sessions).**
- Y ~ F + F×EVENT + EVENT, for EVENT ∈ {3rd Friday, VIX Wednesday} × Y ∈ {Y1, Y2}.
- Predicted F×EVENT < 0, one-sided.

**Screens:** halves (2020-22 / 2023-25); trade version (fade F on event days at 09:35, exit 10:30, net 1.5 pt) with years.

**Sealed:** S3 (Dukascopy USATECH CFD 2012-2019, RTH; about 96 events per type) is reserved for a one-shot confirmation if selected (power checked first).


## RESULT (2026-10-01, `scripts/soq_settlement_open.py`; VIX 2023 dates by rule MATCH the known calendar)
- 1,490 sessions; 72 third Fridays, 70 VIX Wednesdays.
- **3rd Friday:** F x event -8.7/SD (Y1, p .17), -5.3 (Y2, p .39); halves flip (-22 / +3; -37 / +24) -> NULL.
- **VIX Wednesday:** F x event **+24.7/SD (Y1), +21.7 (Y2): the OPPOSITE of the predicted reversal**; one-sided p .96 / .79 -> prediction REJECTED.
- Holm .69 / 1 / 1 / 1.
- Post-hoc: on VIX Wednesdays the first-5-minute move CONTINUES (fading it lost -21.8 pt, p .022, both halves). Screened and frozen as VXO1 (`reports/FREEZE_VXO1_V23_33.md`), then **REJECTED on S3** (see that file).
