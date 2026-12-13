# CRITICAL CORRECTION — MNQ Hypothesis JJJ: Reported Performance Was Never Achievable by a Real Trading Account

**This supersedes every performance figure previously reported for JJJ in this session's own research
(the Phase 5 pre-registration/results, the Phase 9 assembly, the full trade-log CSVs, the consolidated
status doc, and the final report). Read this document first, before trusting any other JJJ document.**

## 1. The bug

JJJ's own signal (`-sign(dollar_change)`, no magnitude threshold) fires on **essentially every trading day**
— 995 of 1,243 dev-block days (80.0%), and confirmed directly: 95%+ of signal days are literally consecutive
or weekend-adjacent trading days. Every performance figure computed for JJJ throughout this session's own
research (correlation Gate 2, CPCV, DSR, the Phase 9 monthly/weekly/daily trade log, the final report) summed
`trade_return[i] = direction[i] × (close[i] − close[i-1])` **independently for every single qualifying day**.
This construction implicitly assumes a NEW 1-day position can be opened on every qualifying day regardless of
whether the PREVIOUS day's position is still open — i.e., it assumes overlapping, parallel positions are
achievable. **A real single-position futures account cannot do this**: it holds exactly one net position at a
time, and a new entry can only be taken once the prior one has actually closed.

## 2. The correction — a genuine sequential (single-position) backtest

Built and ran a corrected backtest matching **exactly** what the Pine Script itself already correctly
implements (`jjj_dollar_strength_mnq.pine` was never buggy on this point — its own `strategy.position_size
== 0` gate on new entries is the CORRECT behavior; the bug was entirely on the Python research side):
entry at a qualifying day's close, exit at the next day's close, and — critically — the *next* entry is only
evaluated once that position has actually closed (skipping ahead 2 rows, not 1, per trade).

| Metric | Original (pooled/parallel, used throughout this session) | **Corrected (sequential, single-position, matches the Pine Script)** |
|---|---|---|
| n trades (full 2020-2025) | 1,493 | **747 (exactly half)** |
| Total return | +66,744.25 pts | **−5,362.00 pts** |
| Win rate | 56.9% | 50.9% |
| Sharpe | +0.1999 | **−0.0320** |

**The true, achievable version of this strategy is net losing over the full 2020-2025 history.** This is not
a small correction — it reverses the sign of the headline result entirely.

## 3. This directly explains the owner's own TradingView discrepancy

The owner reported a net loss when running this exact Pine Script on TradingView (−$7,397.50, 47.6% win rate).
This session's prior investigation attributed that to a plausible-but-unconfirmed roll-adjustment data
difference. **That explanation is very likely unnecessary and probably wrong as the primary cause**: the Pine
Script was correctly implementing a genuine single-position strategy all along, and it was correctly showing
what the strategy actually does — the Python research figures were the ones that were wrong, not TradingView.
The residual gap between TradingView's own numbers (−$7,397.50) and this corrected Python sequential backtest
(−5,362 pts ≈ −$10,724 at 1 contract) is now a much smaller, more plausible-to-explain-by-ordinary-vendor-
differences gap than the original discrepancy (which was comparing a real losing result against a fictitious
+$91,540-equivalent winning one).

## 4. Why this was missed

Every hypothesis this session (H43-H47, FFF, GGG, HHH, III, JJJ, KKK) used the same "pooled" per-day return
computation as its PRIMARY validation construction (Gate 2's mean-edge check, correlation tests, CPCV,
DSR) — appropriate and correct for **testing whether a relationship exists** (the pooled figure is a valid,
unbiased estimator of the population mean daily edge, which is exactly what a correlation/significance test
needs). The bug is specific to treating that same pooled figure as **directly interpretable trading P&L** for
a real account, which silently breaks down whenever the signal's own qualifying-day density is high enough
for positions to overlap. The Phase 9 "strategy assembly" step (monthly/weekly/daily aggregate P&L, capital
estimate) is exactly where this distinction needed to be made explicit and was not.

