# MNQ — The Day's Own Volume-Climax Bar: Continuation or Reversal?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.29)
**Status:** Discovery-phase screen, explicitly labeled a lookahead diagnostic (see §2). Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_volume_climax_bar_evidence_gathering.py`

## 1. Motivation

A genuinely fresh candidate: the single 1-minute bar with the highest volume in each RTH session (the day's own "volume climax"), and whether its own directional close predicts continuation or reversal over the following minutes. Distinct from the breakout-absorption family (`MNQ_CAA1` and relatives), which conditions on volume *at an objectively-defined price level* — this candidate makes no reference to price levels at all, only to the single moment of maximum transactional intensity, wherever price happens to be.

## 2. Disclosed lookahead caveat (Part II §II.10)

Identifying "the day's own maximum-volume bar" as it happens in real time requires knowing that no *later* bar in the same session will have higher volume — information not genuinely available until the session ends. This screen is therefore an honest, explicitly-labeled **lookahead diagnostic**, not a live-tradable signal in its tested form: it answers "does the day's own eventual volume climax carry forward information, in principle" as a Discovery-phase existence question. Any promising result would require a separate, genuinely causal follow-up construction (e.g., "is a bar's volume unusually likely to be the day's own eventual maximum once it exceeds some rolling multiple of the trailing average, detectable in real time") before being treated as tradable.

## 3. Mechanism and named loser (Part II §II.6)

**Continuation account**: the climax bar reflects a genuine, information-driven surge (news, a large institutional order, a decisive directional resolution) with more room to keep influencing price through the rest of the session. **Reversal account**: the climax instead marks a capitulation/exhaustion point — the last, most urgent participants finish transacting, after which the move is structurally more likely to fade as urgency dissipates and normal two-sided liquidity reasserts itself. Both tested with equal seriousness.

## 4. Construction

RTH-only, OHLC+volume. For each trading day, the single bar with maximum volume; direction = sign(close − open). Forward 5/10/15-minute return signed onto that direction. One observation per day; daily-level significance via block-bootstrap with block_size=5 (≈1 trading week), matching this program's own established convention. Standard dev 2020-2022 / validation 2023-2025 split.

## 5. Results

| Block | n | 5m (p) | 10m (p) | 15m (p) | Timing (median min. since open) |
|---|---|---|---|---|---|
| Dev | 774 (352 bull / 422 bear) | −0.000185 (0.1093) | −0.000107 (0.3460) | −0.000136 (0.3953) | 6.0 (64.5% in first 30min) |
| Val | 772–773 (291 bull / 482 bear) | −0.000058 (0.5493) | −0.000091 (0.3567) | −0.000086 (0.4360) | 23.0 (52.8% in first 30min) |

## 6. Interpretation

**A clean null — no cell significant at any horizon in either block.** Notably, all six cells (3 horizons × 2 blocks) lean reversal, consistently, though none approach significance (closest, dev 5m, p=0.109). This is a modest but genuine sign-consistency, in the same direction as several other screens this program has produced (extreme-move reversal, gap-fill, A/D-line divergence) — worth noting as part of a broader, recurring pattern that most of MNQ's own directional constructions in this program lean mean-reverting rather than momentum-following when they lean anywhere at all, even when none individually clears significance.

Descriptively (not itself evidence of anything): the volume climax is heavily concentrated early in the session (median 6–23 minutes after the open, ~53–65% within the first half-hour) — an unsurprising, mechanical consequence of the RTH open itself typically carrying the day's own highest volume. A more genuinely selective version of this construction (e.g., excluding the opening 30 minutes to isolate a genuine *intraday* volume spike, distinct from the mechanical open-of-session effect) is a reasonable candidate for a future, purpose-built follow-up, not pursued here as a post-hoc rescue.

**Classified NULL.** Consistent with the disclosed lookahead-diagnostic framing — no evidence to justify pursuing a causal, real-time version of this construction.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
