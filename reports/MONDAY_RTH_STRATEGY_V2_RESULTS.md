# Monday-RTH Minimal Strategy V2 Results — The Redesign Did Not Fix the Diagnosed Problem

**Honest headline result: the V2 stop redesign failed at its own stated goal.** Executed exactly per the frozen
design in `reports/MONDAY_RTH_STRATEGY_FROZEN_DESIGN_V2.md`. Script:
`scripts/monday_rth_strategy_backtest_v2.py`. This is reported transparently, not quietly followed by another
attempted fix, per the owner's own explicit instruction to reject rather than rescue if a simple redesign
doesn't work.

## 1. What was supposed to happen, and what actually happened

V1's diagnosis: the stop (2×ATR(14) computed on **full-day** bars) was calibrated for H_S's 5-session hold and
should be far too wide for a 1-session hold, so switching the ATR's input window to **RTH-only** bars should
shrink the stop distance enough to make it a real, binding risk control.

**It did not work.** V2's stop hit rate: **1 of 254 trades — identical to V1.** RTH-scoped ATR(14) averages
255.78pt (vs. an unmeasured, presumably larger, full-day figure) — smaller, but not nearly small enough to
matter, because MNQ's own RTH session range is itself large in absolute terms.

## 2. Diagnosing why, rather than just trying another number

A direct check explains it cleanly: the average **pure RTH intraday range** (high − low, no gap term at all) is
**228.44pt**, and Wilder's ATR (which takes the max of the pure range and two gap-inclusive terms) naturally
lands close to that. The V1 hypothesis — "the gap between sessions is inflating the stop" — was only partly
right; the bigger issue is that **MNQ's own typical single-session range (≈228pt) is already roughly 9× the
size of this edge's own average magnitude (25.82pt)**. A 2×ATR stop (≈512pt average) is therefore **≈20× the
size of the average trade's own edge** — not a scoping bug, a scale mismatch between "how a stop is
conventionally sized" and "how small this particular edge is relative to the instrument's own daily noise."

**This reframes the finding**: it is not that the *wrong window* was used for ATR — it's that **any
conventional volatility-multiple stop, sized the way this project's own established convention sizes one, is
structurally too wide to ever meaningfully bind for an edge this size on an instrument this volatile.**
Shrinking the *window* (daily → RTH) barely moved the needle because the *multiplier convention itself* (2×) is
what's mismatched to this edge's own scale, not the specific window it's applied to.

## 3. Why this is not being "fixed" by further tuning the multiplier

Reducing the multiplier (e.g., to 0.5× or 0.25×) would very likely make the stop bind more often — but choosing
a number specifically to make it bind, after seeing that 2.0× doesn't, is precisely the performance-chasing the
owner's own instruction warned against. There is no independently-motivated, non-fitted reason to prefer 0.5× or
0.25× over 2.0× here — unlike the V1→V2 change (which had a specific, statable, mechanism-level justification:
match the ATR window to the holding period), an arbitrary multiplier reduction now would just be searching
until the backtest looks the way we want. **Declined, per the owner's own explicit instruction to reject rather
than rescue.**

## 4. Aggregate numbers, for completeness (materially unchanged from V1, as expected)

| Metric | V1 | V2 |
|---|---|---|
| Stop hit rate | 1/254 (0.4%) | 1/254 (0.4%) |
| Net total (MEDIUM) | +5,793.79pt | +5,835.39pt |
| Win rate | 60.2% | 60.2% |
| Profitable months | 68.3% | 68.3% |

The strategy's own return characteristics are essentially unchanged, because the stop essentially never
participates in either version — confirming both versions are, in substance, the same unhedged-single-session
design, just with two different (and both practically irrelevant) numbers attached to a rule that almost never
fires.

## 5. What this actually establishes

**A real, disclosed characteristic of this specific candidate, not a bug**: this edge's own average magnitude
(≈25pt) is small relative to MNQ's own typical single-session volatility (≈228pt RTH range). This is not a flaw
in the *stop design* — it is a property of the *edge itself*, and no stop-loss redesign fixes a small-edge-vs-
large-noise ratio. A volatility-based stop of any reasonable, non-fitted multiplier will tend to sit far outside
where the actual trading action happens; a stop that binds more often would have to be either not
volatility-based at all (e.g., a fixed dollar/point risk limit, chosen for account-risk reasons rather than
market-structure reasons — a legitimately different design category, not a "smaller ATR multiple") or would
require accepting that this design's real protection against a bad day is the scheduled RTH close itself, not a
price-based stop.

## 6. Updated decision

**(B) still stands, but the redesign priority changes.** The original (B) verdict's #1 redesign item ("replace
the multi-day stop with a single-session-scaled one") is now shown, by direct test, not to be the actual lever —
scoping the ATR window doesn't fix it, and further multiplier-tuning would cross into the fitting the owner
explicitly ruled out. The real open items, restated:

1. **Independent statistical confirmation of the raw effect** — unchanged, still the core gap, still unresolved
   by either strategy version.
2. **A genuinely different category of risk control**, if one is wanted at all — not a smaller ATR multiple, but
   either a fixed max-loss-per-trade sizing decision (an account-risk choice, not a market-structure one) or an
   explicit acceptance that the RTH-close-based exit *is* this design's real risk control, and price moves
   within the session are simply worn rather than stopped out. Both are legitimate design philosophies; neither
   should be presented as "the stop was fixed."
3. Nothing about the underlying descriptive numbers (68.3% of months profitable, cost survives, zero overnight
   exposure) changed — those remain the honest, disclosed strengths of the raw rule set, unaffected by the stop
   question either way.

**No further stop-multiplier variants will be tried this pass** — per the owner's own instruction, a design that
can't be fixed without parameter-chasing should be reported honestly, not rescued.

## 7. Variant budget

Not logged against the variant budget — Discovery-phase strategy-assembly work, same category as V1.
