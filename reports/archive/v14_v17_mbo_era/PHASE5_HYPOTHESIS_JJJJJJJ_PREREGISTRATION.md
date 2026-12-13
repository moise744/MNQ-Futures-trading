# Phase 5 — Hypothesis JJJJJJJ Pre-Registration: 1-Minute EMA Pullback Trend Continuation

**Sourced from `reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` catalog entry 1** (videos 1-3, the hosts' own
stated highest-conviction setup): a fixed 5-EMA stack (9, 15, 30, 65, 200 — "in order of strength"); when
trending, wait for a pullback to the 9 or 15 EMA to enter in the trend direction, hold ("ride it until the
cows come home") until the trend structurally breaks.

## 1. Novelty (RESEARCH_RULES.md 0.22)

Genuinely distinct in horizon and construction from the already-closed Hypothesis A/D (20-day breakout, daily
bars) and Hypothesis N (63/126/252-day sign-based continuation, long-lookback daily) — this is a specific
intraday (1-minute) EMA-pullback-and-resume signal, never before tested by this project. Confirmed via full
`reports/`/`scripts/` search: no prior construction uses a 5-EMA stack ordering as a trend filter combined
with a pullback-and-resume entry.

## 2. Discovery-phase disclosure (RESEARCH_RULES.md 0.20's explicit allowance)

The dev-block (2020-2023) result for this exact construction was already observed during a free Discovery-
phase screen (`scripts/ema_pullback_trend_continuation_evidence_gathering.py`): n=5,886 genuinely sequential
trades, naive t-test mean=+0.7379pt, p=0.0142, win rate 24.3% (a low win rate consistent with a trend-
following, structural-exit design — larger average winners than losers, not a symmetric-target construction).
Confirmed with the project's own standard `block_bootstrap_mean` tool (block_size=1 and block_size=5, both
independently): p=0.0116–0.0136, CI excludes zero comfortably. **This dev-block observation is disclosed
openly, per 0.20 — it does not disqualify formal pre-registration, since the decision rule and its threshold
were fixed BEFORE this trial script ever touches 2024 validation data, which has never been examined.**

## 3. Operationalization (a principled, disclosed simplification — the source's own exit rule is a "visually
drawn trendline," not a precise number)

- **Trend** = the EMA stack's own ordering: uptrend if EMA9 > EMA15 > EMA30 > EMA65 > EMA200; downtrend if
  reversed. The hosts' own explicit "in order of strength" framing, operationalized directly.
- **Entry** = a pullback bar's low (uptrend) / high (downtrend) touches the 9 or 15 EMA, followed by the NEXT
  bar closing back beyond that touched EMA in the trend direction (a genuine touch-and-resume, not merely any
  touch). Entry price = the confirmation bar's own close.
- **Stop** = the pullback bar's own extreme — the level being defended, a natural mechanism-derived stop, not
  an arbitrary point value.
- **Exit** = the first subsequent bar whose close breaks the mid-stack trend structure (closes on the wrong
  side of the 30 EMA — deliberately the middle of the stack, not the shortest EMAs the pullback itself
  touches, nor the longest EMA that would rarely trigger), or the RTH close as a same-day backstop (no
  overnight carry, matching this project's established convention for every candidate tested this session).
- RTH-only (09:30–16:00 ET), genuinely sequential (no overlapping positions), same-day only.

## 4. Materiality floor — principled, not reverse-engineered from this result

**0.5 points, matching this project's own already-established precedent for the small-stop/1-minute
construction family** (Hypotheses SSS, WWW, and siblings — `MATERIALITY_FLOOR = 0.5` in
`phase5_hypothesis_sss_1min_volatility_expansion.py` and `phase5_hypothesis_www_bollinger_1min_reversion.py`),
**not** the 2.0-point floor used elsewhere this session for once-daily-or-rarer signals. This choice is
justified by signal frequency (~1,470 qualifying trades/year on the dev block, ≈5–6/day — a genuinely liquid,
frequent signal, structurally closer to the SSS/WWW family than to a once-per-day candidate like the already-
disclosed, not-escalated pre-market box breakout) and was the same threshold that would have been chosen for
this construction independent of having already seen its own result — it is the pre-existing convention this
project already uses for signals of this frequency, not a number chosen to flatter +0.74pt.

## 5. Decision rule (frozen, matching the WWW/SSS gate structure exactly)

- **Gate 1** (dev 2020-2023): `block_bootstrap_mean` on the trade-return series, predicted POSITIVE
  (continuation, not reversion), p<0.05.
- **Gate 2** (dev cost floor): dev-block mean > 0.5pt.
- **Gate 3** (validation 2024, reached only if both dev gates pass): the identical, frozen construction
  applied to 2024 — genuinely blind, never touched by the Discovery-phase screen above — must independently
  clear both p<0.05 (predicted positive) and mean > 0.5pt.
- **Overall SUPPORTED only if all three gates pass.** Nothing about the construction (EMA spans, structural-
  exit EMA, materiality floor) may be adjusted after this point (RESEARCH_RULES.md 0.7/0.20).

## 6. What this does not affect

Does not reopen or touch Hypothesis A's, D's, or N's own frozen dispositions (RESEARCH_RULES.md 0.7/0.22 — a
genuinely distinct construction, not a re-test). The already-disclosed, not-escalated pre-market box breakout
near-miss (`PREMARKET_BOX_BREAKOUT_EVIDENCE_GATHERING.md`) remains a separate, unconverted candidate.
