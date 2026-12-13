# FOMC-cycle "even weeks" → MNQ (pre-registered 2026-10-01, before computing)

**Source of the hypothesis (literature; theory-guided, not an anomaly).**
- Cieslak, Morse & Vissing-Jorgensen (2019, *Journal of Finance*), "Stock Returns over the FOMC Cycle".
- The US equity premium is earned in **even weeks** of the FOMC cycle (weeks 0, 2, 4, 6 after a meeting). The mechanism is Fed information flow (board meetings and communication in the even weeks).
- **Staleness flag (§4.12):** published and well known, so it is presumed priced until shown otherwise.
- Their sample ends in 2016. Our 2020-2025 MNQ sample is out of sample relative to the paper.

**Definition (fixed now).**
- FOMC statement dates: `data/external_macro/fomc_meeting_dates.csv` (scheduled and known in advance, so PIT).
- Day 0 = statement day; cycle day = MNQ RTH sessions since the most recent statement (≤ 0 offsets handled as below).
- **Week k = sessions [5k−1, 5k+3]**: week 0 is days −1..+3, week 1 is days 4..8, week 2 is days 9..13, and so on, k = 0..7. Day −1 (the session before the statement) belongs to week 0 of the NEXT meeting.
- Even = k ∈ {0, 2, 4, 6}; odd = k ∈ {1, 3, 5, 7}. Days beyond week 7 are dropped.

**Outcomes (MNQ 2020-2025 RTH cache only).**
- Primary (the intraday objective): RTH open → close in points, net of 1.5 pt as a long trade.
- Secondary (the paper's measure): RTH close → close.

**Tests (family of 3, Holm).**
- **C1:** mean RTH return, even − odd, one-sided > 0.
- **C2:** the same, excluding week 0, to separate it from the known pre-FOMC drift.
- **C3:** close → close, even − odd, one-sided > 0.

**Screens:** halves (2020-22 / 2023-25); years.

**Sealed confirmation route** (if selected): S3 (Dukascopy USATECH CFD 2012-2019, RTH).
- Expect about 1,000 even and 1,000 odd sessions; the power check is done before spending.
- Label: 2012-2016 lies inside the paper's own sample, 2017-19 after it. The split will be reported.


## RESULT (2026-10-01, `scripts/fomc_cycle_mnq.py`; boundary check on the 2023-03-22 meeting passed): NULL
- 1,455 sessions 2020-2025 (783 even-week, 672 odd-week).
- Week means (RTH pts, k=0..7): +1.1, +3.1, +17.0, +3.3, -7.9, -8.4, +1.0, +36.2. No even/odd structure.
- **C1** RTH even-odd: +2.3 pt (p .41); halves -0.8 / +5.2; years flip (2020 -17.9 ... 2025 +15.6).
- **C2** excluding week 0: +3.2 (p .38).
- **C3** close-close even-odd: **-4.4 (wrong sign)**, halves +11.0 / -19.4.
- Holm 1.0 for all three. Long RTH on even-week days: +1.7 pt net (p .79) vs +0.6 on all days.
- Reading: the published FOMC-cycle premium (Cieslak/Morse/Vissing-Jorgensen 2019) is absent in MNQ 2020-2025, consistent with the staleness gate. NULL; S3 not spent.
