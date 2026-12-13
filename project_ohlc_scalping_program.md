
## 2026-09-11 — v22.346: eighth fresh BASE mechanism this segment — single isolated Doji next-bar resolution — NULL

Continuing the v22.327-345 segment's own fresh-base-mechanism phase (Phase C), tested an eighth genuinely new BASE mechanism: a SINGLE, isolated Doji bar (body ≤15% of its own range, the same threshold already used for the Doji CLUSTER screens, v22.273/282/293, MARGINAL) followed by the immediately next bar's own directional resolution. Genuinely distinct from the cluster screens (which require 3+ consecutive Dojis, a far rarer, more selective event) and from the already-tested single-bar rejection candle (v19.3, NULL, a wick-based geometry, not a small-body one).

**Construction**: requires the prior bar to be a Doji AND the bar before that to NOT be a Doji (isolating a genuinely single, isolated pause, not the start of an already-tested cluster). Fires at the bar immediately after the Doji whose own close differs from its own open — fully causal, no forward confirmation needed (the resolution direction is known the instant the bar closes). Both CONTINUATION (the resolution reveals which side won the standoff) and REVERSAL (a single brief pause is noise, reverting to pre-Doji pressure) tested with equal seriousness.

**Result**: one of the largest, most well-powered samples this program has produced (n≈37,600 dev / 38,330 validation). No cell approaches significance in either block at any of the 5/10/15-minute horizons. Development's own closest cell (10m) is a genuine near-miss (p=0.0520) that fades to essentially exactly zero in validation (p=0.9487) — the classic "real-but-marginal dev lean, fades to near-nothing in validation" shape already documented many times this program, though here the development lean never actually cleared significance to begin with.

**Classified NULL, decisively** — among the largest and most confidently negative results this program has produced, not merely an underpowered absence of evidence.

Report: `reports/MNQ_SINGLE_DOJI_NEXT_BAR_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_single_doji_next_bar_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.346 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction. MEMORY.md not updated — a single additional NULL screen does not materially change the program-level picture already summarized there.

## 2026-09-11 — v22.347: ninth fresh BASE mechanism this segment — Morning Star / Evening Star candlestick — NULL

Continuing the segment's own fresh-base-mechanism hunt: the classical 3-bar "Morning Star" / "Evening Star" candlestick reversal pattern (Nison-style Japanese candlestick literature) — genuinely distinct from every other candle-sequence construction already tested this program (Doji cluster/single-Doji, plain 2-bar engulfing, Three White Soldiers/Black Crows, Three Line Strike, conviction bar, two-sided rejection, body-gap run), none of which require the specific three-stage shape: a large directional bar, a small-body "indecision" bar, then a large opposite-directional bar closing back past the first bar's own midpoint.

**Construction**: "large body" = at least 1.5x a causal trailing-20-day average 1-minute body size (shifted one day, no lookahead); "small body" (bar 2) = at most 30% of its own range; confirmation requires bar 3's own close to cross back past bar 1's own midpoint. Fires at bar 3's own close — fully causal. Both PATTERN-CONFIRMED (reversal continues in bar 3's own new direction) and PATTERN-FAILURE (resumes the original bar-1 direction, the staleness-gate expectation for this decades-old pattern) tested with equal seriousness.

**Result**: a decisively clean null on a well-powered sample (n≈2,976-2,988/block) — no cell approaches significance in either block. Development shows essentially no effect at all (mixed sign, negligible magnitude, |mean|<0.00004). Validation leans consistently toward pattern-failure at every horizon (10m p=0.14, 15m p=0.15) but never clears significance.

**Classified NULL, decisively** — consistent with the staleness gate for one of the most famous, widely-taught candlestick patterns in existence.

Report: `reports/MNQ_MORNING_EVENING_STAR_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_morning_evening_star_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.347 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction. MEMORY.md not updated — a single additional NULL screen does not materially change the program-level picture already summarized there.

## 2026-09-11 — v22.348: tenth fresh BASE mechanism this segment — classical Harami candlestick pattern — NULL

Continuing the segment's own fresh-base-mechanism hunt: the classical 2-bar "Harami" candlestick pattern — a large-bodied bar followed by a bar whose own BODY is entirely contained within the FIRST bar's own BODY (not its full range). Genuinely distinct from the already-tested inside bar (v19.24, NULL, which requires containment of the full high-low RANGE, a materially looser condition) and from every Doji construction (which defines "small" relative to the bar's own range, not relative to a prior bar's body).

