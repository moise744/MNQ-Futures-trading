# PRE-REGISTRATION v23.200: "sniper" pullback entries on ODM1 signal days (owner: "one signal gives more and more, or lose some")

Written 2026-10-24, before any number.

**Idea.** On an ODM1 signal day (|09:30 open → 09:34 close| in the causal top tercile; direction = sign), do not buy at 09:35. Instead:
- place a limit order at a retracement of the opening move;
- put the stop just beyond the 09:30 open (where the move started);
- trail it like ODM1-T.

The stop is closer than ODM1-T's 1R (0.25 × ADR20), so the same money risk buys a larger position. Winners are then larger in risk multiples. The cost is missed days, when price never pulls back.
- **Known risk:** adverse selection. v23.135 found that the signals a 1-tick-better limit missed were the best trades.
- **Prior tests:** tight stops at the 09:35 entry failed (v23.116, v23.171). A structural stop with market entry was tested in v23.134 L1 (better in era A only).

**Rule (frozen), for a long (shorts mirrored):**
- M = 09:34 close − 09:30 open.
- Limit L = 09:34 close − k × M, valid 09:35-10:29.
- **Fill:** the first minute whose low ≤ L − 1 tick (0.25 pt); fill price = min(that minute's open, L).
- **Stop:** 09:30 open − 1 tick. Risk r = fill − stop. If the fill minute's low also reaches the stop, the trade is counted as stopped in that minute (conservative).
- **Trail:** after each 1-minute close, stop = max(stop, best close − r).
- **Exit:** at the stop (or that minute's open if price gaps through), else at the 15:59 close.
- **Cost:** 1.5 pt (MNQ) / 0.942 bp × price (CFD era A), the same as ODM1-T and conservative for limit entries.

**Variants:** k ∈ {0.382, 0.5, 0.618} (S38, S50, S62). Family size 3.

**Units.** Each trade's result is in its own risk units r (R_s). Days without a fill count as 0. The comparison is ODM1-T on the same days, in its own R.

**Selection (era A, 2012-19).** The variant with the highest mean R_s per signal day (fills × mean). It must beat ODM1-T's mean R per signal day.

**Validation (era B, 2020-25).** The same variant must again beat ODM1-T per signal day, AND at 4% risk per trade (36-month bootstrap from $500, as in v23.199) have:
- a higher median than ODM1-T at 4%;
- realistic-edge ruin (−0.06 R per filled trade) no worse than ODM1-T + 1pp.

PASS only if both hold.

**Also reported:**
- fill rate;
- the share of signal days with a 3R+ / 5R+ result;
- win rate; average win vs average loss;
- the best trade;
- what the missed (unfilled) days earned under ODM1-T (the adverse-selection check);
- actual-order path from $500.

**Rules for the result.** A FAIL is logged with no rescue (no other retracements, windows or stop buffers).
