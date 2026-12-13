# XAU/USD Phase 5 — Hypothesis H31 Pre-Registration: London-Session-to-NY-Overlap Momentum Continuation

**Track:** XAU/USD. **Phase:** 5 — a genuinely new mechanism family for this track: order-flow-momentum
continuation across a session transition, the mechanistic OPPOSITE of H2's liquidity-vacuum-reversion story
(H2: Asian(thin)→London(thicker), predicted and found REVERSION). This tests whether the mechanism differs by
which specific session pair is involved — sourced from a specifically-cited, commonly-repeated practitioner
claim (rank-6 per RESEARCH_RULES.md 0.12, hypothesis generator only), tested here with this project's own full rigor,
not assumed. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20). Uses only already-owned XAU/USD
Dukascopy data — no new acquisition.

## 1. Source, mechanism, and named loser

A specifically-cited, widely-repeated practitioner claim (multiple independent gold-trading education sources,
2024-2026 vintage, converging on the same specific story): the London session (deep European institutional
FX/metals flow) establishes a directional trend; as the London-New York overlap begins (~08:00-11:00 ET, the
single highest-liquidity window for gold, per this track's own Phase 1 discovery catalog and independently
corroborated by every source found in this search), incoming North American order flow — rather than fading
the already-established move — tends to add to it, continuing rather than reverting the London session's own
direction. This is a genuinely different mechanism TYPE from H2: not "thin liquidity distorts price, thicker
liquidity corrects it" (reversion), but "an established, liquidity-supported trend attracts continuation flow
as fresh participation arrives" (momentum/order-flow persistence) — the same broad mechanism family as the
academic intraday-momentum literature (e.g. Gao/Han/Li/Zhou-style half-hour momentum, previously tested and
falsified on MNQ, never yet tested on XAU/USD).

**Named loser**: participants who fade the London session's established move as the NY overlap begins,
expecting mean reversion the way H2's mechanism would predict for a thin-to-thick session transition, when the
London-to-overlap transition instead (per this claim) rewards continuation — the counterparty to momentum
traders who join the already-established trend as overlap liquidity arrives.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Session-structure/order-flow-persistence mechanism, naturally operating at the session-segment level (minutes
to hours). Already-owned 1-minute Dukascopy XAU/USD data, no new data required.

## 3. Signal definition — fixed before any result is computed

**Data**: `engine.xauusd_corpus.load_range`, 2008-01-01 to 2018-12-31 (development block, matching this
track's own established convention for session/liquidity-structure hypotheses — H1, H29). `America/New_York`
session boundaries (DST-aware, `to_session_time`):

- **London session**: 03:00 ET → 08:00 ET.
- **NY/overlap session**: 08:00 ET → 11:00 ET (the specific high-liquidity overlap window cited by every
  source found, not the full NY afternoon).

`london_ret[day] = close(08:00 ET) − close(03:00 ET)`
`overlap_ret[day] = close(11:00 ET) − close(08:00 ET)`

Days missing either segment are dropped, not imputed.

## 4. Statistical test and decision rule — sign-gated, OPPOSITE direction from H2

**Gate 1 (primary)**: `block_bootstrap_correlation(london_ret, overlap_ret, block_size=5, n_bootstrap=5000,
seed=0)`. The mechanism predicts **continuation**: a **positive** correlation. Decision requires **both**
p<0.05 **and** a positive correlation — a significant negative correlation is FALSIFIED (wrong-signed relative
to this specific claim, though notably it would instead match H2's own reversion direction — disclosed
explicitly in the results report if it occurs, not silently treated as a simple null).

**Gate 2** (only if Gate 1 passes): mean of a directly tradeable construction — `signed_edge_return[day] =
sign(london_ret[day]) × overlap_ret[day]` (go with the London trend at 08:00 ET, measure the overlap-window
result) — vs. mean worst-case round-trip spread cost (`round_trip_spread_cost_points`, `WORST_CASE_INFLATION
=1.0`, using the 08:00 and 11:00 ET bars' own spread), identical convention to prior hypotheses.

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory**, against the full cumulative trial population (31 trials once logged).

## 5. Variant-budget logging

`hypothesis_id="XAU_H31_london_overlap_momentum"`, phase 5, trial 31 of the declared 50 — **20 trials
remain in the declared XAU/USD budget after this one**, genuine room, unlike the now-exhausted MNQ budget.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different overlap window definition, testing the reverse (does the overlap window predict the NY afternoon
session), or testing this same construction on a different session pair would each be a new, separately-logged
variant — not pursued here without a fresh, independent justification.
