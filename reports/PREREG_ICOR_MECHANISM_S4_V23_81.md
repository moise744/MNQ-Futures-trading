# PRE-REGISTRATION v23.81: ICOR mechanism check on an untouched era (2007-2011), one shot

Written 2026-10-02 BEFORE joining COR3M to any 2006-2011 return. Nothing from 2005-2011 has been computed in this project's ICOR work. Data: FRED NASDAQ100 daily close (price index; 1,763 valid closes 2005-2011, 0 zero-change days) and CBOE COR3M (pre-launch values probably back-calculated: disclosed, same caveat as v23.80).

**What it tests.** The PHENOMENON behind ICOR1 (high implied correlation -> higher next-day Nasdaq-100 return), not ICOR1's exact rule. The outcome is close-to-close, because no open prices are available for this era from an allowed source (Stooq is behind a bot wall; Dukascopy starts in 2012; Yahoo is forbidden). Close-to-close includes the overnight part, which was mixed in 2012-25 (C3 failed in 2020-22). So a PASS supports the mechanism and a FAIL weakens it, but neither confirms or rejects the RTH rule.

**State.** z exactly as frozen in `reports/FREEZE_ICOR1_V23_80.md` (COR3M close d-1 vs the prior 250 closes). Outcome: NDX close d-1 -> close d. Sample: every session with a valid z, 2007-01..2011-12.

**Test (one shot).** M1: Spearman rho(z, next close-to-close) > 0, one-sided alpha .05. Secondary (descriptive): top-tercile (causal) mean minus bottom-tercile mean; by year.

**Power.** Expected rho about +0.045, n about 1,250: about 50% power (low; disclosed). This era cannot grow, so it is spent now. A FAIL lowers ICOR1's prior; a PASS adds an independent mechanism replication (it still does not confirm the RTH rule).
