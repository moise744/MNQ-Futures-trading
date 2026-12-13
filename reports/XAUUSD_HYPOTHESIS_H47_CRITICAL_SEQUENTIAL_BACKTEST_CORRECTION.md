# CRITICAL CORRECTION — XAU/USD Hypothesis H47: Cost-Clearance Claim Does Not Survive a Genuine Single-Position Backtest

**This supersedes the cost-clearance figures reported throughout H47's own research (Phase 5 Gate 2, the Phase
9 assembly, the consolidated status, and the final report). Prompted directly by the discovery of the
identical bug on the MNQ track's own Hypothesis JJJ (`reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_SEQUENTIAL_
BACKTEST_CORRECTION.md`) — checked here as a research-integrity follow-through on an already-shipped
`strategies/` entry, not new XAU/USD hypothesis hunting.**

## 1. The bug, and why H47 is affected less severely than JJJ but still materially

H47's own signal (`|breakeven_change| ≥ 0.0300`) is considerably sparser than JJJ's (33.1% of days on the
validation block, vs. JJJ's ~80%) — but still frequent enough that a real, material fraction of consecutive
qualifying days exist (31.0% of H47's own signal days fall on the literal next trading day from the prior
signal). Every performance figure reported for H47 (Gate 2's mean edge, the cost-clearance ratio, the Phase 9
monthly/weekly assembly, CPCV) summed each qualifying day's 1-day return **independently** — the same
construction that assumes overlapping positions, impossible for a real single-position account.

## 2. The correction

Built the same genuinely sequential (single-position) backtest used to correct JJJ, applied to both scopes
H47's own research reported figures for:

| Scope | Metric | Original (pooled) | **Corrected (sequential)** |
|---|---|---|---|
| Validation block (2019-2022) | n | 345 | 255 |
| | Mean edge | +3.4693 | **+0.6002** |
| | Total return | +1,196.91 pts | +153.06 pts |
| | Sharpe | +0.1886 | +0.0376 |
| Full assembled series (2008-2022) | n | 1,159 | 851 |
| | Total return | +2,817.07 pts | +441.12 pts |
| | Win rate | 55.0% | 51.5% |
| | Sharpe | +0.1439 | +0.0333 |

**Unlike JJJ, H47 does NOT reverse sign** — the corrected sequential figures remain positive in every scope
checked. But the magnitude collapses by 80-87% across the board.

## 3. Cost-clearance no longer holds

H47's own headline claim (`XAUUSD_PHASE5_HYPOTHESIS_H47_RESULTS.md`, `XAUUSD_H47_BREAKEVEN_INFLATION_FINAL_
REPORT.md` §3) was "clears cost by 1.86x" (mean edge 3.4693 vs. the subset-specific worst-case cost 1.8629).
**The corrected, achievable mean edge (+0.6002 validation-block, +0.5184 full-series) is well BELOW this cost
figure in both scopes** — meaning a real, single-position account trading this exact design would NOT clear
realistic transaction costs. The gross statistical relationship (the correlation itself) remains real; the
"economically tradable, Category B/near-C" cost-clearance claim does not survive correction.

## 4. What this means for H47's overall status

H47 already carried real, disclosed caveats (moderate full-sample DSR, equivocal stop-design PBO, a data-
timing/causality caveat). This correction adds a materially more serious one: **the strategy as specified does
not clear costs once correctly computed as an achievable single-position account.** This downgrades H47 from
"strongest, most rigorously cross-checked XAU/USD candidate, Category B falling just short of C" to
"a real, statistically genuine correlation (confirmed independently on validation data, CPCV-stable) that does
NOT currently translate into a cost-viable trading strategy at the tested threshold/hold combination." The
underlying mechanism (breakeven-inflation effect on gold) is not falsified — only the specific claim that
trading it via this exact daily-signal, 1-day-hold, no-magnitude-adjustment design clears costs.

## 5. What must now be corrected

- `reports/XAUUSD_H47_BREAKEVEN_INFLATION_FINAL_REPORT.md` — §3's cost-clearance row and §6 recommendation.
- `reports/XAUUSD_BREAKEVEN_INFLATION_CONSOLIDATED_STATUS.md` — every cost-clearance claim.
- `strategies/H47_breakeven_inflation_gold/STRATEGY_DETAILS.md` and its own Pine Script header/on-chart label.
- `strategies/README.md`'s H47 entry.
- `config/project_config.yaml`'s `xauusd_track:` trial-log summary for H47.
- RESEARCH_RULES.md gains no new revision-log entry for the XAU/USD track specifically (the general lesson was already
  recorded framework-wide in v17.9) but the MNQ-side v17.9 entry should be understood to apply here too, per
  its own explicit "applies to both tracks" statement.

## 6. Variant budget

Diagnostic/correction work, not logged against either track's variant budget. This check is scoped narrowly
to verifying and correcting an already-shipped `strategies/` entry for the same bug class just found on MNQ —
it is not new XAU/USD hypothesis research and does not represent a resumption of XAU/USD hunting.
