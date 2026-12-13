# MNQ — ACTIVE-List Mechanism Chapter Synthesis (v21.3–v21.6)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v21.6)
**Status:** Consolidated synthesis of Discovery-phase work. Not itself a hypothesis test; no variant budget consumed.

## 1. What this covers

Following the v21.0 economic-materiality reframing and v21.2's deprioritization of MBO data, four ACTIVE-list (OHLC/OHLC+volume-native) mechanisms were tested, each with MAE/MFE trade-level analysis built in from the start per §15's own new standard, and each benefiting from full 2020–2025 coverage (a genuine two-gate test) — unlike every MBO-dependent screen earlier this session.

| # | Mechanism | Data layer | Result |
|---|---|---|---|
| v21.3 | Liquidity sweep → failure → reclaim (prior-day RTH high/low) | OHLC | NULL — clean, no significance anywhere, MAE/MFE ratios at parity |
| v21.4 | Breakout → absorption → failure (volume-based absorption proxy) | OHLC+volume | MARGINAL — decisive dev significance (n=4,142, p<0.006 all horizons), validation at *exact* parity (ratio 1.000) |
| v21.5 | Exhaustion after an extreme move (volume-confirmed) | OHLC+volume | NULL — even development is null; the volume-exhaustion filter diluted rather than sharpened the original unconditioned screen's own fragile signal |
| v21.6 | Failed breakout at overnight high/low (same sweep-failure-reclaim construction, different level) | OHLC | MARGINAL — dev significant at 10m/15m, best MAE/MFE ratio found (1.133), validation partially sign-flips |

**Tally: 0 SUPPORTED, 0 PROMISING/EXPLORATORY, 2 MARGINAL, 2 NULL.**

## 2. The recurring pattern, again — now on a third data-scope regime

The two MARGINAL results (breakout-absorption, overnight-level sweep) both show the identical "real, well-powered development effect, validation does not confirm" shape that has now appeared across three genuinely distinct data-scope regimes this program has worked through: the original pure-OHLC cycle (v19.0–v19.30, 26 screens), the OHLC+MBO/options chapter (v20.1–v20.12, 9 screens), and now this OHLC+volume ACTIVE-list chapter (v21.3–v21.6, 4 screens). This is now a well-established, cross-regime finding in its own right — not evidence any specific mechanism is real, but strong evidence that *whatever* the underlying cause of this recurring shape is, it is not specific to a particular data type, construction family, or the MBO coverage limitation. The split-boundary placebo diagnostic (v20.9) already showed a meaningful fraction of this pattern is attributable to the two-gate methodology's own sensitivity to any split of this kind of data — that finding's own implication (single-block/single-gate significance is not trustworthy on its own, regardless of data type) continues to hold here.

## 3. The most encouraging single-block signal: overnight-level sweep

Of the two MARGINAL candidates, the overnight-level sweep-failure-reclaim (v21.6) is modestly more encouraging than the breakout-absorption result: its own validation block did not fade to zero uniformly — the 5-minute horizon stayed same-signed (a near-miss, p=0.085) even as the 10/15-minute horizons flipped — and its own development-block MAE/MFE ratio (1.133) is the best found among any ACTIVE-list mechanism. This is *not* evidence of an edge (§9–§12's own discipline is fully unweakened), but if any single ACTIVE-list candidate from this chapter were revisited, this is the one with the most internally-interesting (if still ultimately unconfirmed) shape.

## 4. What remains untested on the ACTIVE list

Absorption near objectively defined levels (a genuinely distinct construction from breakout-absorption-failure, focused on defended levels rather than range breaks) — the last item from the original ACTIVE sub-list (RESEARCH_RULES.md §25) not yet tried. A swing-point-based variant of the sweep-failure-reclaim construction (using confirmed swing highs/lows as the reference level, rather than prior-day or overnight fixed levels) is a natural further variant, not yet attempted.

## 5. Recommendation (not a decision)

Given the now-recurring pattern across three data regimes, further mechanical iteration through remaining ACTIVE-list items faces the same diminishing-returns consideration flagged for the MBO chapter (v20.7). Two reasonable paths: (a) continue the ACTIVE list to full coverage for completeness (2 more candidates), accepting that the recurring pattern makes a differently-shaped result increasingly less likely without a genuinely different construction philosophy; or (b) pause mechanism-inventory work to specifically investigate *why* this pattern recurs so consistently across every data regime tried — a dedicated diagnostic in the spirit of the split-boundary placebo work, but targeted at the OHLC+volume ACTIVE-list constructions specifically. Not decided here; noted for the owner's own awareness.
