# PRE-REGISTRATION v23.194: ODM1-T medium-move tier at half risk (more trades for a small account)

Written 2026-10-19, before any mid-tier number.

**Idea.** ODM1-T trades only opening moves above the causal 2/3 quantile.
- v23.105 found a dose-response: the top-20% of moves earn more than the rest.
- If medium moves (between the causal 1/3 and 2/3 quantiles of |09:30-09:34 move|, same 250-day window) still carry a smaller positive edge, trading them at half risk could raise growth by adding about 75 more trades a year.

**Rule.** On MID days, the same ODM1-T management is used:
- entry at 09:35 in the direction of the move;
- 1R stop, 1R chandelier trail, exit 15:59;
- same R definition and costs;
- frozen-quote sessions dropped in era A, as in `entries()`.

**Schemes (36 months from $200, v23.184 Monte Carlo, whole-month bootstrap, 10,000 paths):**
- **W0:** ODM1-T at 5%, top tier only;
- **W1:** top tier at 5% + MID tier at 2.5%.

**Selection (era A, 2012-19) — all three must hold:**
- MID mean R > 0;
- W1 median > W0 median;
- W1 ruin ≤ W0 ruin + 1pp.

**Validation (era B, 2020-25):** the same three conditions. PASS only if both eras pass.

**Also reported:**
- MID mean R by sub-period (2012-15, 2016-19, 2020-22, 2023-25);
- the realistic-edge version (−0.06R per trade on every trade, including MID);
- trades per year.

**Rules for the result.**
- A FAIL is logged NULL with no rescue: no other tier boundaries or risk levels.
- Any PASS is forward-only, because the threshold family was scanned in v23.137.
