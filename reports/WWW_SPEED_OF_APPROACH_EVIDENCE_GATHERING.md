# Evidence-Gathering: Speed-of-Approach as a Conditioning Filter on H_WWW's Own Bollinger Reversion Signal — Escalated to Formal Hypothesis KKKKKKK

**Not itself a pre-registered hypothesis test (Discovery-phase, RESEARCH_RULES.md 0.15/0.20). No variant-budget cost for this screen.** Directly inspired by (not a reimplementation of) the `video_transcripts/` catalog's own repeatedly-restated "speed-of-approach" claim (`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md`, videos 41/45/61/65): "the faster something gets to one of our levels, the better chance it is of reversing off that level." Reused H_WWW's own already-frozen Bollinger-touch construction verbatim — this project's strongest raw dev-block signal in the small-stop/1-minute family (Gate 1 PASS p=0.0010; Gate 2 missed the 0.5pt materiality floor by only 0.007pt) — adding one new conditioning variable: the net 5-minute price displacement immediately preceding the touch, as a direct proxy for "speed."

## Result

`scripts/www_speed_of_approach_evidence_gathering.py`. n=14,149 (exactly matching H_WWW's own dev population — a self-consistency check confirming the reused construction). Unconditioned: mean=+0.2590pt, p=0.0016 (matches H_WWW's own already-published +0.259pt).

| Subset | n | mean pts | p | win rate |
|---|---|---|---|---|
| SLOW approach (bottom tercile) | 4,867 | +0.0701 | 0.3936 | 11.0% |
| FAST approach (top tercile) | 4,748 | **+0.6175** | **0.0020** | 10.4% |

**The FAST-approach subset clears the 0.5pt materiality floor decisively** — the first time this signal family's own fast-approach-filtered construction has passed BOTH the significance and materiality gates on the dev block, exceeding even XXX's own already-strong near-miss (+0.4928pt, which missed the floor by only 0.007pt). The SLOW-approach subset shows essentially nothing (mean=+0.07pt, p=0.39), confirming the mechanism: the reversion edge concentrates specifically in fast, sharp approaches, not slow grinds into the same nominal band level.

**Year-by-year on the fast-approach subset**: 2020 n=1,023 mean=+0.60pt p=0.152; 2021 n=892 mean=+0.53pt p=0.235; 2022 n=1,885 mean=+1.05pt p=0.004 (strongest); 2023 n=948 mean=−0.13pt p=0.664 (weak, wrong-signed). Three of four years lean positive — a materially more distributed pattern than several other closed candidates this session whose own near-miss traced to a single anomalous year, though not perfectly uniform (disclosed, not glossed over).

## Escalation

Given this is the strongest dev-block result this signal family (or arguably this entire multi-round Discovery exploration since GGGGGGG) has produced — passing both dev gates decisively rather than falling short — this is escalated to a formally pre-registered trial: **Hypothesis KKKKKKK**, `reports/PHASE5_HYPOTHESIS_KKKKKKK_PREREGISTRATION.md`. The tercile threshold (speed ≥ 22.0000pt) is frozen from this dev-block screen and will be applied unchanged to the genuinely blind 2024 validation block.

## Disposition

Escalated to formal Phase 5 pre-registration (Hypothesis KKKKKKK), not itself logged against the variant budget as a separate trial (the formal trial's own logging happens in KKKKKKK's own test script).
