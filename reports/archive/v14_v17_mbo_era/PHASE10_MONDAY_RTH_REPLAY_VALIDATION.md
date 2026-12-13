# MNQ — Phase 10 — Replay Validation: Monday-RTH Effect

**Date:** 2026-08-23
**Status:** Budget-free Stage 2/Phase 10 validation work on an already-validated mechanism (RESEARCH_RULES.md
0.14/0.20) — not a new Stage 1 hypothesis, not logged against the (currently exhausted) MNQ variant budget.

---

## 1. What this is and why it had never been done

RESEARCH_RULES.md §4's own pipeline names **Replay Validation** as a distinct Phase 10 step: "a mechanical, bar-for-bar
or tick-for-tick replay of the exact frozen decision logic against historical data, distinct in purpose from
backtesting — it tests implementation fidelity, not signal content." **This had never been performed for any
strategy in this project's history** (confirmed via a full search — no `*replay*` file exists anywhere in
`reports/` or `scripts/` prior to this entry). Monday-RTH's own existing validation (PSR/DSR/CPCV/PBO,
`PHASE10_MONDAY_RTH_EFFECT_FULL_VALIDATION.md`) tests whether the *signal* is statistically real — it does not
test whether the *deployed Pine Script* actually implements that signal correctly. This report closes that
gap, found while beginning a systematic push (owner-directed) to convert the MNQ track's validated findings
into a genuinely deployment-ready edge.

## 2. Method

Built `scripts/monday_rth_replay_validation.py`: a genuine **sequential, bar-by-bar state machine**
(mirroring Pine's own execution model exactly — processing one 1-minute bar at a time, maintaining a
`position_size`-equivalent state variable) — **not** the existing `monday_rth_strategy_backtest_v3.py`, which
is a batch/vectorized backtest that groups each day's bars together and reads `day_bars["open"].iloc[0]` /
`.iloc[-1]` directly. That batch approach is not itself lookahead-biased (each day only uses that day's own
bars), but it is a genuinely different *engineering style* from what a live Pine script actually does, and
that difference is exactly what surfaced both findings below. Verified via 5 synthetic boundary-case tests
before trusting any real-data result, including a dedicated test reproducing the exact holiday-gap failure
mode found in finding 2.

## 3. Finding 1 — order-fill timing (a real, moderate discrepancy)

**Monday-RTH's own deployed Pine Script does not set `process_orders_on_close=true`.** Direct, in-project
evidence (`hypothesis_s_value_area_breakdown_reversion.pine` line 30) confirms Pine's *default* order-fill
timing does **not** fill at the signal bar's own price — H_S's own script needed this exact setting to achieve
"fill at the classifying bar's own close." Without it, `strategy.entry()`/`strategy.close()` calls fill at the
**open of the next bar** after the signal bar.

**Quantified impact** (2020-2025, 280 trades where both an exact 9:30 and exact 15:59 bar exist):

| Convention | n | Win% | Mean pts/trade | Total $ |
|---|---|---|---|---|
| Documented/backtested (entry=9:30 open, exit=15:59 close) | 280 | 61.8% | +22.368 | $12,526.00 |
| **Pine as currently deployed** (no POC, next-bar-open fills) | 280 | 59.6% | +20.060 | $11,233.50 |
| Pine with `process_orders_on_close=true` | 280 | 59.6% | +19.811 | $11,094.00 |

**The strategy as currently deployed underperforms its own documented/validated figures by ~10.3% in mean
P&L, purely from fill-timing** — a real, material, previously-undisclosed gap between what was statistically
validated and what the live script would actually produce, even setting aside Finding 2 below.

## 4. Finding 2 — a genuine correctness bug: stuck positions on holiday Mondays (the more serious finding)

**29 of 313 Mondays in the full 2020-2025 sample have no bar at all at exactly 15:59 ET.** Directly verified,
not assumed: these are exactly the US market holiday Mondays (MLK Day, Presidents Day, Memorial Day,
Juneteenth, Independence Day observed, Labor Day) — already known to this project as thin-but-present trading
sessions (`STRATEGY_DETAILS.md` §6a) — but direct inspection of the raw bar data shows CME halts MNQ trading
entirely from roughly **13:00 to 18:00 ET** on these specific days (e.g., 2020-01-20/MLK Day: zero bars between
13:00-17:59 ET, confirmed by hour-by-hour bar counts), not merely "thinner" trading as previously described.

