# PREREG v23.183: ODM1-T with one "protected add" (add a second unit once the first is at breakeven), two-era (tactics loop, tick 9)

**Written 2026-10-19 01:47 Kigali, before running.** ODM1-T's entry and trail are frozen; this tests one add-on rule.

**Rule (T-ADD):**
- Run ODM1-T as usual: initial stop 1R; after each close, stop = best close − 1R.
- The first time a close reaches entry + 1R, the trailing stop is then at entry, so unit 1 can no longer lose.
- **Buy a second equal unit at the next bar's open.** Both units then share the same trailing stop and the same 15:59 exit.
- Unit 2 pays its own round-trip cost (A 0.942 bp, B 1.5 pt).
- Differs from v23.132 V11 (that one added under a fixed stop, with two adds and no early chandelier).

**Metrics:**
- per-trade net in R (both units; R = 0.25 × ADR20 of unit 1);
- Sharpe per trade vs ODM1-T;
- the $200 account at 5% of equity per R of unit 1 (36-month bootstrap: median, 10% worst / best, P(≤ $50)).

**Pass:** era A per-trade Sharpe and 36-month median both above ODM1-T's; then on era B (one look) the same two hold, and P(≤ $50) ≤ ODM1-T's + 1pp. A realistic stress (−0.06R per unit) is reported.

Forward-only if passed. No rescue.