**Construction**: "large body" (bar 1) = at least 1.5x the same causal trailing-20-day average 1-minute body-size threshold used for the Morning/Evening Star screen (v22.347), shifted one day, no lookahead. Fires at bar 2's own close, the first bar whose own body is entirely contained within bar 1's own body — fully causal. Both REVERSAL (the classical reading: bar 2's own containment signals two-sided interest reasserting against bar 1's own direction) and CONTINUATION (staleness gate — the pause is mere consolidation before bar 1's own trend resumes) tested with equal seriousness.

**Result**: a decisively clean null on a very large, well-powered sample (n≈17,300-18,800/block, among the largest samples this program has produced) — no cell approaches significance in either block, every point estimate negligible (|mean| <= 0.000022).

**Classified NULL, decisively.**

Report: `reports/MNQ_HARAMI_PATTERN_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_harami_pattern_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.348 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction. Segment now has 10 fresh base mechanisms (v22.334, 337-343, 346-348); 2/10 MARGINAL, 8/10 NULL. MEMORY.md not updated — a single additional NULL screen does not materially change the program-level picture already summarized there.

## 2026-09-11 — v22.349: eleventh fresh BASE mechanism this segment — classical Tweezer Top/Bottom candlestick pattern — genuine two-gate statistical pass, decisively rejected on cost

Continuing the segment's own fresh-base-mechanism hunt: the classical "Tweezer Top" / "Tweezer Bottom" candlestick pattern — two consecutive bars whose own highs (or lows) closely match. Genuinely distinct from the already-tested double-top/bottom neckline (v22.184, NULL, uses two CONFIRMED SWING points, potentially bars apart) and level fatigue/repeated tests (v22.109/318, which bucket touches of an already-established multi-bar level). This is the most thoroughly-corroborated statistical-existence finding this program has produced since the book-grounded chapter, paired with a decisive, unambiguous cost-based rejection.

**Construction**: tolerance = 0.10x a causal trailing-20-bar average range; fires at bar i's own close, the first bar whose own high (or low) matches the immediately preceding bar's own high (or low) within tolerance — fully causal. Both REVERSAL (classical reading: fade the matched extreme) and CONTINUATION (staleness gate: a widely-taught pattern, likely priced in) tested with equal seriousness.

**Primary result**: a genuine two-gate pass at the 10-minute horizon — development is significant at ALL 3 horizons (5m p=0.0000, 10m p=0.0040, 15m p=0.0040), validation is independently significant at 10m specifically (p=0.0413), both same sign (REVERSAL/fade). Sample sizes are enormous: n=76,344 dev, n=76,903 validation, among the largest this program has produced.

**Year-by-year replication (10m)**: 6 of 6 years reversal-signed, zero dissent (2020 and 2023 individually significant, the rest correctly signed but not individually significant given the tiny per-event effect size).

**Parameter-robustness (tolerance fraction grid, pooled 2020-2025)**: swept {0.05, 0.10 (original), 0.15, 0.20} — all 4 cells positively signed, 3/4 individually significant. The original choice sits comfortably within a stable region.

**Trade-level MAE/MFE and realistic-cost check (10m, fade entry)**: MFE/MAE ratio sits at essentially exact parity in both blocks (1.032 dev, 1.018 validation) — no favorable excursion shape whatsoever, win rate a coin flip (~50%). Net of the disclosed 1.5-point MNQ round-turn cost, BOTH blocks are decisively, significantly NEGATIVE (dev -1.1734pt p=0.0000; validation -1.2708pt p=0.0000) — not a power limitation, a clean rejection: the gross edge (0.23-0.33 points/trade) is far too small relative to the cost floor to begin with.

**Classification**: statistical existence (Questions A/B) PROMISING/EXPLORATORY, decisively — one of this program's most thoroughly-corroborated gross-statistics findings (genuine two-gate pass, 6/6-year sign consistency, clean parameter-robustness pass, on an enormous well-powered sample). Tradability (Question C) REJECTED, decisively. Joins the program's own established family of statistically-real-but-untradable candidates (hourly-mark reversal v22.57-60, Three Soldiers/Crows v22.122, spread-spike-direction v22.156).

Report: `reports/MNQ_TWEEZER_PATTERN_EVIDENCE_GATHERING.md`. Scripts: `scripts/mnq_tweezer_pattern_evidence_gathering.py`, `scripts/mnq_tweezer_pattern_replication_by_year.py`, `scripts/mnq_tweezer_pattern_robustness_check.py`, `scripts/mnq_tweezer_pattern_mae_mfe_cost_check.py`. RESEARCH_RULES.md bumped to v22.349 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally**: 11 fresh base mechanisms this segment (v22.334, 337-343, 346-349) — 2 MARGINAL (swing-break retest-hold, overnight confirmed-breakout continuation), 8 NULL, 1 PROMISING/EXPLORATORY-statistical-existence-but-cost-REJECTED (Tweezer). MEMORY.md not updated yet — will fold this in at the next natural checkpoint given its genuine two-gate pass is worth flagging, though the cost rejection means it doesn't change the program-level "no tradable edge found" picture materially on its own.

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.350: twelfth fresh BASE mechanism this segment — classical Belt Hold candlestick — NULL

Continuing the segment's own fresh-base-mechanism hunt: the classical single-bar "Belt Hold" candlestick pattern — a bar that opens at (or very near) its own extreme (the low for a bullish belt hold, the high for a bearish one), with no opposite wick, and closes strongly in the opposite direction with a large body. Genuinely distinct from the rejection candle (v19.3, NULL, requires a large WICK, the opposite geometry), the conviction bar (v22.259, MARGINAL, does not require the OPEN to be at the opposite extreme), and the two-sided rejection bar (v22.279, NULL, requires wicks on BOTH ends).

**Construction**: "opens at its own extreme" = open within 10% of the bar's own range from the low (bullish) or high (bearish); "large body" = at least 1.5x the same causal trailing-20-day average body-size threshold used for the Morning/Evening Star and Harami screens (v22.347/348). Fires at the bar's own close — fully causal, single-bar, no forward confirmation needed. Both CONTINUATION (one-sided conviction from the open) and REVERSAL (staleness gate — an unsustainable single-bar extreme) tested with equal seriousness.

**Result**: a decisively clean null on a very large, well-powered sample (n≈32,615-33,322/block) — no cell approaches significance in either block, every point estimate negligible (|mean| <= 0.000018).

**Classified NULL, decisively.**

Report: `reports/MNQ_BELT_HOLD_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_belt_hold_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.350 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 12 fresh base mechanisms this segment (v22.334, 337-343, 346-350) — 2 MARGINAL, 9 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.351: thirteenth fresh BASE mechanism this segment — Inside-Outside (contraction-then-expansion) 3-bar sequence — MARGINAL for REVERSAL

Continuing the segment's own fresh-base-mechanism hunt: the "Inside-Outside" (ioi) 3-bar sequence — a contraction bar (bar 2 fully contained within bar 1's own range) immediately followed by an expansion bar (bar 3's own range fully contains bar 2's own range). Genuinely distinct from the already-tested single inside bar (v19.24, NULL), single outside bar (v22.27, NULL), triple nested inside bar (v22.341, NULL, three consecutive contractions, no expansion stage), and range-expansion streak (v22.266, NULL, a run of monotonically increasing ranges irrespective of any prior containment structure) — none of which require this specific two-stage contraction-then-expansion shape.

