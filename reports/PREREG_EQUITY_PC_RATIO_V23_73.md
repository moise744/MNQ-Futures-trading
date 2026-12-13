# CBOE equity put/call ratio -> next Nasdaq-100 session (pre-registered 2026-10-02, before computing)

**New information (layer E/I):**
- CBOE equity P/C daily history 2006-11 to 2019-10 (`data/cboe/equitypc.csv`, cdn.cboe.com; previously BLOCKED, now reachable).
- First-known after the close of day d, so used for session d+1.
- No coverage after 2019-10, so this is a ONE-era discovery on S3 (Dukascopy USATECH CFD 2012-19). S3 is spent for this family. Any candidate needs S1 (CBOE still publishes daily P/C, so a forward test is possible).

**Hypotheses (two-sided, named):** contrarian (high P/C = fear → next session up) vs informed-flow (high P/C → down).

**State:** z = (P/C − its prior 20-day mean) / prior 20-day std (causal).

**Outcomes:** next-session RTH open → close (bp); overnight close → open (bp).

**Bar:**
- Spearman of the same sign in BOTH 2012-15 and 2016-19;
- pooled p < .05;
- a trade (sign by the declared contrarian direction) net of 0.942 bp > 0 in both sub-periods.


## RESULT (2026-10-02, `scripts/equity_pc_ratio_s3.py`): NULL
- P/C z -> next RTH: rho -0.001 (p .98); sub-periods -0.003 / +0.002.
- -> overnight: +0.031 (p .17).
- Contrarian trade: -2.18 bp (-3.5 / -0.8).
- No information in the daily equity P/C for the next Nasdaq session in 2012-19.
- The earlier CBOE data blocker is resolved (the cdn.cboe.com /resources path works) and has been recorded.
