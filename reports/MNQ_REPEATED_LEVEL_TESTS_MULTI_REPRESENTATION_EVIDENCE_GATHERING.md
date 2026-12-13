# MNQ Repeated Tests of a Level → Subsequent Directional Response — Multi-Representation Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.317+)
**Status:** Alternative-sampling directional discovery track, Mechanism family #2 (REPEATED TESTS of a price/level). Budget-free Discovery-phase screen, no variant budget consumed. **NULL for the pre-registered diminishing/strengthening ordering hypothesis. A genuinely representation-dependent secondary texture is disclosed honestly (not escalated).**

## 1. Motivation and pre-registration

A rolling 20-bar channel (reused verbatim from the already-tested failed-breakout/acceptance-rejection screens) defines a locally-adaptive support/resistance boundary. A "touch" = a bar's own high/low comes within 0.1% of the channel boundary without the bar's own close breaking it. Touches are counted since the channel last genuinely broke (a held break resets the counter). **Pre-registered**: DIMINISHING-REACTION account — resting liquidity defending the level is finite and progressively consumed, so the fade reaction should *weaken* with touch number (1st > 2nd > 3rd+), and the level should eventually break. STRENGTHENING account — each successfully-defended test builds more conviction/more stop-orders cluster at the level, so the fade reaction should *strengthen* with touch number. Both tested with equal seriousness, bucketed 1st/2nd/3rd+. **Representation is part of the registered hypothesis** — the identical construction is tested on all four sampling representations (1-minute time bars, causal volume bars, causal dollar bars, causal BVC-imbalance bars) in a single run, all results reported together, none selected after seeing results.

## 2. Construction

`scripts/mnq_repeated_level_tests_multi_representation.py`. Forward return measured in the representation's own bar units (1/3/5 bars forward), signed onto the fade direction (opposite the touched side). A positive signed return = FADE (level holds); negative = BREAK (level fails).

## 3. Results, all four representations, reported together

**1-minute time bars** (595,330 bars) — 1st touch: dev SIGNIFICANT FADE at all 3 horizons (p=0.0327/0.0007/0.0000); validation stays FADE-signed at all 3 but not significant anywhere (real dev effect, fades in validation — the program's own recurring shape). 2nd touch: dev leans FADE (sig only at 5m, p=0.0320), validation mixed/near-zero, not significant. 3rd+ touch: no significant cell in either block, small/mixed-sign point estimates.

**Volume bars** (83,108 bars) — 1st touch: no significant cell in either block; dev leans FADE at all 3, validation mixed. **2nd touch: leans BREAK (level fails) at all 3 horizons in BOTH blocks, with the identical 5-bar horizon independently significant in both** — dev 5b p=0.0413 (mean −0.000114), validation 5b p=0.0173 (mean −0.000119, essentially the same magnitude); validation additionally clears 3b (p=0.0087). 3rd+ touch: no significant cell in either block.

**Dollar bars** (83,414 bars) — 1st touch: no significant cell in either block. **2nd touch: leans BREAK at all 3 horizons in both blocks** (fully sign-consistent), but the significant horizon differs between blocks — dev 3b p=0.0013, validation 5b p=0.0093 (dev's own 5b, p=0.0920, and validation's own 3b, p=0.0727, are both near-misses in the same BREAK direction). 3rd+ touch: no significant cell in either block.

**BVC-imbalance bars** (79,138 bars) — 1st touch: no significant cell in either block; dev leans BREAK (opposite sign from time bars' own 1st-touch FADE lean) at all 3 horizons, validation mixed. **2nd touch: leans BREAK at all 3 horizons in both blocks**, dev sig at 3b (p=0.0353), validation's own 5b a near-miss (p=0.0600). 3rd+ touch: no significant cell in either block.

## 4. Cross-representation texture (disclosed, not escalated)

A genuinely representation-dependent pattern emerges for the **2nd-touch bucket specifically**: on volume, dollar, and BVC-imbalance bars, all 3 horizons lean BREAK (level fails/continuation) in *both* blocks with no sign flip anywhere across 18 of 18 cells (3 representations × 3 horizons × 2 blocks) — and volume bars come the closest to a genuine matched-horizon two-gate pass in this entire alternative-sampling track (same 5-bar horizon, same sign, independently significant in both dev and validation, nearly identical point estimates). Time bars, by contrast, show the 2nd-touch bucket leaning the *opposite* direction (FADE, level holds) rather than BREAK, weakly and non-significantly.

This was **not** the pre-registered target (no monotonic diminishing/strengthening ordering across 1st→2nd→3rd+ was found on any representation — the 3rd+ bucket shows no signal anywhere, and 1st touch is representation-dependent in its own right), so it is disclosed honestly as a directionally interesting candidate for a future, independently pre-registered, single-horizon-frozen test — not claimed as a validated finding here, per Part I §12's anti-post-hoc-rescue discipline. It is, however, a genuine instance of the core question this track was opened to answer: the touch-number reaction on activity-sampled bars is not merely a noisier version of the time-bar result — the 2nd-touch bucket's own qualitative direction differs between time bars and the three activity-based representations.

## 5. Classification

**NULL for the pre-registered diminishing/strengthening ordering hypothesis, on all four representations.** No representation shows the predicted monotonic touch-number ordering; the 3rd+ bucket carries no signal on any representation, consistent with the already-established `MNQ_LEVEL_FATIGUE` finding (v22.109/110, fixed prior-day level, NULL for discrimination) and reinforcing the general emerging picture that later-touch buckets thin out and lose statistical/economic content rather than showing a stable reinforcing or exhausting trend.

**Economic-materiality note**: the volume-bar 2nd-touch/5-bar cell (the one candidate closest to a genuine two-gate pass in this family) was not a pre-registered primary target, so per this program's own standing discipline no cost-net or MAE/MFE analysis is performed on it here — a genuinely new, independently pre-registered test would be required before that work is justified.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
