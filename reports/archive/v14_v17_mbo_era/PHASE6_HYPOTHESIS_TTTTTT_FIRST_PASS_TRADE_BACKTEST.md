# MNQ Phase 6 (Stage 2) — Hypothesis TTTTTT: First-Pass, Genuinely Sequential Trade-Level Backtest

**Not a new hypothesis, no variant-budget cost — Stage 2 strategy-engineering exploration on an already-
validated finding (RESEARCH_RULES.md 0.14). Explicitly a FIRST PASS, not a validated strategy** — no transaction costs
applied, no separate dev/validation confirmation performed on this specific execution rule, no stop-loss or
risk management, and the threshold used here was not itself pre-registered or frozen the way a formal
hypothesis's own decision rule would be. Presented as a concrete, honest first look at what TTTTTT's own
already-validated raw correlation might translate into as an actual trading rule — nothing more.

## Motivation and a real construction problem, caught before trusting any result

TTTTTT's own signal (a 20-day rolling SUM of net insider-transaction count) is **never literally positive**
across the full 2020-2024 history (max=0.0, mean=−450.7) — routine, scheduled insider selling utterly
dominates raw transaction *count* every single day across this ~40-constituent large-cap basket. A naive
"go long when signal > 0" rule therefore produces **zero trades** — caught immediately (an unmistakable,
implausible n=0 result) before being mistaken for a real finding. Fixed by using a **relative** threshold
instead: the signal's own trailing 252-day rolling median, known causally as of the prior day — "go long when
today's own insider-buying activity is relatively less negative (i.e., relatively more buying) than the
trailing year's own typical level." This matches the actual statistical relationship already validated (a
continuous correlation, never requiring literal positivity) far more faithfully than the naive threshold did.

## Construction

Genuinely sequential (non-overlapping) trades: when the signal exceeds its own trailing 252-day rolling
median (known strictly before the entry day) and no position is currently open, go long MNQ, hold exactly 10
trading days, then re-evaluate. No trade taken when the signal is at or below its own trailing median.

## Result (2020-2024, full combined period — no separate dev/validation split performed on this specific rule)

n=68 non-overlapping trades. Win rate 70.6%. Mean +163.37 points/trade. Total +11,109.25 points. Per-trade
Sharpe-like ratio (mean/std) 0.30. Maximum drawdown −3,207.0 points.

## Honest limitations, stated explicitly

1. **No transaction costs applied** — MNQ's own established cost tiers (RESEARCH_RULES.md 0.4, 0.5-2.0 points
   round-trip) would need to be netted out before any economic claim could be made; at 68 trades this is a
   modest, plausible drag, not obviously fatal, but genuinely untested here.
2. **No separate dev/validation confirmation on this specific rule** — the underlying correlation (TTTTTT)
   was properly validated with a dev/validation split; this specific EXECUTION rule (the 252-day rolling
   median threshold, the 10-day hold) was not itself independently re-confirmed out-of-sample — it is a
   direct, natural translation of the already-validated correlation, but that translation step itself has not
   been separately stress-tested.
3. **No risk management** — no stop-loss, no position sizing rule, no maximum-drawdown control.
4. **The threshold choice (252-day rolling median) was not itself explored across alternatives** — it is the
   single most natural, parameter-light choice (matching this project's own general preference for simple,
   non-fitted constructions), but was not compared against other plausible window lengths.
5. **The constituent-list approximation caveat from TTTTTT's own pre-registration still applies.**

## Interpretation

A genuinely encouraging, but explicitly unvalidated, first look — a 70.6% win rate and a positive per-trade
Sharpe-like ratio over 68 non-overlapping trades is a real, descriptive fact about this specific historical
sample, not yet a demonstrated, cost-net, risk-managed trading edge. This is exactly the kind of result that
would warrant a genuinely fresh, separately pre-registered Phase 9 hypothesis (with its own dev/validation
split, cost model, and stop/risk design) once the MNQ track's own variant budget is raised again — named as
the clear next step, not performed here given the budget's own current exhaustion.

## What does not change

TTTTTT's own frozen SUPPORTED disposition (a raw correlation finding) is unaffected — this exploration
neither strengthens nor weakens it, since it addresses a different question (execution translation, not the
underlying statistical relationship). Not logged against the variant budget. **MNQ variant budget unchanged:
175 of 175 used, 0 remaining.**