**Construction**: contraction = bar 2 fully inside bar 1's own range; expansion = bar 3 fully outside bar 2's own range; direction = sign(close3 - open3). Fires at bar 3's own close — fully causal. Both CONTINUATION/BREAKOUT (a genuine liquidity-consuming move, likely to continue) and REVERSAL/TRAP (an overshoot on thin liquidity built up during the contraction, mean-reverting once two-sided interest reasserts) tested with equal seriousness.

**Result**: development decisively favors REVERSAL, not the classical breakout-continuation account, at all 3 horizons (5m p=0.0167, 10m p=0.0140, 15m p=0.0147, n=5,436). Validation stays correctly (reversal) signed at every horizon — a fade, not a flip — but never approaches significance (n=5,418).

**Classified MARGINAL for the REVERSAL/TRAP account** — a real, decisive development-block effect that does not survive validation, the program's own well-established "real dev effect, fades in validation" shape. Genuinely informative that the classical continuation/breakout reading of a compression-then-expansion sequence is actively contradicted, not merely unconfirmed, in development.

Report: `reports/MNQ_INSIDE_OUTSIDE_BREAKOUT_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_inside_outside_breakout_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.351 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 13 fresh base mechanisms this segment (v22.334, 337-343, 346-351) — 3 MARGINAL (swing-break retest-hold, overnight confirmed-breakout continuation, inside-outside reversal), 9 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.352: Inside-Outside construction cross-tested on XAU/USD — NULL, does not replicate MNQ's own finding

The Inside-Outside contraction-then-expansion construction just tested on MNQ (v22.351, MARGINAL, decisively favoring REVERSAL in development), applied fresh to XAU/USD, built and parameterized independently per Part I Sec 2/22's own cross-asset-independence requirement.

**Construction**: NY-session-only 1-minute bars; identical contraction/expansion logic to the MNQ screen.

**Result**: no cell approaches significance in either block (dev n=8,976, validation n=8,622), every point estimate negligible (|mean| <= 0.000011) — MNQ's own decisive development-block reversal effect does not appear at all on XAU/USD.

**Classified NULL** — does not replicate; does not alter MNQ's own v22.351 classification, which stands entirely on its own evidence.

Report: `reports/XAUUSD_INSIDE_OUTSIDE_BREAKOUT_EVIDENCE_GATHERING.md`. Script: `scripts/xauusd_inside_outside_breakout_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.352 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.353: fourteenth fresh BASE mechanism this segment — prior calendar week's high/low breakout — NULL

Continuing the segment's own fresh-base-mechanism hunt: the first break of the PRIOR CALENDAR WEEK's own high/low — a genuinely fresh weekly-level construction, distinct from the already-tested Monday Range Week Breakout (v22.127, NULL, which uses Monday's own single-day range as the reference, not the full prior week's own high/low) and from every daily/overnight/swing-point level already tested (v19.5, v21.3, v21.6, v22.13, all much shorter-horizon reference windows).

**Construction**: daily resolution (RTH full-session bars); prior-week high/low = max(high)/min(low) of all RTH trading days in the immediately preceding ISO calendar week, fully known before the current week begins; event = the first trading day in the current week whose own RTH session closes beyond that level, first per direction per week; forward return from the breakout day's own close at 1/3/5 trading days. Both CONTINUATION (a genuine regime/sentiment shift, likely to continue through the new week) and REVERSAL (a widely-watched level whose initial break is a stop-run/liquidity-sweep the market fades) tested with equal seriousness.

**Result**: no cell approaches significance in either block (dev n=133, validation n=125), and the sign is inconsistent both within and between blocks (dev 1d reversal-leaning, 3d/5d continuation-leaning; validation 1d/3d reversal-leaning, 5d continuation-leaning).

**Classified NULL, with a disclosed power caveat** — a genuine event-rarity limitation (once-per-week events), but the sign instability itself argues against a real effect at this construction, not merely insufficient power.

Report: `reports/MNQ_PRIOR_WEEK_LEVEL_BREAKOUT_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_prior_week_level_breakout_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.353 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 14 fresh base mechanisms this segment (v22.334, 337-343, 346-351, 353) plus 2 cross-instrument replications (v22.345, 352) — 3 MARGINAL, 10 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.354: consolidated synthesis of the v22.346-353 candlestick-family sub-phase

Consolidated synthesis of the v22.346-353 candlestick-family fresh-base-mechanism sub-phase (8 dated entries), mirroring the established checkpoint precedent.

**Tally**: 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer Top/Bottom, v22.349 — a genuine two-gate pass at 10m, 6/6-year replication, clean parameter-robustness, on an enormous sample, decisively rejected on tradability), 1 MARGINAL (Inside-Outside contraction-then-expansion, v22.351, decisively contradicting the classical breakout-continuation reading in development, does not survive validation or cross-instrument replication), 6 clean NULL (single Doji resolution, Morning/Evening Star, Harami, Belt Hold, Inside-Outside on XAU/USD, prior-week-level breakout).

**Central finding**: every single-bar/2-bar/3-bar classical candlestick geometry tested this sub-phase (Doji, Star, Harami, Belt Hold) shows a clean, decisive absence of effect on very large samples, consistent with the staleness gate for centuries-old named patterns. The Tweezer candidate is a textbook instance of the book's own competitive-equilibrium account (v22.0) — a genuinely real, statistically decisive pattern priced down to almost exactly the market-making break-even point.

**Segment-level running tally (v22.334 onward)**: 14 fresh base mechanisms plus 2 cross-instrument replications — 3 MARGINAL, 10 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED. Zero two-gate directional passes with surviving tradability; zero formal registrations.

**Next step recommended, not decided**: favor structural/session/level constructions over further candlestick-family patterns, now well-sampled this segment.

Report: `reports/MNQ_V22_346_353_CANDLESTICK_SEGMENT_SYNTHESIS.md`. RESEARCH_RULES.md bumped to v22.354 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — synthesis, not a hypothesis test. `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Next**: continue autonomous Track B hunting, favoring structural/session/level constructions over further candlestick-family patterns, per the standing "never stop" instruction.

