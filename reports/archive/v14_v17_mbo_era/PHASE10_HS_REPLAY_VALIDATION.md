# MNQ — Phase 10 — H_S (Value Area Breakdown Reversion): Replay Validation

**Date:** 2026-08-23
**Status:** Budget-free Stage 2/Phase 10 diagnostic/correction work on an already-validated mechanism — not a
new Stage 1 hypothesis, not logged against the (already exhausted) MNQ variant budget.

---

## 1. Why this exists

Following the owner's own explicit instruction to apply "the same standard" used to complete Monday-RTH's own
deployment-readiness work (RESEARCH_RULES.md v17.304-v17.310) to H_S — this project's own first-ever Replay Validation
had never been run for H_S either (confirmed via search — only Monday-RTH's own `monday_rth_replay_validation.py`
existed before this entry). H_S trades on **daily** bars (not 1-minute), so its own execution-fidelity risks
differ in kind from Monday-RTH's (a clock-triggered intraday entry) — H_S's entry signal genuinely IS evaluated
at a daily bar's own close, which `process_orders_on_close=true` (already correctly set in the deployed script)
achieves exactly, with no entry-timing gap of the kind Monday-RTH had. The open question this report actually
answers: **does the deployed script's own STOP-EXIT mechanism achieve the same fill the documented Python
research assumes?**

## 2. Method

`scripts/hs_replay_validation.py`. A genuine sequential, day-by-day replay of the exact 141 already-validated
signal events (reusing the corrected Value Area profile construction unmodified), computing fill prices under
three conventions simultaneously:

- **documented**: the Python research's own assumption (`scripts/hs_corrected_tradelevel_stats.py`) — if the
  ATR stop is hit on any of the 5 subsequent trading days, the trade exits at **exactly the computed stop
  level**, regardless of where that day's own price actually closed.
- **pine_manual**: the **currently deployed** Pine Script's own logic — a manual `low <= entryStopLevel` check,
  evaluated once per completed daily bar, combined with `process_orders_on_close=true` — which, when triggered,
  closes the position at **that day's own close price**, not the stop level itself.
- **pine_stoporder**: a proposed fix — a genuine Pine stop order (`strategy.exit(..., stop=entryStopLevel)`),
  which fills at the stop level when crossed intrabar, or at that day's own **open** if the day gapped straight
  through the stop level before trading could occur at it.

Verified via 4 synthetic boundary-case tests (a mid-day stop touch with a close-day recovery; an immediate
next-day stop touch; a gap-through-the-stop-at-the-open case; a no-stop, full-5-day time exit) before trusting
the real-data result.

## 3. Result — a real, quantified execution-fidelity gap, in the opposite direction than might be assumed

On the 141 already-validated ATR-stop trades (the only viable stop design, §5 of `STRATEGY_DETAILS.md`):

| Convention | n | Stopped | Mean gross pt/trade | Total gross $ |
|---|---|---|---|---|
| **Documented** (Python research's own assumption) | 141 | 14 (9.9%) | +62.213 | $17,544.13 |
| **Pine as currently deployed** (manual close-check) | 141 | 14 (9.9%) | **+67.179** | **$18,944.50** |
| **Pine with a real stop order** (proposed fix) | 141 | 14 (9.9%) | +62.213 | $17,544.13 |

**The currently deployed script's own execution model does not match the documented research — but in the
OPPOSITE direction from what might be assumed.** On the 14 stopped-out trades specifically, the documented
convention's own fixed exit-at-stop-level assumption produces a mean loss of −605.76pt, while the deployed
script's own actual fill (that day's own close, typically somewhat recovered from the intraday low that
triggered the stop) produces a smaller mean loss of −538.16pt — **the deployed script currently overstates
the strategy's edge by about +8.0% in mean P&L ($9.93/trade)**, not understates it. This is a genuinely
different kind of finding from Monday-RTH's own two bugs (which both understated performance or threatened
deployment safety) — here, the deployed artifact happens to look slightly *better* than the honestly-documented
research, which is exactly as much a fidelity problem as looking worse would be.

**The proposed fix (a genuine Pine stop order) exactly reproduces the documented research's own figures** — in
this specific 141-trade sample, **zero of the 14 stopped trades gapped through the stop level at the day's own
open**, so `strategy.exit(stop=...)`'s own real-world fill semantics (stop-level fill, or worse-of-open on a
gap-through) collapse to exactly the stop level every time, an exact match to the Python research's own
idealized assumption.

## 4. The fix, and why it's the right call even though it makes the deployed numbers look worse

**Implemented**: `hypothesis_s_value_area_breakdown_reversion.pine`'s manual `low <= entryStopLevel` check plus
`strategy.close()` is replaced with a genuine `strategy.exit("StopExit", from_entry="Long", stop=entryStopLevel)`
order, placed immediately at entry — Pine's own engine handles the intrabar trigger-and-fill logic natively,
matching the "pine_stoporder" convention exactly. The 5-trading-day time exit remains a separate, manual
`strategy.close()` call once `barsInTrade >= holdBars`; Pine automatically cancels the pending stop order when
the position closes via either path, so the two exit mechanisms cannot double-fire or conflict.

**This is the technically correct fix even though it makes the deployed script's own backtest numbers *worse*,
not better** — matching this project's own standing discipline throughout this entire session (Monday-RTH's
own fixes were applied regardless of which direction they moved the numbers; the same principle applies here).
A manual close-check evaluated once per completed bar is not what a real stop-loss order does — a real stop
triggers the instant price crosses the level and fills at (or very near) that price, not at whatever the bar's
own close happens to be sometime later. The manual-close implementation was, in effect, silently giving every
stopped-out trade a full day's worth of extra "chance to recover" before actually exiting — a real broker-level
stop order does not do this. **The corrected script's own true expected performance now matches the documented,
already-published research exactly (in this sample) rather than modestly overstating it.**

## 5. What was and was not changed

**Done**: the deployed `.pine` script's stop-exit mechanism replaced with a genuine stop order; verified via
the replay engine (not compile-tested in TradingView — the same disclosed limitation as every other Pine edit
this session, no local compiler available). `STRATEGY_DETAILS.md` updated to disclose this finding and the fix.

**Not changed**: the strategy's own rules (entry condition, Value Area construction, holding period, ATR stop
formula) — this is purely an execution-fidelity correction to how the stop exit is filled, not a new hypothesis
or a re-specification of the mechanism itself (RESEARCH_RULES.md 0.7/0.22 unaffected). The naive stop (already
established as not viable, §3a) is not separately re-examined here — it remains excluded from consideration
regardless of this fill-timing nuance.
