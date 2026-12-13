# "What are we missing?" review #5 (RESEARCH_RULES.md §30), 2026-10-02 evening

**Milestones since review #4 (v23.72):**
- the ICOR1 lead (v23.80) and its independent-era failure (v23.81);
- breadth data flowing again (v23.79 mega-cap run; full panel downloading).

**Screens (v23.73-v23.82):**
- CBOE put/call (S3);
- WALCL liquidity rerun;
- intraday periodicity (two-era);
- mega-cap breadth B1-B3;
- implied correlation C1-C3 (two-era) plus its 2007-11 check;
- FOMC minutes (two-era).

## Scorecard
| Outcome | Items |
|---|---|
| Two-era pass, then failed an untouched era | ICOR1 (rho +0.045 2012-25; +0.039 n.s. 2007-11; tercile rule earned nothing) -> MARGINAL |
| NULL | Put/call, net liquidity (complete measure), periodicity, mega-cap breadth, FOMC minutes |
| Pending data | 31-stock breadth panel (about 4 days to the >= 20-stock bar) |

## The ten questions (short)
1. **Unmeasured information:** true breadth is now in progress, free. Option flow, consensus and sub-second data are still not owned (no-purchase rule).
2. **Participants not observed:** market makers and 0DTE dealers (needs intraday options data).
3. **Historically unavailable:**
   - pre-2020 futures volume (blocks era tests for CAA1 and D2N);
   - pre-2012 intraday index prices (ICOR1 could only be checked close-to-close).
4. **Not PIT-reconstructed:** 2025-26 insider data (owner email permission pending). WALCL is now resolved.
5. **Ignored horizons:**
   - sub-minute (not owned);
   - daily-to-weekly states are well covered.
6. **Interactions:** ICOR x intraday momentum tested (C2, null). Breadth x volatility is waiting for the full panel.
7. **States:** options-implied states (VIX, VVIX, VIX1D, SKEW, COR3M) are now all tested; only COR3M showed anything, and it did not hold up.
8. **Execution:** CAA1 limit-order queue reality needs a demo.
9. **Past edges' information:** order flow, options, insider flow. Unchanged.
10. **Framework suppressing discovery?** No. The extra 2007-11 check was decisive for ICOR1. The low power (about 50%) is disclosed; the rule was not relaxed because of it.

## Manufacturing check
Clean:
- the deviation (10-stock panel instead of >= 20) was written down before computing;
- ICOR1's diligence was declared as post-pass and reported as such;
- the S2 seal was kept on ICOR1 rather than spent at about 5% power.

## Conclusion
- **B/C, no D.** CAA1 is still the best candidate (Level 1, VALIDATION PENDING).
- The only remaining free high-value information is the full breadth panel. Each wake re-launches its download.
- **New tests stay limited to clearly new information or a two-era design.** Owner actions unchanged (demo account; SEC email permission).