## 2026-09-11 — v22.355: fifteenth fresh BASE mechanism this segment — two-day combined high/low breakout — NULL

Continuing the fresh-base-mechanism hunt, favoring structural/level constructions per the v22.354 synthesis's own recommendation: the prior TWO RTH days' own COMBINED high/low — a multi-day reference range genuinely distinct from the single prior-day level (v19.5, NULL), the overnight level (v21.6, MARGINAL), the fractal swing point (v19.6, MARGINAL), and the prior calendar week's own high/low (v22.353, NULL, a much longer 5-day window).

**Construction**: RTH-only, pure OHLC; combined level = max(high)/min(low) across the prior two RTH trading days, fully known before today's own session begins; event = the first bar today whose own close breaks beyond that combined range, first per direction per day. Both CONTINUATION (a more thoroughly-tested consensus boundary, carries more informational weight) and REVERSAL (a more heavily-defended level, its break a stop-run the market fades) tested with equal seriousness.

**Result**: no cell approaches significance in either block (dev n=587, reversal-leaning; validation n=578, continuation-leaning) — the sign flips entirely between blocks, not a fading real effect.

**Classified NULL.**

Report: `reports/MNQ_TWO_DAY_COMBINED_LEVEL_BREAKOUT_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_two_day_combined_level_breakout_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.355 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.356: sixteenth fresh BASE mechanism this segment — V-shaped capitulation reversal — MARGINAL for CONTINUATION

Continuing the fresh-base-mechanism hunt: a "V-shaped capitulation reversal" — two consecutive large-bodied bars in the same direction (a streak forming), immediately followed by a large-bodied bar in the OPPOSITE direction whose own body is at least as large as the combined move of the two prior bars. Genuinely distinct from Morning/Evening Star (v22.347, NULL, requires a SMALL middle "indecision" bar), Three White Soldiers/Black Crows (v22.120, MARGINAL, requires 3 same-direction bars, no reversal stage), and momentum ignition (v22.339, NULL, streak + range expansion, no reversal component).

**Construction**: "large body" = at least 1.5x the same causal trailing-20-day average body-size threshold used for the Morning/Evening Star, Harami, and Belt Hold screens (v22.347/348/350). Streak = two consecutive large-bodied bars, same direction. Reversal bar = a third large-bodied bar, opposite direction, with body >= the combined body of the two prior bars (a proportionally large snap-back). Fires at the reversal bar's own close — fully causal. Both CONTINUATION (a genuine regime change, likely to continue as fresh participants join) and REVERSAL/EXHAUSTION (the snap-back is itself a capitulation/climax event, mean-reverting further) tested with equal seriousness.

**Result**: development decisively favors CONTINUATION at the two shorter horizons (5m p=0.0000, 10m p=0.0207, n=190), 15m not significant. Validation stays correctly (continuation) signed at every horizon — a fade, not a flip — but never approaches significance (n=171).

**Classified MARGINAL for CONTINUATION** — a real, development-block effect that does not survive validation, the program's own well-established "real dev effect, fades in validation" shape. A genuinely rare event (~1 every 4-5 trading days), a real power limitation independent of the observed sign consistency.

Report: `reports/MNQ_V_SHAPED_REVERSAL_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_v_shaped_reversal_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.356 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 16 fresh base mechanisms this segment (v22.334, 337-343, 346-351, 353, 355-356) plus 2 cross-instrument replications (v22.345, 352) — 4 MARGINAL, 11 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.357: V-shaped reversal cross-tested on XAU/USD — NULL, does not replicate MNQ's own finding

The V-shaped capitulation-reversal construction just tested on MNQ (v22.356, MARGINAL, decisively favoring CONTINUATION in development), applied fresh to XAU/USD, built and parameterized independently per Part I Sec 2/22's own cross-asset-independence requirement.

**Construction**: NY-session-only 1-minute bars; identical streak/reversal logic to the MNQ screen, own instrument's own trailing-20-day body-size threshold computed fresh.

**Result**: no cell approaches significance in either block; development leans REVERSAL (opposite MNQ's own sign, n=578), validation leans CONTINUATION (matches MNQ's own sign, 10m a near-miss p=0.0547, n=521) — the sign flips between blocks, the opposite of MNQ's own within-instrument sign consistency.

**Classified NULL** — does not replicate; does not alter MNQ's own v22.356 classification, which stands entirely on its own evidence.

