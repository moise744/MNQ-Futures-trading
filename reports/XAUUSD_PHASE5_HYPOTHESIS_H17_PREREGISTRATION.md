# XAU/USD Phase 5 — Hypothesis H17 Pre-Registration: London-Open Box Breakout Continuation

**Track:** XAU/USD. **Phase:** 5 — a genuinely new Phase 1 candidate sourced this round from a fresh pass over the shared `video_transcripts/` corpus, reusing the MNQ track's own existing claims catalog (`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md`) rather than re-reading all 88 transcripts from scratch (RESEARCH_RULES.md 0.11). **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Source and why this claim, specifically

`PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` (video 90, a practitioner source, rank 6 per RESEARCH_RULES.md 0.12 — hypothesis generator, never an authority) states, discussing the London/European trading session specifically: *"the thing about Europe is that it always opens in a consolidation and then typically once it chooses a direction, it stays in that direction, very much unlike New York."* Operationalized via a "box trade": box the price range of the candle immediately preceding the session open, then trade the breakout direction once price exits that range.

**Why this, and not the dozens of other catalog entries**: most of the MNQ catalog's entries are either (a) CME/equity-microstructure-specific (market-on-close order imbalance, options-dealer gamma walls) — explicitly not applicable to this track's OTC spot data per RESEARCH_RULES.md 0.3/0.16, (b) already substantially covered by hypotheses already tested here (RSI-extreme reversal ≈ H1/H4/H7's reversion family; quarter-end window dressing ≈ H9's turn-of-month test; Rosh-Hashanah-to-Yom-Kippur is fatally low-frequency regardless of instrument), or (c) generic risk-management/psychology commentary, not a testable mechanism. **This London-session claim is the one genuinely novel, session-dynamics-native candidate in the catalog that neither overlaps prior XAU/USD work nor requires CME-specific data** — and it is explicitly about the London session, historically the primary physical/OTC gold trading hub (the LBMA), arguably more directly relevant to gold than to the equity-index futures the source was originally describing.

## 2. Mechanism, named loser, and an honest limitation

The source states this as a bare pattern claim, with no structural loser named (consistent with how the MNQ catalog itself rated most of this source's entries — pattern-shaped, not mechanism-shaped, per RESEARCH_RULES.md 0.6). **A reasonable, but not source-attributed, economic story**: London/European hours concentrate institutional interbank and OTC gold trading; an early-session consolidation reflects price discovery as participants digest the overnight (Asian) session, and a clean breakout from that range reflects an emerging institutional consensus that persists through the session, while a fakeout/false break reflects thin, unresolved positioning. This is stated as this project's own reasonable hypothesis (RESEARCH_RULES.md §6, claim-type 4), not inherited credibility from the source. **The staleness gate (0.7) applies at meaningful strength**: opening-range-breakout continuation is a well-known retail technique family, and the specific claim tested here should be treated with the same skepticism as any well-known pattern until it survives testing.

## 3. Construction — frozen, no parameter search

1. **Box**: the OHLC range of the 5-minute period immediately preceding `08:00 Europe/London` (DST-aware) — matching the source's own stated construction ("the 5-minute candle immediately preceding the London open").
2. **Breakout bar**: the first bar, within 60 minutes after 08:00 London time, whose close is strictly outside the box's [low, high] range. `breakout_side = +1` if the close is above the box high, `-1` if below the box low. Days with no qualifying breakout within 60 minutes are excluded (no signal — reported as a count, not silently dropped).
3. **Continuation return**: `close(11:00 London time) - close(breakout bar)`, in the direction of the breakout: `signed_continuation = breakout_side * (close(11:00) - close(breakout_bar))`.

## 4. Sample period

**2008-01-01 → 2018-12-31** — an intraday session mechanism, same liquidity-conscious restriction as this track's other daily/sub-daily hypotheses.

## 5. Statistical test and decision rule — directionally predicted (continuation), sign-gated per the H4 lesson

**Gate 1 (primary)**: `block_bootstrap_mean(signed_continuation, block_size=5, n_bootstrap=2000, seed=0)` vs. null=0. Decision requires **both** p<0.05 **and** a positive mean (continuation, matching the source's own claimed direction). A significant negative mean is FALSIFIED — wrong-signed (would indicate reversion, not continuation).

**Gate 2** (only if Gate 1 passes): mean `signed_continuation` vs. mean worst-case round-trip spread cost (breakout-bar and 11:00-bar spreads, same worst-case inflation as prior hypotheses).

**Secondary (reported, non-gating)**: the identical construction applied to the New York session (box = 5 minutes before `09:30 America/New_York`, continuation window to 12:30 ET) — directly testing the source's own explicit contrast ("very much unlike New York"). Never substituted for the primary decision, which is about London specifically.

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

## 6. Variant-budget logging

`hypothesis_id="XAU_H17_london_box_breakout_continuation"`, phase 5, trial 17 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A different box window, a different continuation horizon, or treating the NY comparison as decision-determining would each be a new, separately-logged variant.
