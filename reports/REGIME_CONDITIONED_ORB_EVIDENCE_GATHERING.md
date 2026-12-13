# Evidence-Gathering: Higher-Timeframe (Daily ADX) Trend Regime Gating Lower-Timeframe (30min) ORB Execution — Clean Null

**Owner-directed multi-timeframe research design**: a higher-timeframe mechanism (daily trend-regime, via
Wilder's ADX) establishing context, with a lower-timeframe rule (30-minute Opening Range Breakout — already
tested unconditionally and found null across every window length in `torb_evidence_gathering.py` and
`unconventional_timeframe_sweep.py`) used only for execution. Discovery timeframe (daily regime) and execution
timeframe (intraday breakout) are deliberately different, per the owner's own explicit research-design request.

## 1. The claim and construction

Mechanism (0.6): breakout continuation should be more reliable in a trending regime (directional order flow
more likely to persist through the session) than in a choppy/range-bound regime (breakouts more likely to be
faded by range-bound participants) — a real, long-standing practitioner heuristic (trade breakouts *with* the
higher-timeframe trend), tested directly rather than assumed. Reused `engine/features/adx.py` (Wilder's ADX,
already implemented and verified for Hypothesis D — not rebuilt, per 0.11). Regime thresholds are Wilder's own
standard textbook values (ADX>25 = trending, ADX<20 = non-trending), not fitted to this data. ADX computed on
daily bars, **lagged by one day** so today's intraday trade is gated only by yesterday's already-known
close-of-day reading — no lookahead into the still-unfolding session.

## 2. Results

**Unconditional baseline** (consistency check against yesterday's already-known result): n=1018, mean=−1.59pt,
p=0.714 — matches the prior null finding, confirming the construction is consistent.

**Check 1 (trending regime, ADX>25)**: n=397, mean=**−6.26pt**, p=0.420.

**Check 2 (choppy regime, ADX<20)**: n=410, mean=**+4.07pt**, p=0.543.

**Check 3 (direct difference, trending minus choppy — the actual regime-conditioning claim)**: −10.32pt,
p=0.303, CI=[−30.14, +9.43]. **Wrong-signed relative to the hypothesis** — trending days underperform choppy
days in this data, the opposite of what "breakouts work better in trends" predicts, though not statistically
significant either way.

**Check 4 (regime breakdown, trending subset)**: only 2020 is individually significant (mean=−23.64pt,
p=0.046) — strongly negative, again wrong-signed, and consistent with the now well-established pattern in
this project's own data of 2020's COVID-crash volatility dominating any subset cut (weekend gap, DAX
spillover, HYG/IEF credit proxy all showed the same signature). 2021/2022/2023 are all flat.

## 3. Disposition

**Closed. The higher-timeframe trend-regime filter does not rescue the ORB mechanism.** Both regime subsets
remain individually null, the direct difference test is null and wrong-signed, and the only significant
sub-result is both wrong-signed and attributable to the single most volatile year in the corpus rather than a
generalizable regime effect. This is a genuine, honestly-executed multi-timeframe research design (higher-
timeframe context, lower-timeframe execution) per the owner's own requested structure — it came back negative,
which is itself useful: this particular combination (ADX trend-regime + ORB breakout) is not where MNQ's edge
lives, at least not in this form. No variant-budget cost (Discovery-phase, regime-conditioning follow-up on an
already-tested mechanism, per 0.19 logged as its own distinct variant rather than folded into the original
unconditional test).