## 5. Which other candidates this session are affected

Checked signal density directly for every daily-signal, correlation-based MNQ candidate tested this session:

| Candidate | Signal density (dev block) | Overlap risk | Own disposition |
|---|---|---|---|
| **JJJ** (dollar) | 80.0% of days | **Confirmed severe** | Was SUPPORTED — **now corrected to net negative, see above** |
| **KKK** (gold) | 99.9% of days | Confirmed severe (structurally identical to JJJ) | Already NOT SUPPORTED (wrong-signed) — unaffected in disposition, its own reported dev-block correlation/mean-edge figures carry the same pooled-vs-sequential caveat |
| **GGG** (real yield) | 83.4% of days | Confirmed severe (structurally identical to JJJ) | Already NOT SUPPORTED (validation shrinkage) — unaffected in disposition; a sequential re-check would very plausibly make its already-marginal validation result look weaker, not stronger, so the NOT SUPPORTED conclusion is not called into question |
| FFF (breakeven, thresholded) | 28.2% of days | Present but much less severe | Already NOT SUPPORTED (power near-miss) — lower-priority to re-check given both the lower overlap risk and the already-negative disposition |
| HHH (agreement filter) | 16.6% of days | Present but much less severe | Already NOT SUPPORTED (validation sample starved) — lowest overlap risk of the family |

**No re-verification changes any NOT SUPPORTED disposition to SUPPORTED** — the bug can only make a pooled
figure look BETTER than the achievable sequential reality (by allowing phantom overlapping wins), never worse,
so every already-closed NOT SUPPORTED candidate remains correctly closed. **JJJ is the only candidate whose
own headline disposition (SUPPORTED) is reversed by this correction.**

## 6. What must now be corrected

- `reports/MNQ_JJJ_DOLLAR_STRENGTH_FINAL_REPORT.md` — the whole document's own recommendation (previously
  "worth cautious paper-testing") is superseded; corrected below.
- `reports/MNQ_HYPOTHESIS_JJJ_CONSOLIDATED_STATUS.md` — every performance figure needs this correction linked
  prominently.
- `strategies/JJJ_dollar_strength_mnq/STRATEGY_DETAILS.md` — the entire performance section is stale;
  correcting in place with this document linked at the top.
- `strategies/JJJ_dollar_strength_mnq/jjj_dollar_strength_mnq.pine` — **the Pine Script's own trading logic
  requires NO code change** — it was already correctly implementing the sequential, single-position behavior.
  Only its header documentation (which cited the now-superseded pooled performance figures) needs correction.
- `config/project_config.yaml`'s `mnq_track:` trial-log summary for JJJ.
- RESEARCH_RULES.md's own v17.8 revision-log entry, which reported JJJ as the session's strongest finding — requires
  a new revision entry disclosing this correction, per this document's own standing synchronization
  discipline (0.11).

## 7. Honest disposition

**JJJ is closed as NOT achievable / effectively falsified as a real trading strategy**, despite its own
underlying statistical relationship (the correlation itself, as a population-level fact about co-movement
between the dollar index and MNQ) remaining real and well-evidenced by every test that measures the
relationship itself rather than a naively-summed trading P&L (the correlation coefficients, CPCV path
stability as a *correlation*-stability check, and the DSR-relevant Sharpe-of-the-pooled-series are all
still valid as descriptive statistics about the relationship — they were never wrong as measures of
"does dollar strength correlate with MNQ returns," only wrong when mis-read as "this is what a trading account
would have earned"). The mechanism itself (currency-translation pressure on multinational tech earnings) may
still be real; what is now clearly false is the claim that a simple daily-signal, 1-day-hold strategy trading
it nets a profit for a real, single-position account. Removed from active strategies/ consideration pending
this correction being fully propagated.

## 8. Variant budget

Diagnostic/correction work, not logged against the variant budget.