Report: `reports/XAUUSD_V_SHAPED_REVERSAL_EVIDENCE_GATHERING.md`. Script: `scripts/xauusd_v_shaped_reversal_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.357 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.358: seventeenth fresh BASE mechanism this segment — prior-close-vs-VWAP next-day return — MARGINAL for REVERSION

Continuing the fresh-base-mechanism hunt: whether YESTERDAY's own RTH session closed above or below its own session VWAP — a cross-day application of the close-location-relative-to-VWAP idea, genuinely distinct from every same-day VWAP screen already tested (intraday VWAP deviation v22.25/49-50, VWAP rejection wick v22.113, VWAP band absorption v22.244, VWAP slope v22.338, first VWAP cross v22.342, VWAP-TWAP spread v22.284 — all test the same-day reaction, never whether yesterday's own closing position relative to its own VWAP predicts today).

**Construction**: RTH-only, OHLC+volume; causal within-day cumulative VWAP; prior_close_vs_vwap = sign(prior day's own RTH close - prior day's own final VWAP); forward return = today's own full RTH-session return (open to close). Both CONTINUATION (still-unresolved pressure carries forward) and REVERSION (a premium/discount relative to consensus that mean-reverts) tested with equal seriousness.

**Result**: development decisively favors REVERSION (p=0.0107, n=774). Validation fades to non-significance but stays correctly (reversion) signed (n=773) — a fade, not a flip.

**Classified MARGINAL for REVERSION** — the program's own well-established "real dev effect, fades in validation" shape, consistent with the recurring cross-cutting texture (v22.31) that MNQ's own directional constructions lean mean-reverting whenever they lean anywhere at all.

Report: `reports/MNQ_PRIOR_CLOSE_VS_VWAP_NEXT_DAY_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_prior_close_vs_vwap_next_day_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.358 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 17 fresh base mechanisms this segment (v22.334, 337-343, 346-351, 353, 355-356, 358) plus 3 cross-instrument replications (v22.345, 352, 357) — 5 MARGINAL, 11 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.359: prior-close-vs-VWAP cross-tested on XAU/USD — NULL, doubly-inconsistent

The prior-close-vs-VWAP next-day construction just tested on MNQ (v22.358, MARGINAL for REVERSION), applied fresh to XAU/USD, built and parameterized independently per Part I Sec 2/22's own cross-asset-independence requirement. Labeled OHLC+volume(broker-specific) per Part I Sec 3.

**Construction**: NY-session-only 1-minute bars; identical construction, own instrument's own zero-volume-day guard.

**Result**: development significant for CONTINUATION (p=0.0373, n=774) — the OPPOSITE direction from MNQ's own decisive REVERSION finding; validation is not significant and leans the opposite way from development (reversion-leaning, n=774) — a genuine sign flip within XAU/USD's own two blocks, not merely a fade.

**Classified NULL** — does not replicate MNQ's own finding, reading as noise rather than a transferable effect; does not alter MNQ's own v22.358 classification, which stands entirely on its own evidence.

Report: `reports/XAUUSD_PRIOR_CLOSE_VS_VWAP_NEXT_DAY_EVIDENCE_GATHERING.md`. Script: `scripts/xauusd_prior_close_vs_vwap_next_day_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.359 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 17 fresh base mechanisms this segment plus 4 cross-instrument replications (v22.345, 352, 357, 359) — 5 MARGINAL, 12 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.360: eighteenth fresh BASE mechanism this segment — Wyckoff Effort-vs-Result — NULL

Continuing the fresh-base-mechanism hunt: Wyckoff's own "Effort vs. Result" concept — does the morning's own net price move (the "result") relative to the volume behind it (the "effort") predict whether the rest of the session continues that move? Genuinely distinct from Kaufman's own morning Efficiency Ratio (v22.201, NULL, a path-length-normalized measure, no volume involved) and from the Initial-Balance-bias screen (v22.52, NULL, which uses which side of the IB midpoint price sits on, not the morning's own net move normalized by volume).

**Construction**: RTH-only, OHLC+volume; morning window = RTH open through 10:30 ET; effort_result_ratio = |morning net move| / (morning volume causally normalized by its own trailing 20-day average), terciled within each block; direction = sign(morning net move); forward return = remainder-of-session. Both LOW-effort/HIGH-result (CONTINUATION — a genuinely efficient, low-resistance move) and HIGH-effort/LOW-result (REVERSAL/EXHAUSTION — churning volume that fails to move price, a classic absorption signature) tested with equal seriousness, both directions tested for each regime.

**Result**: no cell significant in either block, any tercile (dev best p=0.3787; validation best p=0.1220). No discrimination between terciles — all three lean the same (continuation) direction in validation with similar magnitude; development is mixed and inconsistent.

**Classified NULL** — neither the unconditional effect nor the discrimination hypothesis is supported.

Report: `reports/MNQ_EFFORT_VS_RESULT_CONTINUATION_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_effort_vs_result_continuation_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.360 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 18 fresh base mechanisms this segment plus 4 cross-instrument replications — 5 MARGINAL, 13 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.361: consolidated synthesis of the v22.355-360 structural/session sub-phase

Consolidated synthesis of the v22.355-360 structural/session fresh-base-mechanism sub-phase (6 dated entries), mirroring the established checkpoint precedent.

**Tally**: 2 MARGINAL (V-shaped capitulation reversal v22.356, prior-close-vs-VWAP reversion v22.358), 4 NULL (2-day combined level breakout, Wyckoff effort-vs-result, plus the two cross-instrument replications of the MARGINAL findings).

**Central finding**: both MARGINAL candidates this sub-phase show the program's own well-documented "real dev effect, fades in validation" shape, and NEITHER generalizes to XAU/USD — both cross-instrument tests showed a genuine sign flip/inconsistency rather than merely a weaker version of the MNQ finding. A notable pattern is now established across every MARGINAL candidate cross-tested on XAU/USD this entire segment (swing-break retest-hold v22.345, Inside-Outside v22.352, V-shaped reversal v22.357, prior-close-vs-VWAP v22.359) — 4 for 4, none replicate — a stronger, more consistent non-transfer rate than earlier segments of this program, where a minority of candidates (e.g. streak-monotonic-body-reversal) did generalize cross-instrument; suggests this segment's own MARGINAL candidates are more likely instrument-specific noise.

