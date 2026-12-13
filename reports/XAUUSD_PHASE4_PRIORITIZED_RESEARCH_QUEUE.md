# XAU/USD Phase 4 — Mechanism-Timeframe Compatibility Triage and Prioritized Research Queue

**Track:** XAU/USD. **Phase:** 4 of 12 (RESEARCH_RULES.md §4, 0.16). **Status:** Discovery only (0.20) — this phase ranks and triages Phase 1's candidates; it does not pre-register or test any of them. No profitability claim is made anywhere in this report.

## 1. Mechanism-timeframe compatibility check (0.16), applied to all 17 Phase 1 candidates

Required before any hypothesis is accepted for Phase 5. Verdict is **compatible** (stated timeframe plausibly matches the mechanism's own causal story and the multi-layer model), **compatible with caveat** (matches, but a specific risk is flagged), or **needs a data prerequisite first** (compatible in principle, but blocked on an acquisition step).

| # | Candidate | Stated timeframe | Multi-layer model layer | Verdict |
|---|---|---|---|---|
| 12 | Spread-as-liquidity-signal | Minutes–hours | Liquidity | Compatible |
| 10 | Session/time-of-day effects | Minutes–hours | Session dynamics | Compatible |
| 13 | Multi-week/month momentum | Weeks–months | Institutional positioning / trend | Compatible |
| 14 | Intraday mean-reversion after large moves | Minutes | Liquidity / order flow | Compatible |
| 9 | Gold vs. nominal yield curve | Days–months | Macroeconomic | Compatible |
| 1 | Real-yield sensitivity | Days–months | Macroeconomic | Compatible |
| 7 | Gold/silver ratio mean-reversion | Weeks–months | Institutional positioning / cross-market | Compatible with caveat — genuine multi-year non-reverting regime risk already flagged in Phase 1; timeframe itself is plausible, but the *reversion actually completing within a tradeable horizon* is the open question, not the timeframe classification |
| 2 | USD/DXY inverse relationship | Intraday–multi-day | Macroeconomic / execution | Compatible |
| 17 | Month/quarter-end rebalancing | Days, calendar-anchored | Institutional execution | Compatible |
| 11 | Day-of-week effects | Days | Session dynamics | Compatible with caveat — timeframe is fine; RESEARCH_RULES.md 0.7's staleness gate applies at full strength (a famous effect category), and the MNQ-track OpEx-confound lesson must be actively checked, not just cited |
| 3 | FOMC/scheduled-event drift | Hours around event | Macroeconomic | Compatible — needs an events-calendar module built first (data prerequisite, not a timeframe problem) |
| 16 | Seasonal demand patterns | Weeks–months, calendar-anchored | Macroeconomic / behavioral | Compatible with caveat — same staleness concern as #11, sharper (a widely-publicized folklore-adjacent claim), plus the methodology-availability/regime-stability risk already named in Phase 1 (financialized demand's growing share over the 23-year sample) |
| 15 | Pre/post-event vol-regime pattern | Hours around event | Macroeconomic | Compatible — depends on #3's calendar existing first |
| 6 | ETF flow (GLD/IAU) | Daily–multi-day | Institutional positioning | Needs a data prerequisite (daily holdings, not owned) — timeframe itself is compatible |
| 4 | Safe-haven/risk-off co-movement | Hours–days | Macroeconomic / institutional positioning | Compatible with caveat — explicitly regime-dependent, not a constant relationship (2008's initial liquidity-driven gold selloff is the standing counterexample); needs a risk/vol proxy (not owned) |
| 8 | Gold vs. miner equities | Days–weeks | Institutional positioning / cross-market | Needs a data prerequisite (equity data, not owned) |
| 5 | Central-bank official-sector demand | Quarterly/structural | Macroeconomic | Compatible as a *regime descriptor*, but per Phase 1's own note, this candidate does not cleanly satisfy 0.6's "name the loser" bar as a standalone, trade-triggering hypothesis — flagged here again rather than silently dropped |

**No candidate was rejected outright at this check** — every one of Phase 1's 17 has at least a plausible timeframe match; the differentiation that matters for sequencing is data readiness, loser-story strength, and staleness risk, not a timeframe mismatch.

## 2. Prioritized queue (RESEARCH_RULES.md 0.7 — selectivity is the actual comparative advantage)

Not a tier list — an explicit sequence, so the highest-expected-information-value work happens first rather than everything being pursued in parallel. Ranking criteria, applied in this order: (1) already-owned data — nothing blocks starting; (2) how directly a clean, specific loser can be named (0.6); (3) genuine novelty relative to what the MNQ track could ever test (spread data, the 23-year regime history); (4) staleness-gate caution — a well-known folklore claim is ranked *behind* an equally data-ready but less-publicized one, not excluded, per 0.7's "treat with suspicion, not dismissal."

1. **#12 Spread-as-liquidity-signal** — data-ready, clear loser, and structurally impossible to have tested on the MNQ corpus (no bid/ask there at all). Highest information value for the least cost.
2. **#10 Session/time-of-day effects** — data-ready, clear loser, now testable with real spread-based costs rather than an assumed constant.
3. **#13 Multi-week/multi-month momentum** — data-ready, and the single candidate that most directly exploits this track's real structural advantage over MNQ (23 years vs. 6, multiple full secular regimes).
4. **#14 Intraday mean-reversion after large moves** — data-ready, genuinely conditionable on real spread data for the first time.
5. **#9 Gold vs. nominal yield curve** — cheap external data (FRED), a proven acquisition path from the MNQ track's own credit-proxy work, and explicitly a *fresh* question (MNQ's own version was inconclusive, not falsified — §1 of the Phase 1 report already states this must not be treated as inherited evidence either way).
6. **#1 Real-yield sensitivity** — cheap external data (FRED), one of the best-evidenced macro mechanisms for gold in the general literature, still needs its own XAU/USD-specific test.
7. **#7 Gold/silver ratio mean-reversion** — cheap to acquire (same downloader already supports XAGUSD), but ranked behind 1–6 specifically because of its flagged multi-year non-reversion regime risk — worth testing, with a pre-registered horizon that respects that risk rather than assuming reversion is fast.
8. **#2 USD proxy relationship** — cheap to acquire (EURUSD, same downloader), reasonable mechanism, ranked here mainly for lower expected effect size at short horizons relative to 1–7.
9. **#17 Month/quarter-end rebalancing** — data-ready, decent institutional-flow story, moderate staleness caution.
10. **#11 Day-of-week effects** — data-ready but the staleness gate applies at full strength; still worth running (cheap), expectations calibrated low, with the OpEx-confound check built into the pre-registration itself.
11. **#3 FOMC/scheduled-event drift** — needs a small calendar-building step first (free data, light engineering), otherwise straightforward.
12. **#16 Seasonal demand patterns** — data-ready but the weakest combination of loser-story strength and staleness risk among the data-ready candidates; still legitimate to test, ranked last among Tier-1 candidates for that reason, not excluded.
13. **#15 Pre/post-event vol-regime pattern** — blocked behind #3's calendar prerequisite.
14. **#6 ETF flow (GLD/IAU)** — needs new external data; open causal-direction question adds genuine research cost.
15. **#4 Safe-haven/risk-off co-movement** — needs new external data (risk/vol proxy) and requires careful, explicitly regime-conditional framing before it can even be pre-registered honestly.
16. **#8 Gold vs. miner equities** — needs new external data, lower expected priority.
17. **#5 Central-bank official-sector demand** — weakest "name the loser" fit of all 17; best future use is as a regime-conditioning input to another hypothesis, not a standalone Phase 5 test — kept open, not dropped, per 0.21 (deprioritized, not declared impossible).

## 3. Recommendation

Per 0.7's selectivity principle and the declared 50-trial variant budget (0.8, 0.19), pursue this queue **one candidate at a time**, each individually pre-registered (0.7, Phase 5) with its own frozen mechanism, rules, and decision criteria before any result is seen — exactly the MNQ track's own discipline, not a batch of simultaneous tests. **Candidate #12 (spread-as-liquidity-signal) is the recommended first Phase 5 pre-registration**: fully data-ready, the clearest loser story, zero acquisition cost, and the one candidate that most directly uses information this track has that the MNQ track structurally never could.

## 4. What this report is not

No hypothesis is pre-registered here (that is Phase 5's own gate, 0.7), no data beyond what Phase 1–3 already touched was fetched, and nothing in this ranking is itself evidence about whether any candidate will survive testing — it is a resource-allocation judgement (§6, claim-type 3), not a result.