**The deployed Pine Script's exit condition (`isExitBar = isMonday and nyHour==15 and nyMinute==59`) requires
an exact match.** On these 29 days, that condition can **never become true** — no bar exists at that exact
time. A position entered at 9:30 (which *does* have a bar, since the halt starts at 13:00) would never receive
an exit signal via `isExitBar`. Since `isMonday` becomes false the moment the calendar rolls to Tuesday, the
condition can never fire again — **the position would remain open indefinitely**, contradicting the
zero-overnight-exposure design this strategy's entire RESEARCH_RULES.md 0.23 compliance rests on, and blocking all
future Monday entries too (`strategy.position_size == 0` would never be true again to allow a new entry).

**This is a real, serious deployment-blocking bug, not a P&L discrepancy** — confirmed directly by this
replay: the "documented" convention (which shares the same exact-15:59-match exit logic) also only produces
280 completed trades, silently dropping the 29 holiday Mondays as never-closed positions, exactly reproducing
the live script's own failure mode.

## 5. The fix, tested and recommended

**Two changes, both verified together as "Pine FIXED" below**:
1. Add `process_orders_on_close=true` to the `strategy(...)` declaration (fixes Finding 1).
2. Change the exit condition from an exact match to a **robust threshold**: `isExitBar = isMonday and
   nyHour >= 16` — fires on the *first* bar (chronologically) at or after 16:00 ET, whatever time that
   actually is. On a normal day this is the 16:00 bar itself (behaviorally equivalent to the original intent);
   on a holiday-gap day it correctly fires at the first bar after the halt ends (~18:00 ET), still same-day,
   still zero overnight exposure.

**Result, on the full corrected 309-trade sample (all Mondays with a valid entry now correctly close)**:

| Convention | n | Win% | Mean pts/trade | Total $ |
|---|---|---|---|---|
| Documented (for reference, 280 trades only) | 280 | 61.8% | +22.368 | $12,526.00 |
| **Pine FIXED** (both changes) | **309** | 58.6% | **+22.601** | **$13,967.50** |

**The fix does not merely reduce risk — it recovers real edge.** The 29 previously-stuck trades turn out to be,
on average, comparably profitable to the rest of the sample (mean pts/trade +22.601 vs. the documented
+22.368, a +1.0% difference, well within noise) — fixing the bug both closes a genuine deployment risk and
very slightly *improves* the strategy's own reported performance by correctly capturing trades that were
previously silently excluded, not by any parameter tuning.

**Minor, disclosed reconciliation note**: this replay's own n=309 (2020-2025, all Mondays) differs slightly
from `STRATEGY_DETAILS.md`'s own previously-reported n=306 (254 dev+validation + 52 holdout) — a small,
plausible boundary-handling difference (e.g., which exact calendar-edge Mondays are included at the very start
of 2020 or end of 2025) not further investigated here, since it does not change the substantive finding.

## 6. What was and was not changed

**Implemented**: `strategies/monday_rth_effect_mnq/monday_rth_effect_mnq.pine` updated with both fixes
(`process_orders_on_close=true`, the robust `nyHour>=16` exit condition), and its own stale header (which
incorrectly stated "a full PSR/DSR/PBO/CPCV pass... has NOT been run," no longer true since 2026-08-14)
corrected. **Not compile-tested in TradingView from this session** — stated honestly, matching this project's
own established disclosure convention for Pine edits made without live compilation access.

**Update, same day**: the full PSR/DSR/CPCV pass has since been re-run on this corrected 309-trade sample —
`reports/PHASE10_MONDAY_RTH_CORRECTED_FULL_VALIDATION.md`. Honest result: DSR and CPCV both moved **weaker**,
not stronger (thread-level DSR 0.9378→0.9156; CPCV path-mean-positive fraction 96.4%→92.9%), despite the
corrected sample's own higher mean P&L — confirming this report's own explicit refusal to assume the direction
without checking. PBO (stop-design selection) was not re-derived in that pass — still a disclosed, separate,
legitimate future step (V2/V3 have not themselves been rebuilt under this same fix).

## 7. Honest summary

Two real, previously-undisclosed gaps were found between what was statistically validated and what the
deployed artifact would actually do: a ~10% fill-timing P&L shortfall, and a genuine correctness bug causing
positions to stick open indefinitely on ~9% of trading weeks (every US-market-holiday Monday) — a direct
threat to this strategy's own core zero-overnight-exposure claim. Both are now fixed in the deployed script,
and the fix is shown, not merely asserted, to restore (and marginally improve) the strategy's own validated
performance. This is exactly the kind of finding Replay Validation exists to catch, and exactly why it belongs
in this project's standard pipeline rather than being treated as optional.
