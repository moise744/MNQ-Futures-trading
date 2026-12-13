# MNQ Phase 5 — Hypothesis FFFF: RTH Opening-Bar (09:30) Reversal

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new hypothesis

**Every prior trial in this family (SSS through EEEE, 12 trials) is a repeating intraday signal — evaluated
on every qualifying bar throughout the RTH session, potentially many times per day.** This trial is
structurally different in kind: it fires **at most once per day**, specifically on the very first RTH bar
(09:30–09:31 ET) — a time-of-day-specific mechanism, not a recurring price/volume/geometry condition. This is
the first trial in the whole small-stop/1-minute family with this cadence.

**Named loser (0.6)**: the RTH open concentrates a burst of pent-up order flow — pre-market signals, resting
limit orders, and overnight/Globex positioning all converge and clear in the first traded minute. This is a
classically noisy, imbalance-driven print, plausibly more prone to short-term overreaction than an ordinary
mid-session bar (which reflects more measured, already-flowing two-sided trading). Participants extrapolating
the opening bar's own direction are trading the initial imbalance itself, not genuine sustained conviction.

**Why FADE (reversion), not continuation**: this session's own emerging pattern (Hypotheses VVV, YYY, CCCC —
three independent, decisively significant findings that "obvious momentum" signals on MNQ's 1-minute data
reverse rather than continue) motivates testing the reversion direction here directly, rather than defaulting
to a continuation prediction. This is a **genuinely new, blind construction**, not a reuse of any of those
three trials' own signal or already-seen sign — it is independently motivated by the opening bar's own
distinct microstructure story (order-flow clearing/imbalance), consistent with, but not identical in
construction to, the general pattern those three trials revealed.

**Staleness gate acknowledgment**: "fade the open" is a known discretionary-trading heuristic — tested here
with an appropriately low prior, at genuine statistical scale (n≈1,000 across the 4-year dev block, one signal
per trading day) rather than assumed.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, RTH only (09:30–16:00 ET), 1-minute bars.
- **Signal**: the very first RTH bar of each trading day (09:30–09:31 ET) — exactly one signal per day, no
  threshold to freeze.
- **Direction**: FADE — short if the opening bar closed above its own open, long if it closed below.
- **Entry**: at the OPEN of the second RTH bar of the day (09:31 open) — avoiding same-bar lookahead.
- **Stop**: the opening bar's own extreme in the direction being faded (its high if short, its low if long) —
  small, natural, mechanism-derived, same convention as the rest of this family.
- **Exit**: whichever comes first — the stop is hit, or 10 minutes have elapsed since entry (same disclosed,
  non-tuned holding horizon used throughout this family).
- **Gap guard (reused verbatim from Hypothesis BBBB/CCCC/DDDD/EEEE's own already-fixed construction)**: skip
  the day's signal if the entry price is already past the nominal stop level at entry time.
- **Bet construction**: at most one trade per day by construction — no sequential-overlap question arises
  (unlike every prior trial in this family, which required an explicit sequential-selection mechanism).
- **Split**: dev block 2020-2023, validation block 2024. The 2025 one-shot holdout remains permanently spent
  (Monday-RTH) and is not touched here.

## 3. Decision rule

Binary signal (fires every day by construction — the opening bar is never flat unless open exactly equals
close, an effectively-zero-probability tie at 1-minute resolution), no threshold to freeze.

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying trade returns — must be POSITIVE and p<0.05.

**Gate 2 (dev block)**: the same mean, additionally required to clear this family's own **0.5-point**
materiality floor.

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 7 remaining. MNQ track: 108/115 before this trial, 109/115 after.
