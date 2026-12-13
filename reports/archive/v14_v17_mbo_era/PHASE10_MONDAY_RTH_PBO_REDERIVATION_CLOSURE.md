# MNQ — Phase 10 — Monday-RTH Effect: PBO Re-Derivation, Closed — Not Needed, and Here's Why

**Date:** 2026-08-23
**Status:** Budget-free Stage 2/Phase 10 diagnostic work — not a new Stage 1 hypothesis, not logged against
the (already exhausted) MNQ variant budget.

---

## 1. The premise this closes

Since v17.305, this session repeatedly named "PBO re-derivation on a fully fixed V1/V2/V3" as the one
remaining item from the original 4-point MNQ completion plan — the implicit premise being that V2 and V3's own
trade logs might share the same stuck-position bug found in the deployed Pine Script (v17.304's own Finding 2),
and would need rebuilding under the same fix before PBO (the V1-vs-V2-vs-V3 stop-design selection check,
0.5429) could be trusted.

## 2. Directly checked, not assumed: the premise is false

`reports/PHASE10_MONDAY_RTH_PRECISE_EXIT_REFINEMENT.md` already established that V1's own original Python
research (`scripts/monday_rth_strategy_backtest.py`) was **never** affected by the stuck-position bug — its
exit logic (`day_bars["close"].iloc[-1]`, the last available RTH bar of the day) is inherently robust to a
shortened holiday session, unlike the deployed Pine Script's own separate, exact-15:59-match implementation.

**Directly verified here that this holds for V2 and V3 too, not merely assumed by analogy**:

```
scripts/monday_rth_strategy_backtest_v2.py: exit_price = day_bars["close"].iloc[-1]   (line 63)
scripts/monday_rth_strategy_backtest_v3.py: exit_price = day_bars["close"].iloc[-1]   (line 49)
```

Both use the identical robust convention, and both share V1's own identical `if d.weekday() != 0 or
len(day_bars) < 30: continue` filter (30 bars is far below even a holiday-shortened session's own ~210 bars,
per §6a of `STRATEGY_DETAILS.md` — this filter never excludes holiday Mondays). **All three Python backtests
were always immune to the stuck-position bug — none of their own trade logs needed fixing.** The bug was
introduced purely in the Pine Script's own separate translation of the exit logic, and PBO=0.5429 was always
computed from three already-correct, holiday-inclusive Python trade logs.

## 3. What this means for PBO=0.5429

**No re-derivation of PBO is needed in the sense originally intended** ("rebuild V2/V3 to fix a bug they might
share with the deployed Pine Script") — that premise does not hold. The already-published PBO=0.5429 figure
remains exactly as valid as it always was; nothing about this session's own Pine-deployment bug or its fix
touches it.

## 4. A narrower, genuinely different, still-open question — named but not pursued

There IS a real, distinct question this doesn't resolve: V1/V2/V3's own Python trade logs assume an idealized
fill at the entry bar's own **open** price — an assumption the deployed Pine Script can never exactly achieve
(§3e of `STRATEGY_DETAILS.md`: Pine's own bar-close-evaluated `strategy()` framework can only fill at the
signal bar's own close, via `process_orders_on_close`, or the next bar's open — never the signal bar's own
open). **Does the stop-design ranking (V1≈V2, V3 robustly worse) survive if fills are modeled using Pine's own
achievable execution semantics instead of the idealized Python research fills?** Since all three designs share
an identical entry point and entry-timing convention, a uniform ~1-minute fill delay applied equally to all
three is unlikely to change *which* design ranks best — but this is a plausible expectation, not a checked
fact. Rebuilding V2's and V3's own intrabar stop-check logic inside the bar-by-bar replay engine (a materially
larger engineering task than anything performed this session, since neither script's stop-touch check has yet
been ported into that engine) is named here as a legitimate, distinct future candidate — genuinely different
from, and narrower than, the originally-stated "PBO re-derivation" item, and not performed in this pass.

## 5. Closes the original 4-point MNQ completion plan

With this clarification, every item from the plan communicated at the start of this phase (Replay Validation;
Operational Deployment Readiness write-up; RTH-open slippage modeling; understanding the DSR/PBO near-misses)
has now been addressed — three by direct completion, and PBO specifically by discovering its own premise for
re-derivation does not hold, which is itself a legitimate, honest closure rather than deferred work.
**Monday-RTH's full, current evidentiary record**: PSR 0.9946 (strongly supportive), thread-level DSR 0.9071
(a genuine, disclosed near-miss), CPCV 92.9% path-positive (directionally stable, imperfect), PBO 0.5429 (a
genuine, disclosed near-miss, confirmed still valid as computed), a real deployment-blocking bug found and
fixed (verified to recover, not merely preserve, edge), an RTH-open slippage effect found and stress-tested
(not a threat to profitability), and a full, current Operational Deployment Readiness assessment (favorable on
every dimension checked; capacity-at-size and a live TradingView compile test both honestly still open).
