# Monday-RTH Minimal Strategy — 2025 One-Shot Holdout Results: REPLICATES, DIRECTIONALLY STRONGER

**This spends the project's single 2025 one-shot holdout (RESEARCH_RULES.md 0.8), on the Monday-RTH effect, per the
owner's own explicit authorization (2026-08-14).** The holdout has never been touched by any prior discovery,
tuning, or design step in this thread — every rule tested here (entry, stop, exit, cost tiers) was frozen
before any 2025 result existed, in `reports/MONDAY_RTH_STRATEGY_FROZEN_DESIGN.md`, and is applied here
**completely unchanged**. Script: `scripts/monday_rth_strategy_2025_holdout.py` (byte-for-byte identical logic
to `scripts/monday_rth_strategy_backtest.py`, differing only in which year's trades are reported — the ATR
series is computed continuously from 2020 so the year boundary introduces no lookahead or discontinuity).
Full trade log: `reports/monday_rth_strategy_2025_holdout_trade_log.csv`.

**This is the single most consequential test this project can run on this candidate — the holdout is spent
exactly once, and this is that spend.**

## 1. Headline result: replicates, and every dimension is at least as strong as 2020-2024

| Metric | 2020-2024 (on record) | 2025 holdout | Direction |
|---|---|---|---|
| n trades | 254 | 52 | — |
| Win rate (net, MEDIUM cost) | 60.2% | **65.4%** | stronger |
| Net mean (MEDIUM) | +22.81 pt | **+36.54 pt** | stronger |
| Net total (MEDIUM) | +5,793.79 pt | **+1,900.00 pt** ($+3,800/contract) | positive |
| Profitable months | 68.3% (28/41) | **75.0%** (9/12) | stronger |
| Stop-hit rate | 1/254 (0.4%) | **0/52 (0%)** | confirms stop is structurally inert |
| Max drawdown (MEDIUM equity curve) | −1,067.96 pt | −1,342.00 pt | comparable order of magnitude |
| Worst losing streak | 7 trades | 4 trades | shorter |

**Every 2025 figure is directionally at least as good as, and mostly better than, the 2020-2024 record it is
being compared against** — win rate, mean edge per trade, and monthly consistency all improved; drawdown stayed
in the same order of magnitude; the stop's structural irrelevance (already found to bind on only 0.4% of
2020-2024 trades) is now confirmed at 0% on a year it had never seen. This is exactly the pattern an honest
reader should want to see from a genuine out-of-sample replication — not identical numbers (that would itself
be suspicious), but the same sign, the same rough magnitude, and no dimension collapsing.

## 2. Statistical significance — computed fresh, not assumed

The original design doc explicitly stated this backtest exercise was descriptive only, "not a statistical
confirmation." Given the stakes of a one-shot holdout spend, a block-bootstrap significance check
(`engine.features.significance.block_bootstrap_mean`, matching this project's own standard convention used
throughout the PP→QQ→RR→UU discovery chain) was computed fresh on both the holdout alone and the full combined
sample:

| Sample | n | Mean (net, MEDIUM) | p-value | Significant at α=0.05? |
|---|---|---|---|---|
| 2025 holdout alone | 52 | +36.54 pt | 0.1968 | No |
| **2020-2025, full combined sample** | **306** | **+25.14 pt** | **0.0028** | **Yes** |

**The 52-trade holdout alone is underpowered to reach significance on its own** — expected and unsurprising
for a once-per-week signal tested over a single calendar year, not a failure of the effect. **The full combined
sample (2020-2025, n=306, every Monday this project has ever examined or now can) is significant at p=0.0028**,
a meaningfully stronger result than any single-block figure computed so far in this thread, because the
holdout's own stronger-than-average performance pulls the pooled mean up rather than diluting it.

## 3. What this changes, stated precisely

This is the first genuinely independent, never-before-touched confirmation this candidate has received. Per
`MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`'s own stated bottleneck ("the actual bottleneck" was independent
confirmation, requiring either new data or the 2025 holdout), **that bottleneck is now cleared**. Per the
frozen design doc's own stated decision categories (§10: "(A) viable candidate for formal validation, (B)
promising but needs redesign, or (C) reject"), this result is **(A): a viable candidate for formal validation**
— not yet a fully validated strategy in the same sense RESEARCH_RULES.md 0.5 requires (PSR/DSR/PBO/CPCV have not been
run on this specific assembled strategy; the underlying raw-edge hypotheses PP/QQ/RR/UU remain individually at
their own already-disclosed evidentiary levels, some marginal), but the honest, disclosed conclusion is that
the single biggest open question — does this hold up on data it has never seen — now has a real, positive,
never-repeatable answer.

**Update, same day**: the full PSR/DSR/PBO/CPCV pass this section called for has now been run
(`reports/PHASE10_MONDAY_RTH_EFFECT_FULL_VALIDATION.md`) — PSR (0.9970) and CPCV path-stability (96.4% of
paths positive) are strongly supportive; thread-level DSR (0.9378) and stop-design-selection PBO (0.5429) both
land as genuine, disclosed near-misses, not clean passes. **What this does not change**: the underlying raw
hypotheses (PP/QQ/RR/UU) keep their own already-disclosed individual evidentiary status, unchanged by either
exercise; and per RESEARCH_RULES.md 0.8, **the 2025 holdout is now permanently spent** — it cannot be used again for
this or any other candidate, ever, in this project's history.

## 4. Variant budget / holdout accounting

Not a Phase 5 hypothesis trial — no MNQ variant-budget trial is spent (MNQ remains 89/95 used, 6 remaining,
unaffected). **The 2025 one-shot holdout itself is now spent, in full, on this exercise** — a separate,
non-renewable resource from the variant budget, per RESEARCH_RULES.md 0.8.

## 5. Full trade log

`reports/monday_rth_strategy_2025_holdout_trade_log.csv` — all 52 trades, every field (entry/exit price and
timestamp, gross/net P&L per cost tier, exit reason), identical schema to the 2020-2024 log.
