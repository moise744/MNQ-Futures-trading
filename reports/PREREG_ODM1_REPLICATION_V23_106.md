# PREREG v23.106: Does ODM1 (opening first-5-minute momentum) replicate on other instruments?

**Written 2026-10-11, before running.**

**Mechanism under test (v23.105):** an ordinary-day opening order-flow imbalance at the US cash-equity open keeps being worked through the session. If true, the same rule should work on other US-equity instruments that open at 09:30.

## Instruments (Dukascopy 1-minute bid CFDs, broker quotes, labelled as such)
| Instrument | Discovery period | One-shot fresh check |
|---|---|---|
| USA500IDXUSD (S&P 500) | 2020-2025 | **2026 Jan-May**, never used for any ODM-family computation |
| AAPLUSUSD, MSFTUSUSD, NVDAUSUSD (single stocks) | 2020-2025 | — |

## Rule (ODM1 unchanged)
- M = 09:34 close ÷ 09:30 open − 1.
- \|M\| in the causal top tercile (prior 250 sessions) → follow.
- Enter at the 09:35 open; exit at the 15:59 close.

## Costs (bp per round trip, conservative CFD spreads)
- S&P 500 CFD: 1.0 bp;
- single stocks: 3.0 bp.

## Pass criteria (each instrument, discovery)
- net > 0 in both halves (2020-22, 2023-25);
- beats the 95th percentile of 1,000 random-direction placebos.

The S&P 500 is the main replication. The stocks are supporting evidence: at least 2 of 3 passing counts as a mechanism-consistent result.

## Fresh check (one shot)
S&P 500 CFD 2026 Jan-May, same rule, causal cut-offs warmed up on 2025. **Pass:** net > 0.

## Also reported
Daily P&L correlation between the S&P replication and MNQ ODM1 (2020-25). A high correlation means "the same effect seen twice", not two independent edges.

**No rescue:** nothing is changed after results.
