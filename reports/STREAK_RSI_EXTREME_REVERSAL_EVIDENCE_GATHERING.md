# Evidence-Gathering: Adding an RSI(14)-Extreme Confirmation to H_XXXXX's Own Near-Miss Streak-Reversal Signal — A Construction Incompatibility, Not a Statistical Null

**Not a pre-registered hypothesis test. No variant-budget cost.** Inspired by (not a reimplementation of) the `video_transcripts/` catalog's own Catalog Entry 5 ("Reversal swing trade": 3-days-same-direction + RSI extreme, `reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` line 265) — a daily/swing RSI-extreme-reversal setup requiring day 3 of a same-direction streak specifically, matching Hypothesis XXXXX's own already-established ≥3-day threshold exactly. Directly motivated by GGGGGGG's own already-productive precedent this session (combining an already-near-miss signal with an additional confirming filter).

Novelty confirmed distinct from: H_XXXXX (streak ≥3 alone, no RSI condition — a correctly-signed near-miss, NOT SUPPORTED); H_E (streak + a 10-day-HIGH threshold, not RSI); H_O (intraday 5-minute RSI(14,5m), no multi-day streak precondition); and every other closed RSI-extreme-family member (B/C/G/L), none of which combines a daily RSI(14) with a multi-day close-streak precondition.

## Design

Reused H_XXXXX's own already-verified streak construction verbatim (`build_streak_panel`). Added a daily RSI(14), computed causally on daily closes (`engine.features.rsi`), read as of the streak's own final day (D-1, fully known before day D's own RTH open). Filter: streak length ≥3 AND RSI aligned with the streak's own direction reaches an extreme (up-streak confirmed by RSI≥80; down-streak confirmed by RSI≤20) — matching Entry 5's own explicit combined condition.

## Result

`scripts/streak_rsi_extreme_reversal_evidence_gathering.py`, dev block only (2020-2023), n=1,031 trading days. Of 242 qualifying ≥3-day-streak days (matching H_XXXXX's own dev-block population), **zero co-occur with an RSI≥80/≤20 reading** — not a small or underpowered subset, an empty one.

**Directly checked why, via the RSI distribution at streak-end days**: up-streak RSI readings range up to a maximum of 79.84 across the entire 4-year dev block (never once reaching 80); down-streak RSI readings bottom out at a minimum of 23.15 (never once reaching 20). **RSI(14)'s own smoothing window is structurally, definitionally incompatible with reaching an extreme reading off a bare 3-day streak** — a 14-period average needs several weeks of sustained one-sided momentum to push to 80+/20-, far more than 3 days can supply on its own, even at MNQ's own realized daily volatility.

## Interpretation

This is a genuine, decisive negative — not a statistical null, a construction incompatibility. The video source's own two conditions ("day 3 of a streak" and "RSI reaches an extreme"), taken together exactly as stated, essentially never co-occur at daily MNQ resolution with the standard RSI(14) period. Combining them adds no information because the joint event practically never happens; H_XXXXX's own already-tested unconditioned streak population remains the only tested version of this idea. A shorter-period RSI matched to the 3-day timescale itself (e.g. RSI(3) or RSI(5), rather than the standard 14) is named as a legitimate, genuinely distinct future candidate — not pursued here, since re-deriving a "matching" period after seeing this specific result would risk exactly the kind of post-hoc parameter search RESEARCH_RULES.md 0.7 exists to prevent.

## Disposition

Closed. **MNQ variant budget unaffected: 191 of 205 used, 14 remaining.**
