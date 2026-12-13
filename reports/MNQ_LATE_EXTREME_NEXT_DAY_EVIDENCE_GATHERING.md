# MNQ — Late-Session Extreme (High or Low, Whichever Came Later) → Next-Day Direction

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.50)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_late_extreme_next_day_evidence_gathering.py`

## 1. Motivation

A carefully-considered, genuinely fresh candidate: for each RTH day, which extreme (the session's own high or its own low) was set *later* — closer to the close? A day whose own high occurs late suggests unresolved bullish momentum still building into the close; a late low suggests unresolved weakness. Does this discrete, cross-day classification predict the *following* trading day's own return? Distinct from the already-tested closing-window screen (v19.13, NULL), which tested a same-day correlation between an early-session return and the final 15 minutes — this tests whether unresolved momentum carries *across* the overnight gap into the next session.

## 2. Mechanism and named loser (Part II §II.6)

**Continuation account**: a late-session extreme reflects genuine, still-building directional pressure that had not yet fully played out by the close; participants unable to react before the session ended are forced to act at the next open, extending the move. **Reversal account**: a late-session extreme often reflects an exhausted, overextended "blow-off" push that squeezes the last late-momentum participants in before promptly reversing once fresh liquidity arrives at the next open. Both tested with equal seriousness.

## 3. Construction

For each RTH day, the minute-of-session at which that day's own high and low each first occurred. Direction = +1 if the high occurred later (a late-high day), −1 if the low occurred later. Forward return measured from today's own RTH close to tomorrow's own RTH close (deliberately spanning the overnight gap, since the mechanism is specifically about cross-session carryover), signed onto direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n | mean signed ret | p |
|---|---|---|---|
| Dev | 774 (418 late-high / 356 late-low) | −0.000382 | 0.4600 |
| Val | 772 (413 late-high / 359 late-low) | −0.000026 | 0.9560 |

## 5. Interpretation

**A clean null.** Both blocks lean weakly toward reversal, but neither approaches significance — development is a modest, unconvincing lean (p=0.46), and validation is essentially exactly zero (p=0.96, mean signed return −0.000026). There is no real development-block effect to be skeptical about; this reads as a genuine absence of relationship rather than a fade of something real.

**Classified NULL.** Whether the day's own high or low came later in the session does not detectably predict the following day's own direction.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
