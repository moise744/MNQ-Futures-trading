# Phase 5 — Hypothesis KKKKKKK Pre-Registration: 1-Minute Bollinger Reversion, Filtered to FAST-Approach Touches Only

**Status: PRE-REGISTERED, BEFORE THE VALIDATION-BLOCK RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_kkkkkkk_www_fast_approach_bollinger.py` is run past Gate 2. The dev-block result
was already examined during a Discovery-phase free screen (`scripts/www_speed_of_approach_evidence_gathering.py`,
`reports/WWW_SPEED_OF_APPROACH_EVIDENCE_GATHERING.md`) — explicitly permitted under RESEARCH_RULES.md 0.20 — but the
2024 validation block has NOT been touched and remains genuinely blind.

## Mechanism (RESEARCH_RULES.md 0.6)

Directly inspired by (not a reimplementation of) the `video_transcripts/` catalog's own repeatedly-restated
"speed-of-approach" claim (`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md`, videos 41/45/61/65): "the faster
something gets to one of our levels, the better chance it is of reversing off that level." A fast, sharp move
into a level is more likely to represent a genuine short-term overextension — late, momentum-chasing
participants pushing price an unsustainable distance in a short window — than the same nominal level reached
via a slow grind, which is more consistent with a genuine, information-driven repricing a naive reversion bet
would be fighting. Named loser: a trader fading ANY Bollinger touch uniformly, without distinguishing a sharp
overextension from a slow, genuinely justified drift into the same nominal band level.

## Construction

Reuses Hypothesis WWW's own exact, already-frozen signal/entry/stop/hold logic verbatim (RESEARCH_RULES.md 0.11):
20-period, 2-standard-deviation Bollinger Band touch on 1-minute RTH bars, fade direction, band-derived tight
stop (the touch bar's own opposite extreme), 10-minute hold, RTH-only, genuinely sequential from the start
(no overlapping positions). The ONLY new element: restricted to touches whose own preceding 5-minute net price
displacement (`speed = |close[i] - close[i-5]|`, a strictly causal quantity fully known at the touch bar
itself) falls in the TOP TERCILE of the dev block's own distribution — the tercile boundary is frozen from
DEV-BLOCK DATA ONLY (matching the WWW→XXX→KKK precedent already established in this signal family) and applied
UNCHANGED to the validation block, never re-derived from validation data.

**Frozen threshold**: speed ≥ 22.0000 points (the dev block's own top-tercile cutoff, computed once from
2020-2023 data and never recomputed).

## Decision Rule (frozen, three gates)

- **Gate 1** (dev block, 2020-2023): mean trade return > 0 and p < 0.05 (one-sample t-test, matching this
  signal family's own established convention). Already known from Discovery: PASS (mean=+0.6175pt, p=0.0020,
  n=4,748).
- **Gate 2** (dev block materiality floor): mean trade return > 0.5pt (this signal-frequency class's own
  established floor, matching WWW/XXX/SSS). Already known from Discovery: PASS (+0.6175pt clears 0.5pt).
- **Gate 3** (validation block, 2024, genuinely blind, frozen dev threshold applied unchanged): mean trade
  return > 0 and p < 0.05. **NOT yet computed — this is the genuinely blind test this pre-registration exists
  to protect.**

**Overall decision**: SUPPORTED only if all three gates pass. If Gate 3 fails, NOT SUPPORTED — no threshold,
lookback window, or tercile cut may be adjusted in response (RESEARCH_RULES.md 0.7/0.20).

## Novelty (RESEARCH_RULES.md 0.22)

Genuinely distinct from every already-closed WWW-family follow-up: XXX (isolates STOP WIDTH via an ATR-scaled
stop, not approach speed); KKKKK/AAAAAAA/BBBBBBB/GGGGGGG (entirely different underlying signals — VIX/GEX/VXN
regime filters on different base constructions, not a price-velocity measure derived from a Bollinger touch's
own immediate approach). This is the first hypothesis in this project's history to condition WWW's own signal
on the SPEED at which price reaches the band, rather than on an external macro/volatility predictor.

## Disclosed year-by-year context from the Discovery-phase screen (not itself a gate)

Fast-approach subset, by year (dev block): 2020 n=1,023 mean=+0.60pt p=0.152; 2021 n=892 mean=+0.53pt p=0.235;
2022 n=1,885 mean=+1.05pt p=0.004 (the strongest year); 2023 n=948 mean=−0.13pt p=0.664 (weak, wrong-signed).
Three of four years lean positive; 2022 dominates the magnitude but is not the ONLY positive year (unlike
several other closed candidates this session whose own near-miss traced to a single anomalous year) —
disclosed honestly as a real, not-yet-resolved robustness question, not glossed over. The already-established
finding that 2022 was the dev block's own only genuine bear-market year (`DISCOVERY_2022_REGIME_CHARACTERIZATION.md`)
is a plausible, undecided contributing factor, not chased further in this same trial per RESEARCH_RULES.md 0.7.
