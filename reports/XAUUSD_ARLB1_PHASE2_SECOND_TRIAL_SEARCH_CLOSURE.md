# XAUUSD_ARLB1 Phase 2: Search for an Independent Second XAU/USD-OHLC Trial — Closed Without a Qualifying Candidate

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.104)
**Status:** Honest closure of a genuinely difficult sub-task, per the owner's own explicit Phase 2 instruction. `XAUUSD_ARLB1`'s own registered hypothesis (Trial #1, XAU-OHLC ledger) is entirely unmodified throughout.

## 1. The task

Per the owner's own explicit directive: "close the remaining DSR requirement by designing an appropriate independent second XAU trial, while keeping ARLB1's registered hypothesis unchanged." DSR (Deflated Sharpe Ratio) requires at least two trial Sharpe ratios on the same ledger to be statistically meaningful — with `XAUUSD_ARLB1` as the XAU-OHLC ledger's only trial (1/60 used), DSR is not yet computable in any meaningful sense.

## 2. Four candidates tried, none qualified

| # | Candidate | Result | Report |
|---|---|---|---|
| 1 | NFP release reaction fade | Clean NULL — sign flips, no significant cell, small n (2020-2024-only data coverage) | `XAUUSD_NFP_REACTION_FADE_EVIDENCE_GATHERING.md` |
| 2 | Cross-instrument streak-monotonic-body-reversal replication | Excellent gross statistical record (cleanest replication this program has produced) but DISQUALIFIED — confirmed to share `MNQ_SMBR1`'s own exact causal-executability flaw (retrospective final-bar look-ahead) | `XAUUSD_SMBR1_CAUSAL_EXECUTABILITY_CONFIRMATION.md` |
| 3 | Round-number ($25) barrier crossings | MARGINAL — one significant dev cell (15m) that does not replicate in validation | `XAUUSD_ROUND_NUMBER_BARRIER_EVIDENCE_GATHERING.md` |
| 4 | Weekend gap fill (Friday close -> Monday reopen) | MARGINAL — pooled validation significant but traces substantially to the two most recent years (2024-2025), the classic "pooled significance concentrates in a subset of years" pattern this program has repeatedly flagged as insufficiently corroborated | `XAUUSD_WEEKEND_GAP_FILL_EVIDENCE_GATHERING.md` |

Every candidate was verified genuinely causal BEFORE testing (a discipline adopted directly from the `MNQ_SMBR1` lesson), tested through the standard two-gate dev/validation split, and — where a suspicious asymmetry appeared (candidate #4) — immediately checked against a year-by-year replication per Part I §10's own standing requirement, before any conclusion was drawn.

## 3. Honest conclusion

**No genuinely independent, causally-executable, two-gate-passing XAU/USD directional candidate was found within this search.** This is disclosed as a real, valid research outcome, not a failure to search hard enough — per this project's own established standard (RESEARCH_RULES.md's own repeated precedent of reporting "we tried, it's genuinely hard" rather than forcing a weak candidate through the ledger). Registering any of the four candidates above merely to populate a second ledger entry would misrepresent their own evidentiary weight and would not serve DSR's own genuine statistical purpose (a meaningful null-Sharpe-distribution comparison requires a candidate that is itself credible, not merely present).

**DSR for `XAUUSD_ARLB1` remains a structurally open item.** This does not diminish `XAUUSD_ARLB1`'s own standing — its Stage 1 record (two-gate pass, 6/6-year replication, favorable/improving MAE-MFE, real-cost PSR, CPCV 28/28 signed with 13/28 individually significant, PBO 0.0000/70) remains the strongest evidentiary battery on either instrument's own ledger, DSR aside. A future genuinely fresh XAU/USD mechanism — surfaced through ordinary Discovery-phase work rather than manufactured for this specific purpose — remains the right path to eventually populate a second trial; forcing one now is not.

## 4. Consequence for the standing Phase 2/3/4 instruction sequence

Per the owner's own explicit ordering ("Do not return to broad discovery yet... Only once the underlying ARLB1 mechanism is confirmed robust should you investigate... scalp implementation"), this closes Phase 2 as far as it can honestly be closed, and work proceeds to Phase 3 (robustness under realistic execution degradation, realistic expectancy/drawdown/frequency/capacity — substantially already covered by the Phase 1 deployment-readiness audit, v22.103, organized here as its own explicit deliverable) and then Phase 4 (lower-timeframe/scalp translation).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — all four candidates were Discovery-phase screens, none registered.
