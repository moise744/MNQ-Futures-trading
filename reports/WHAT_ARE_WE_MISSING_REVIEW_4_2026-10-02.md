# "What are we missing?" review #4 (RESEARCH_RULES.md §30), 2026-10-02

**Screens since review #3 (v23.44-v23.71):**
- the CAA1 programme (exits, execution, anatomy, placebo, BTC replication, scaling, kill switch);
- §5.1 CPI nowcast;
- two-era discovery: FOMC whipsaw, cross-era survivor screen, Gao momentum, gamma × momentum, OPEX week, extreme-day last hour;
- the EDLH programme (diligence, two mechanism probes, window placebo, S&P replication, S2 sign check);
- the Monday-RTH era test.

## Scorecard
| Outcome | Items |
|---|---|
| Strong internal support | CAA1 placebo PASS (level-specific); CAA1 robustness grid PASS |
| Era/sealed failures | Monday-RTH (live strategy), CPIR1, HVMOM, VXO1, FOMC whipsaw (two-era); EDLH S2 sign check negative |
| Era-consistent but small | Prior-RTH reversal (+3 bp, PIT-correct, n.s.); EDLH (+5 bp in all 4 sub-periods, 15:00-specific, but fragile and negative on S2) |
| Published effects decayed | Gao intraday momentum (present 2012-15, gone after); OPEX week (reversed after 2019) |

## The ten questions (short)
1. **Unmeasured information:** sub-second reactions, option flow, true breadth, consensus. All need data the owner has chosen not to buy.
2. **Participants not observed:** HFT/market makers; 0DTE dealers.
3. **Unavailable historically:** pre-2020 futures volume, which blocks era tests for CAA1, D2N and H_S.
4. **Not PIT-reconstructed:** WALCL (FRED unreachable); 2025-26 insider data (owner email permission pending).
5. **Ignored horizons:** sub-minute only.
6. **Interactions:** extensively tried; all null except CAA1's level-specificity.
7. **States:** exhausted for free daily layers.
8. **Execution:** queue/fill reality for CAA1 limit orders (needs a demo).
9. **Past edges' information:** order flow, options, insider flow. Mostly unavailable now.
10. **Framework suppressing discovery?** No. The two-era protocol and the sealed sets are catching false positives (9 so far); nothing genuine has been blocked by them.

## Manufacturing check
Clean. One within-era tercile lookahead was caught and corrected (v23.61). Mechanism predictions were reported even when they failed (EDLH x2).

## Conclusion (A-E)
- **B/C.** Real effects exist, but are fast (C), era-specific, or small and fragile.
- **No D.**
- CAA1 remains the single best candidate (Level 1, VALIDATION PENDING).

## Decision
- The free-data search has reached strongly diminishing returns: about 70 screens this cycle, 0 confirmed.
- **The loop cadence is slowed to every 2 hours**, running only tests with a clearly stated new information source or a two-era design. No tests just to fill a wake.
- **Highest-value actions are with the owner:**
  1. a free broker demo account for the CAA1 forward test;
  2. SEC email permission for the 2025-26 insider data (TTTTTT).
