# PRE-REGISTRATION v23.82: FOMC minutes release (14:00 ET) -> rest of session, two-era discovery

Written 2026-10-02 BEFORE joining dates to prices. Novelty: minutes releases were never tested on MNQ; only the XAU H49 pre-registration stated this mechanism. Dates: 112 actual "Minutes (Released ...)" dates 2012-2025 scraped from federalreserve.gov (historical pages + current calendar); `data/fomc_minutes/minutes_release_dates.csv`. Release time 14:00 ET.

**Mechanism (theory-guided):** the minutes describe a decision already known 3 weeks earlier, so the immediate reaction is mostly noise/over-reaction and should fade.

**Definitions.** K = close 14:04 / close 13:59 - 1 (the 5-minute knee-jerk, bp). Rest = close 15:59 / close 14:04 - 1.
- **M1 (primary, predicted):** fade = -sign(K) x Rest - cost > 0 (cost 1.5 MNQ pt; 0.942 bp on the CFD).
- **M2:** rho(K, Rest) < 0.
- **Placebo:** the same construction on all other Wednesdays at 14:00; the minutes days must differ from it.

**Data.** S3 2012-19 Dukascopy USATECH CFD (broker quotes) and MNQ 2020-25. 2026 not loaded. S3 spent for this family.
**Pass (two-era):** M1 net > 0 in all four sub-periods (2012-15, 2016-19, 2020-22, 2023-25) and pooled one-sided p < .05 (Holm over M1, M2), and M1 beats the placebo.
**Power caveat:** about 28 events per sub-period, so this is low power. A PASS would be UNDERPOWERED/PROMISING at most.
