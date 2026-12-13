# NDC2: independent-era confirmation on sealed S3 (pre-specified 2026-09-30, BEFORE running; one shot)

**Frozen rule (from RESEARCH_RULES.md v22.491, unchanged):**
- A prior RTH day that **closed below its prior close** AND had an **RTH range ≥ 1.2 × the causal 20-day mean RTH range** → **long** at the close of the 10:00 ET bar of the next session.
- Exit at that session's last RTH close. No stop. Cost 1.5 pt.

**Candidate status before this test:**
- MARGINAL (stronger end), frozen for out-of-sample.
- Same family as D2N (capitulation rebound).
- Its family computed on S2 (2026), so S2 is unusable; S3 was never touched by it.

**S3 data:** Dukascopy USATECHIDXUSD 1-min BID 2012-2019 (Nasdaq-100 CFD; broker quotes; weaker evidence, labelled). RTH activity verified (flat-minute share 0.09). Price only, so no volume dependency.

**Construction details (fixed now):**
- RTH = 09:30-15:59 ET bars; a session needs ≥ 380 RTH minutes.
- Range = RTH high − RTH low; the 20-day mean uses the 20 prior valid sessions.
- "Closed below its prior close" compares RTH closes.
- Entry = close of the 10:00 ET bar; exit = close of the 15:59 ET bar.
- Cost translated to bp: 1.5 pt / mean MNQ RTH open 2020-2025 = 0.942 bp (as for NFPR1).

**Pass:** one-sided t-test on net bp per trade, mean > 0, p < .05.

**Also reported:**
- year-by-year;
- baseline = the same 10:00→close long on all other days;
- the NDC2-minus-baseline Welch test;
- win rate.

**FAIL → NDC2 is downgraded to REJECTED** for the era question. It would remain only as a 2020s-era observation.

**S3 is recorded as USED for NDC2 regardless of the outcome.**


## RESULT (run once, 2026-09-30): FAIL → **REJECTED** (era question)
- 351 signals 2012-2019 (44/yr); net **−5.13 bp**, median +3.67, win 53%, one-sided p .84.
- By year: 2012 −4.8, 2013 +9.8, 2014 −4.5, 2015 −10.8, 2016 +1.6, 2017 +8.3, **2018 −40.5**, 2019 +17.5.
- Baseline other days +1.10 bp; NDC2 − baseline p .24.
- **Disclosed conflict:** the earlier daily S&P 500 1990-2026 proxy check (v22.492, open→close) was supportive in 1990-2007 and 2008-19. This intraday rule (10:00→close, NDX CFD) is the tradable one, and it fails. The conflict is noted, not used to rescue it.
