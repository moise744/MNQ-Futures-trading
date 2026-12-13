# MNQ_CAA1 — Does the Mechanism Generalize to Round-Number Levels?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.23)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_caa1_round_number_level_replication.py`

## 1. Motivation

A second replication test in the line of inquiry opened by v22.23 (which found the mechanism does *not* generalize to the overnight-session level, and interpreted that as evidence the edge is tied to the *specific* salience of the prior RTH day's own high/low, an official session boundary). This screen tests a level with a genuinely *different kind* of salience — round-number levels (multiples of 100 MNQ index points), a psychological/attentional anchor rather than an official boundary — to further probe the scope of that account.

## 2. Pre-registered hypothesis

Stated before any result was seen, and deliberately not a directional bet: either outcome is informative. If any sufficiently salient level triggers the same underlying participant behavior (regardless of the *reason* for its salience), round numbers should show a similar continuation signature to the prior-day-level construction. If the effect is specifically about official session/day boundaries and not psychological round numbers, it should not appear here — reinforcing, not merely repeating, v22.23's own finding.

## 3. Construction

Round levels = multiples of 100 index points (reusing the level definition from the literature-grounded round-number-barrier screen, v19.25 — but this is a structurally different construction: absorption→continuation, not a breakout reaction). A resistance/support test occurs when a bar's own high/low approaches (within a fixed 10-point tolerance) the nearest round level above/below the current price, on top-tercile causal volume, without reaching it. Continuation entry at the test bar's own close, same as `MNQ_CAA1`.

## 4. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) | MAE/MFE ratio |
|---|---|---|---|---|---|
| Dev | 7,628 | +0.000020 (0.429) | +0.000040 (0.199) | +0.000072 (**0.0467**) | 1.031 |
| Val | 8,229 | +0.000009 (0.680) | +0.000004 (0.901) | −0.000016 (0.539) | **1.000** |

## 5. Interpretation

**The now-familiar "marginal development effect, fails validation" shape, on a much larger sample than either prior level construction.** Development shows a weak, only-just-significant effect at the 15-minute horizon (p=0.0467, positively signed at all three horizons, but only one of three cells clears conventional significance). Validation shows no significant cell anywhere, and the sign at 15m flips to negative. The validation-block MAE/MFE ratio lands at **exactly 1.000** — the same signature this program has previously interpreted (v21.4) as consistent with a competitive equilibrium having priced a naive, publicly-observable pattern down to precisely its own break-even point.

**Round numbers do not show a genuine, replicated continuation edge either.** Combined with v22.23's own overnight-level null, this is now two independent, honest negative replication attempts across two structurally different *kinds* of salient level (an official session boundary, and a psychological/attentional anchor). Neither generalizes the mechanism. This meaningfully sharpens, rather than merely repeats, the interpretation offered in v22.23: `MNQ_CAA1`'s own edge (to whatever extent it is real) appears specific to the prior RTH day's own high/low particularly — not to "salient levels" as a general category. Whatever the true underlying participant behavior is (institutional marks, day-traders referencing yesterday's own range, algorithmic strategies keyed specifically to the prior session's own extremes), it does not appear to extend to psychologically salient but non-official levels.

**Classified NULL for the round-number generalization.** Does not alter `MNQ_CAA1`'s own classification (PROMISING/EXPLORATORY), which remains specifically about the prior-day-level construction.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