**Segment-level running tally (v22.334 onward)**: 18 fresh base mechanisms plus 4 cross-instrument replications — 5 MARGINAL, 13 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349). Zero two-gate directional passes with surviving tradability; zero formal registrations.

**Next step recommended, not decided**: continue diversifying construction families (level/candlestick/structural all now reasonably well-sampled); consider whether the cross-instrument-replication step remains worth the effort reflexively given the 4-for-4 non-replication rate.

Report: `reports/MNQ_V22_355_360_STRUCTURAL_SEGMENT_SYNTHESIS.md`. RESEARCH_RULES.md bumped to v22.361 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — synthesis, not a hypothesis test. `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.362: nineteenth fresh BASE mechanism this segment — close-vs-VWAP 2-day streak — MARGINAL for REVERSION, consistent with but not sharpening the single-day finding

Continuing the fresh-base-mechanism hunt: a 2-DAY STREAK of the same close-vs-VWAP sign (already tested as a single-day signal, v22.358, MARGINAL for REVERSION) — does requiring the same sign on both of the two immediately preceding days sharpen the already-documented single-day effect? Independently motivated, not a rescue of v22.358's own already-classified result.

**Construction**: reuses the identical causal VWAP computation from v22.358 verbatim; streak = the two immediately preceding days both showing the same close-vs-VWAP sign; forward return = today's own full RTH-session return. Both CONTINUATION (persistent imbalance carries forward) and REVERSION (a larger accumulated premium/discount, more likely to mean-revert) tested with equal seriousness.

**Result**: development decisively favors REVERSION (p=0.0333, n=375 — a weaker p-value than the single-day version's own p=0.0107, on roughly half the sample, so the streak requirement did NOT sharpen the effect). Validation fades to non-significance but stays correctly (reversion) signed (n=390).

**Classified MARGINAL for REVERSION** — consistent in direction and shape with the single-day finding, but persistence does not sharpen it, only reduces sample size. Does not alter v22.358's own classification, which stands on its own evidence.

Report: `reports/MNQ_CLOSE_VS_VWAP_STREAK_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_close_vs_vwap_streak_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.362 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 19 fresh base mechanisms this segment plus 4 cross-instrument replications — 6 MARGINAL, 13 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.363: twentieth fresh BASE mechanism this segment — daily 3-day staircase market structure — NULL

