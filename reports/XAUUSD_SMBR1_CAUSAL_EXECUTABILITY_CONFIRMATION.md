# XAU/USD Streak-Reversal Replication — The Same Causal-Executability Issue Confirmed

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.104)
**Status:** A confirmatory diagnostic, part of the search for an independent second XAU/USD-OHLC trial. Not logged as a formal trial — the finding here disqualifies this candidate from that role, not qualifies it.

## 1. What was tested

The cross-instrument replication of MNQ's own streak monotonic-body reversal (v22.78, the cleanest year-by-year replication this program has ever produced — 6 of 6 individual years, every one at p=0.0000) was considered as a candidate for `XAUUSD_ARLB1`'s own DSR-building second trial. Before registering it, the same causal-executability check that found `MNQ_SMBR1` (the MNQ version) not live-tradeable (RESEARCH_RULES.md v22.100) was applied to this XAU/USD version — since it shares the identical event-selection logic (a streak's own retrospective final bar).

## 2. Result

The identical causal reformulation (same registered event population, entered one bar later) collapses to a clean null on XAU/USD too:

| Block | n | mean | p |
|---|---|---|---|
| Dev | 10,262 | +0.000006 | 0.6927 |
| Val | 10,129 | −0.000008 | 0.5920 |

**Confirmed: this is a structural property of the "streak's own retrospective final bar" construction itself, not an artifact specific to MNQ's own data.** The mechanism cannot be causally executed on either instrument.

## 3. Consequence

**This candidate is NOT registered as the second XAU/USD-OHLC trial.** Registering a mechanism with an already-known, fatal live-executability flaw — even one with an exceptionally clean retrospective statistical record — would not serve the genuine purpose of building a meaningful DSR comparison population, and would misrepresent the candidate's own practical value if not caveated this prominently. A different, genuinely causal candidate is sought instead (see the companion round-number screen).

**A genuinely valuable side-finding**: this cross-instrument confirmation strengthens the original `MNQ_SMBR1` finding considerably — the retrospective-final-bar look-ahead is now confirmed on two independent instruments and datasets, ruling out the possibility that it was somehow specific to MNQ's own price dynamics or data vendor.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — a diagnostic finding, not a hypothesis test.
