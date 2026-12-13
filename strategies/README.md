# Found Strategies

This folder holds fully-documented, research-validated strategies found through this project's ongoing
mechanism-discovery and hypothesis-testing process (see `RESEARCH_RULES.md`). Each subfolder is one strategy, complete
enough on its own that you don't need to read the full research trail in `reports/` to understand and evaluate
it — though every number in a strategy's own document is traceable back to the specific report that produced
it.

**"Found here" means research-validated, not deployed.** Nothing in this folder has been paper-traded or live-
traded. Being here means: a real, statistically-tested edge was found, engineered into a concrete strategy
(entry, exit, stop, position sizing), and documented in full — the decision to actually trade it, and how, is
yours.

## Current contents

| Strategy | Status | Summary |
|---|---|---|
| `FFFFFF_prior_day_level_continuation_mnq/` | **⚠ CORRECTED TO NOT VIABLE (2026-08-27) — DO NOT TRADE.** A Replay Validation found 96.7% of the reported edge comes from overnight-gap "touches" the deployed script (correctly) never trades; the real, executable population shows no significant edge (p=0.19). The gap-subset-with-realistic-entry candidate this correction named as "genuinely distinct, not-yet-tested" was subsequently tested (Hypothesis KKKKKK) and closed NOT SUPPORTED — decisively wrong-signed (reversal, not continuation) once priced from the realistic RTH open. The same overnight-gap contamination was later found to also affect H_GGGGGG/H_IIIIII (essentially collapsed once corrected) and H_HHHHHH (a small but real intraday-only residual, disclosed but unconfirmable — see `reports/PHASE10_GGGGGG_FAMILY_OVERNIGHT_GAP_CORRECTION.md`). Kept for reference only. | Prior-day RTH high/low touch continuation, MNQ. See `reports/PHASE10_FFFFFF_REPLAY_VALIDATION_AND_OVERNIGHT_GAP_CORRECTION.md` and `reports/PHASE10_GGGGGG_FAMILY_OVERNIGHT_GAP_CORRECTION.md` before its own `STRATEGY_DETAILS.md`. |
| `H_S_value_area_breakdown_reversion/` | Research-validated but MARGINAL (corrected p=0.0560, not cleanly significant under its own frozen rule; PSR=0.9613 clears 0.95, DSR=0.6975 does not — see STRATEGY_DETAILS.md §3d/3e); **NOT 0.23-compliant** (5-day hold, overnight exposure; KK/LL FAILED the same-day-translation test); a real deployed-Pine-Script fill-price bug was found+fixed 2026-08-23 (§3c); not yet paper/live traded | Market Profile Value Area breakdown reversion, MNQ, 5-day hold. See its own `STRATEGY_DETAILS.md`. |
| `monday_rth_effect_mnq/` | Research-validated incl. 2025 one-shot holdout confirmation (2026-08-14); PSR=0.9946 strongly supportive, thread-level DSR=0.9071/CPCV=92.9%/PBO=0.5429 genuine near-misses (see STRATEGY_DETAILS.md §3e); two real deployed-Pine-Script bugs were found+fixed 2026-08-23 (§3c); not yet paper/live traded | Monday RTH-session directional drift, MNQ, intraday (0.23-compliant, zero overnight exposure). See its own `STRATEGY_DETAILS.md`. |
| `H47_breakeven_inflation_gold/` | **⚠ CORRECTED (2026-08-14) — cost-clearance claim does not survive a genuine single-position backtest. DO NOT TRADE as specified.** Correlation itself remains real; kept for reference only. | Breakeven-inflation-rate effect, XAU/USD spot gold. See `reports/XAUUSD_HYPOTHESIS_H47_CRITICAL_SEQUENTIAL_BACKTEST_CORRECTION.md` before its own `STRATEGY_DETAILS.md`. |
| `JJJ_dollar_strength_mnq/` | **⚠ CORRECTED TO NOT VIABLE (2026-08-14) — DO NOT TRADE.** Original P&L figures assumed overlapping positions a real account can't hold; corrected sequential backtest is net NEGATIVE. Kept for reference only. | Dollar-strength (DTWEXBGS) effect, MNQ futures. See `reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_SEQUENTIAL_BACKTEST_CORRECTION.md` before its own `STRATEGY_DETAILS.md`. |

**Portfolio note (2026-08-14)**: the two live MNQ strategies (`H_S_value_area_breakdown_reversion/` and
`monday_rth_effect_mnq/`) are genuinely, statistically uncorrelated (monthly P&L correlation r=−0.08, p=0.589,
over their 48-month overlap) — a real diversification benefit if trading both, not merely a plausible
assumption. This holds despite the two being simultaneously in the market 97.9% of the time (H_S's own 5-day
hold nearly always spans a Monday) — the benefit comes from independent outcomes, not avoided overlap, so
combined capital should be sized assuming both strategies' worst-case losses are live risks concurrently (a
conservative starting point: ≈$118,350 combined). See `reports/PORTFOLIO_H_S_MONDAY_RTH_CORRELATION_ANALYSIS.md`.

## What each strategy folder contains

- A `STRATEGY_DETAILS.md` — full explanation of the edge, exact rules, month-by-month historical performance,
  capital requirements, and known limitations, written to stand on its own.
- The finished, ready-to-run code (Pine Script, or whatever's appropriate).
- Any supporting data files (e.g. a monthly performance CSV).

As new edges are found and pass this project's own validation standards (RESEARCH_RULES.md §0.5/§0.7/§0.8), they get
added here the same way.