Continuing the fresh-base-mechanism hunt, per the guidance to seek genuinely different construction families: a daily-resolution "staircase" market-structure pattern — three consecutive RTH trading days each setting a strictly higher high AND a strictly higher low than the prior day (a classic discretionary uptrend structure), or the mirror. Genuinely distinct from the already-tested intraday fractal swing-point structure (v19.6, MARGINAL, a bar-level K=3 confirmation, not a daily-bar sequence), the daily close-based streak (v22.137, NULL, tests only the close's own direction), and the 2-day combined level (v22.355, NULL, a static range, not a directional staircase).

**Construction**: daily resolution. Staircase-up = day t's own high/low both strictly higher than day (t-1)'s own, which are both strictly higher than day (t-2)'s own; staircase-down is the mirror. Forward return = the following trading day's own full RTH-session return. Both CONTINUATION (a real, still-developing trend) and REVERSAL/EXHAUSTION (staleness gate — a widely-taught "overextended" discretionary belief) tested with equal seriousness.

**Result**: no cell approaches significance in either block (dev n=309, reversal-leaning; validation n=284, continuation-leaning) — the sign flips entirely between blocks.

**Classified NULL.**

Report: `reports/MNQ_DAILY_STAIRCASE_STRUCTURE_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_daily_staircase_structure_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.363 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 20 fresh base mechanisms this segment plus 4 cross-instrument replications — 6 MARGINAL, 14 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.364: twenty-first fresh BASE mechanism this segment — daily lag-1 return autocorrelation, volume-timing conditioned — MARGINAL

Continuing the fresh-base-mechanism hunt: the simplest possible daily-resolution construction never yet tested on its own in this program — yesterday's own full-session return predicting today's own full-session return (a plain lag-1 daily autocorrelation). Genuinely distinct from the already-tested 3-day streak-continuation screen (v22.137, NULL, requires a streak reaching length 3) and week-over-week return persistence (v22.242, NULL, weekly not daily resolution). Paired with a genuinely fresh conditioning variable: whether yesterday's own volume was concentrated in the AFTERNOON or the MORNING (RTH-open/10:30 ET split).

**Unconditioned result**: development decisively favors REVERSAL (p=0.0067, n=774); validation fades to non-significance but stays correctly signed (n=773) — the program's own well-established "real dev effect, fades in validation" shape.

**Volume-timing conditioned result**: the AFTERNOON-heavy tercile carries essentially all of the development-block signal (p=0.0007) and remains the largest-magnitude, correctly-signed cell in validation (p=0.1860, not individually significant); MORNING-heavy and MID terciles show no consistency in either block.

**Classified MARGINAL for the unconditioned REVERSAL account; the AFTERNOON-heavy conditioning is a modestly encouraging, non-two-gate-passing discrimination** — late-session volume plausibly reflecting genuine conviction that carries overnight before over-extending and reversing. Not escalated to year-by-year replication or robustness work this session.

Report: `reports/MNQ_DAILY_LAG1_RETURN_VOLUME_TIMING_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_daily_lag1_return_volume_timing_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.364 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 21 fresh base mechanisms this segment plus 4 cross-instrument replications — 7 MARGINAL, 14 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.365: year-by-year replication of the AFTERNOON-heavy lag-1 reversal cell — tempered, traces substantially to 2020

Deliberate year-by-year replication check on the AFTERNOON-heavy volume-timing conditioning cell of the daily lag-1 return autocorrelation candidate (v22.364), justified by the established precedent (v19.21, v22.49-50, v22.121, v22.246) of checking a candidate whose own ordering held consistently across both blocks before drawing further conclusions.

**Result**: 4 of 6 years lean reversal (2020, 2021, 2022, 2025), 2 dissent weakly (2023, 2024); only 2020 is individually significant (p=0.0000), and its own effect size (+0.003845) is 3-5x larger than any other year — the pooled development-block significance for this tercile (p=0.0007) traces substantially to 2020 alone, the classic single-year-concentration pattern this program has repeatedly calibrated against (v19.30's own placebo diagnostic).

**Revised interpretation**: the AFTERNOON-heavy discrimination is tempered, not retracted — a real texture worth disclosing (4/6 years correctly signed), but the pooled development significance is not a robust, broadly-reproducible effect; it is substantially a 2020-specific phenomenon. Does not change the overall MARGINAL classification for the unconditioned candidate, but the "modestly encouraging" characterization from v22.364's own primary result is downgraded to a weaker, single-year-driven signal.

Report: `reports/MNQ_DAILY_LAG1_RETURN_VOLUME_TIMING_EVIDENCE_GATHERING.md` (§5 addendum). Script: `scripts/mnq_daily_lag1_afternoon_heavy_replication_by_year.py`. RESEARCH_RULES.md bumped to v22.365 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.366: Roll-spread illiquidity conditioning of the daily lag-1 return candidate — NULL for discrimination

A fresh conditioning of the daily lag-1 return autocorrelation candidate (v22.364, MARGINAL for REVERSAL): yesterday's own DAILY-AGGREGATE Roll-implied illiquidity (the same intraday estimator already validated as a magnitude classifier, v22.290-291, here averaged across an entire trading day for the first time). A genuinely new combination, not a rescue of v22.364's own already-classified result.

**Construction**: reuses the identical intraday Roll-spread estimator (v22.290) and the daily lag-1 construction (v22.364) verbatim; day_roll_illiquidity = the average intraday reading across all RTH bars, terciled. Both HIGH-illiquidity (a mechanical dislocation, more likely to mean-revert) and LOW-illiquidity (genuine, still-unfolding information, more likely to continue) tested with equal seriousness.

**Result**: development leans reversal across all three terciles with no clean discrimination (LOW significant p=0.0460, not HIGH as the illiquidity account would predict most strongly). Validation mostly flips to continuation, except HIGH_illiquidity, which stays correctly signed but not significant (p=0.4347).

**Classified NULL for the discrimination hypothesis** — no tercile clears the two-gate standard, the ordering does not cleanly match either predicted account. Does not alter v22.364's own MARGINAL classification for the unconditioned candidate, which stands on its own evidence.

Report: `reports/MNQ_DAILY_LAG1_ROLL_SPREAD_CONDITIONING_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_daily_lag1_roll_spread_conditioning_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.366 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 22 fresh base mechanisms this segment plus 4 cross-instrument replications, plus multiple conditioning follow-ups — 7 MARGINAL (one tempered by year-by-year), 15 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-11 — v22.367: gap-fill conditioned on prior-day range level — MARGINAL, strongest cell yet but contradicts its own pre-registered account

A fresh cross-day range/gap combination on the already-tested gap-fill candidate (v22.26/43, MARGINAL): conditions on whether YESTERDAY's own RTH session range was COMPRESSED or EXPANDED relative to its own trailing average. Genuinely distinct from every prior gap-fill conditioning variable already tried (overnight efficiency v22.187/200, NULL; gap magnitude v22.123, NULL; overnight illiquidity v22.296, NULL) — none of which used yesterday's own realized range level as the conditioning variable.

**Construction**: reuses the overnight-gap construction from v22.26/43 verbatim. day_range = yesterday's own RTH high-low; range_ratio = day_range / a causal trailing-20-day average range, terciled. Both COMPRESSED-yesterday (thin information, gap more likely to fill) and EXPANDED-yesterday (genuine ongoing information, gap less likely to fill) tested with equal seriousness.

**Result**: the EXPANDED-yesterday tercile shows a decisive development-block FILL/REVERSION effect at 5m/10m (p=0.0280/0.0140) — the strongest single cell found across every conditioning attempt on this candidate family — but this CONTRADICTS the pre-registered EXPANDED-continuation account, which predicted gap-and-go, not fill. COMPRESSED and MID show nothing. Validation is mixed (5m wrong-signed, 10m/15m correctly signed) with no significance anywhere.

**Classified MARGINAL** — a real, decisive development-block effect that does not survive validation and actively contradicts its own pre-registered discrimination hypothesis rather than confirming it. Genuinely informative: whatever drives the EXPANDED-day gap's own stronger fill tendency in development, it is not the "genuine information continues" account this screen set out to test. Does not alter v22.26's own pooled MARGINAL classification for the underlying candidate, which stands unchanged.

Report: `reports/MNQ_GAP_FILL_PRIOR_RANGE_CONDITIONING_EVIDENCE_GATHERING.md`. Script: `scripts/mnq_gap_fill_prior_range_conditioning_evidence_gathering.py`. RESEARCH_RULES.md bumped to v22.367 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Segment tally, updated**: 23 fresh base mechanisms/conditioning screens this segment plus 4 cross-instrument replications — 8 MARGINAL, 15 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349).

**Next**: continue autonomous Track B hunting with further genuinely fresh, well-motivated OHLC(+volume) mechanism screens per the standing "never stop" instruction.

## 2026-09-12 — v22.368: consolidated synthesis of the v22.358-367 daily/cross-day sub-phase

Consolidated synthesis of the v22.358-367 daily/cross-day fresh-base-mechanism sub-phase, mirroring the established checkpoint precedent.

**Tally**: 4 MARGINAL (prior-close-vs-VWAP reversion, its own 2-day streak, daily lag-1 reversal, gap-fill/prior-range conditioning), 5 NULL (XAU/USD cross-test, Wyckoff effort-vs-result, daily staircase, Roll-spread conditioning, plus the tempered year-by-year replication).

**Central findings**: two independent daily-resolution constructions (prior-close-vs-VWAP, plain lag-1 return autocorrelation) both show a real development-block REVERSION effect that fades in validation — the same shape now documented at intraday, session, and full-daily resolution, confirming MNQ's own mean-reverting texture (v22.31) at a fourth timescale.

**A new, broader methodological finding**: every conditioning attempt this sub-phase either found no discrimination or found the OPPOSITE ordering from its own pre-registered account (volume-timing traces to 2020 alone; Roll-spread shows no clean ordering; gap-fill/prior-range's own strongest cell contradicts its own continuation prediction) — theory-motivated conditioning variables in this program very rarely confirm their own a priori mechanism even when they do surface a real development-block effect.

**A useful negative result on streak/persistence requirements generally**: the 2-day streak version of close-vs-VWAP did not sharpen the single-day finding, consistent with several other streak-vs-single-observation pairs this program has tested (Doji cluster vs. single, gap streak vs. single) — persistence requirements consistently reduce power without adding discrimination.

**Segment-level running tally (v22.334 onward)**: 23 fresh base mechanisms/conditioning screens plus 4 cross-instrument replications — 8 MARGINAL, 15 NULL, 1 statistical-existence-PROMISING-but-cost-REJECTED (Tweezer, v22.349). Zero two-gate directional passes with surviving tradability; zero formal registrations.

Report: `reports/MNQ_V22_358_367_DAILY_CROSSDAY_SEGMENT_SYNTHESIS.md`. RESEARCH_RULES.md bumped to v22.368 with full revision-log row. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — synthesis, not a hypothesis test. `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched throughout.

**Next**: continue autonomous Track B hunting, considering order-flow-proxy sequences using the already-validated VPIN/BVC infrastructure in genuinely new sequence shapes, per the standing "never stop" instruction.

## 2026-09-12 — v22.394: Second XAU/USD screen, conditional-directional-probability objective

Continuing the autonomous, indefinite Track B hunt under the owner's own refined objective (v22.385): measure conditional directional probability, not a trading strategy.

**Screen**: XAU/USD daily lag-1 return continuation (yesterday's own NY-session return predicting today's own NY-session return) — the simplest possible daily-resolution construction never yet tested on gold. Mirrors MNQ's own already-tested identical construction (v22.364, MARGINAL, decisive dev-block REVERSAL at p=0.0067).

**Result**: P(continuation) sits within 1-2 points of exactly 50% in both blocks (dev 0.506 p=0.7147; validation 0.491 p=0.6153) and every individual year 2020-2025 (range 0.486-0.541). Classified NULL — a genuinely informative cross-instrument non-replication; MNQ's own dev p=0.0067 vs. XAU's dev p=0.7147, an order of magnitude apart.

**Nine consecutive screens under the new methodology (7 MNQ, 2 XAU/USD): all NULL/MARGINAL, one no-longer-relevant reclassification (`XAUUSD_ARLB1` → ARTIFACT, v22.373).** No directional edge (P(direction) meaningfully and robustly above 50%) yet found. Continuing per the standing "never stop until you find something" instruction — next screen alternates back to MNQ.

Full pytest suite reconfirmed 274 passed. `MNQ_CAA1` frozen; `XAUUSD_ARLB1` ARTIFACT — neither touched.

## 2026-09-12 — v22.395: Tenth screen, MNQ overnight half-alignment, conditional-directional-probability objective

**Screen**: does the overnight session's own FIRST HALF (16:00 ET-midnight) carry directional momentum into its own SECOND HALF (midnight-09:30 ET RTH open)? First screen to split the overnight session itself into two sub-windows.

**Result**: P(continuation) at chance throughout (0.463-0.518, no cell significant) — but mean signed return significant in BOTH blocks with OPPOSITE signs (dev -0.000514 p=0.0147; validation +0.000427 p=0.0160). Classified NULL for sign instability, matching the v19.20/v22.377 precedent shape. A genuinely instructive probability/magnitude divergence for the new methodology.

**Ten consecutive screens under the new methodology (8 MNQ, 2 XAU/USD): all NULL/MARGINAL.** No directional edge found yet. Continuing per "never stop until you find something" — next screen alternates to XAU/USD.

Full pytest suite reconfirmed 274 passed. `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1` frozen; `XAUUSD_ARLB1` ARTIFACT — none touched.

## 2026-09-12 — v22.396: Eleventh screen, XAU/USD London half-alignment, conditional-directional-probability objective

**Screen**: mirrors MNQ's own overnight half-alignment screen (v22.395, NULL for sign instability) — does London session's own first half (08:00-11:59 local) carry directional momentum into the second half (12:00-15:59 local)? Splits a single session, no session-label combination, so no causal-safety verification needed.

**Result**: clean, decisive NULL — both probability (0.457-0.541 across all years) and mean-return metrics sit at chance in both blocks, no sign instability at all (unlike the MNQ analogue). Contrasts informatively: London's own deep, continuous liquidity shows no internal momentum-transfer tendency.

**Eleven consecutive screens under the new methodology (8 MNQ, 3 XAU/USD): all NULL/MARGINAL.** No directional edge found yet. Continuing per "never stop until you find something" — next screen alternates back to MNQ.

Full pytest suite reconfirmed 274 passed. `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1` frozen; `XAUUSD_ARLB1` ARTIFACT — none touched.
