# Evidence-Gathering: Leveraged ETF Rebalancing Closing Amplification — Marginal, Not Clearly Supported

**Not a pre-registered hypothesis test.** Found via a real academic literature search this session (Cheng &
Madhavan 2009 and related leveraged/inverse-ETF rebalancing literature) — a genuinely new candidate, confirmed
via grep to be untested (distinct from the already-checked and irrelevant "Nasdaq-100 quarterly reconstitution").

## 1. The claim

2x/3x leveraged and inverse Nasdaq-100 ETFs (TQQQ, QLD long; SQQQ, QID short) must rebalance notional exposure
daily to maintain constant leverage — both long and inverse products' rebalancing needs point the *same*
direction as that day's own price move, reinforcing it, concentrated in the final ~30 minutes before the 4pm
ET close (industry-documented timing). Tested whether the final 30-minute window shows amplification (return
aligned with the day's own prior direction) — no ETF flow data needed, since the rebalancing need is derivable
from the day's own realized return alone.

## 2. Results

**Check 1 (premise)**: barely clears significance — mean +4.77 pts, p=**0.0496**, CI=[+0.01, +9.29] (barely
excludes zero).

**Check 2 (does it strengthen on large-move days)**: small-move days show nothing (p=0.946, as expected — small
rebalancing need); large-move days show a larger point estimate (+5.31 vs. +0.04) but are **not themselves
significant** (p=0.258).

**Check 3 (extreme move days, top decile — should be the strongest test)**: larger point estimate again
(+18.51 pts) but **does not clear significance** (p=0.085).

**Check 4 (regime breakdown)**: 2020/2021/2022 all positive (consistent direction) but none individually
significant; 2023 excluded by the per-year minimum-sample filter.

## 3. Why this is not reported as a supported finding

Two reasons, stated plainly rather than glossed over:

1. **The strongest test (Check 3, most extreme days) doesn't clear significance.** A result that strengthens
   directionally but never actually crosses the significance bar, even in its most favorable subset, is not
   the same as a confirmed effect — it's suggestive at best, matching this session's disposition for several
   other marginal candidates (liquidity-conditioned breakout).
2. **A real, honest alternative explanation this test cannot rule out**: ordinary intraday trend continuation
   into the close (a well-documented, generic phenomenon unrelated to leveraged ETFs specifically) would
   produce the *exact same* observable pattern tested here. Nothing in this construction isolates a
   leveraged-ETF-specific mechanism from plain momentum drift — ruling that out would require either actual
   ETF flow/AUM data (not owned, and the same category as the already-disclosed QQQ-flow paywall) or a more
   careful design (e.g., comparing days that differ in leveraged-ETF AUM but not in return magnitude, not
   attempted here).

## 4. Disposition

**Closed at the Discovery stage as inconclusive/not clearly supported**, not treated as a promising lead
despite the directionally-consistent pattern. No variant-budget cost.
