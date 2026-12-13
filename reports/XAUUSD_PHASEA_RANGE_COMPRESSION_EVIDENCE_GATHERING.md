# XAU/USD — Range Compression → Directional Break — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Track:** XAU/USD — fourth Discovery-phase screen under the current active program.
**Data layer:** pure OHLC (Part I §3) — plus a volume-based *staleness filter only* (see §2; not used as a magnitude/level predictor, consistent with this feed's own disclosed volume limitation).
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_phaseA_range_compression_evidence_gathering.py`

## 1. Motivation

Genuinely distinct construction from the track's first three screens: a multi-bar volatility-contraction regime (a rolling range statistic), and whether the eventual break out of it is informative about direction. Mirrors the shape of MNQ's own fourth Phase A screen (range compression, MARGINAL — development leaned "fade the breakout" significantly, validation fully sign-flipped).

**Mechanism / named loser (Part II §II.6):** a compressed range plausibly reflects genuine indecision/balance — a break out of it is a plausible signal one side has begun to win, with range-bound mean-reversion traders the structurally wrong-footed counterparty. Tested without assuming a break is informative at all.

## 2. A significant data-quality catch, disclosed before any result was trusted

**The first run produced a degenerate result**: the bottom-decile compression-ratio threshold came out to exactly 0.0000. Investigation found that **16% of all NY-session 5-minute bars have an exactly-zero 15-bar high-low range** — not genuine low-volatility trading, but stale/frozen-quote periods (verified: e.g., New Year's Day 2020, where price and volume are frozen for hours, `volume=0.0` throughout). Because these dead-quote periods vastly outnumber the intended 10% "compression" threshold, the entire first-run sample was contaminated by feed artifacts rather than genuine market compression.

**Fix (a genuine bug fix caught before any result was reported, not a post-hoc rescue — consistent with this session's own standing practice on every other construction bug this cycle)**: the compression window is required to contain nonzero total volume before it is eligible to be classified "compressed." This is a legitimate staleness/liquidity filter, not a use of volume as a magnitude predictor (the feed's own disclosed volume limitation, Part I §3, concerns using volume *levels* to predict outcomes — using zero-volume as a basic "did any trading actually happen" filter is a different, much weaker and defensible use). After the fix, the threshold becomes a genuine 1.9072, and the compression-event count rises roughly 7-fold (174→1,207 in development, 180→1,077 in validation) as the stale-quote artifacts are excluded.

**This is a reusable methodological finding for the whole XAU/USD track**: any future screen using a "narrowest range" or "bottom-decile volatility" selection on this feed should apply the same staleness check. Screens 1–3 (extreme-move z-score, streak persistence, rejection candle) were checked and are not vulnerable to the same degenerate-selection failure mode — a flat/stale bar registers as a zero return (screen 1, not extreme), a direction-reset (screen 2, breaks a streak rather than extending it), or is already excluded by an existing `range > 0` guard (screen 3) — so their own results stand as reported.

## 3. Construction (post-fix)

Same NY-session 5-minute bars as the track's prior screens. Trailing 15-bar (75-minute) high-low range as a fraction of a causal, shifted 2,000-bar average bar-range (the rolling-window convention established in screen 1). Bottom-decile ratio, restricted to windows with nonzero volume, = "compression." Next bar's own close breaking the 15-bar high/low defines the event. Forward 5/10/15-minute return signed onto the break's own direction. Same dev 2020–2022 / validation 2023–2025 split.

## 4. Results

| Block | Horizon | n | mean signed ret | Interpretation | p |
|---|---|---|---|---|---|
| Dev | 5m | 1,207 | +0.000028 | confirms (weak) | 0.2733 |
| Dev | 10m | 1,207 | +0.000015 | confirms (weak) | 0.5927 |
| Dev | 15m | 1,207 | +0.000004 | confirms (weak) | 0.9133 |
| Val | 5m | 1,077 | -0.000001 | contradicts (~0) | 0.8473 |
| Val | 10m | 1,077 | +0.000027 | confirms (weak) | 0.4993 |
| Val | 15m | 1,077 | +0.000024 | confirms (weak) | 0.5667 |

## 5. Interpretation

No cell reaches significance in either block, on a genuinely well-powered, non-degenerate sample (n>1,000 per block). Development leans weakly toward confirming the break's own direction; validation is essentially flat at 5m and weakly confirms at longer horizons. This is a clean null, unlike MNQ's own parallel screen (which had a real, if non-replicating, development-block "fade" effect).

**Classification: NULL.**

## 6. Session status

**Four Discovery-phase screens now run on the XAU/USD track**: three MARGINAL (extreme-move reversal, streak persistence, rejection candle), one NULL (this one, after a genuine data-quality fix). The staleness-filter finding is the more broadly valuable output of this specific screen, independent of its own NULL market-behavior result.
