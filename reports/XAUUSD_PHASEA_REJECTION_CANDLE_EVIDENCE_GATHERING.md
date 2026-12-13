# XAU/USD — Rejection Candle Structure — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Track:** XAU/USD — third Discovery-phase screen under the current active program.
**Data layer:** pure OHLC (Part I §3)
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget (XAU/USD-OHLC ledger, 0/60 used).
**Script:** `scripts/xauusd_phaseA_rejection_candle_evidence_gathering.py`

## 1. Motivation

Genuinely distinct construction from the track's first two screens (magnitude z-score, streak-length persistence): a single bar's own intrabar wick/body geometry, not a rolling statistic. Mirrors the shape of MNQ's own third Phase A screen (rejection candle, a clean NULL with no development-block signal at all) but built fresh on XAU/USD's own data.

**Mechanism / named loser (Part II §II.6):** a rejection candle is a plausible signature of a failed aggressive push — traders who entered in the direction of the wick (chasing the intrabar extreme) are underwater and a structurally forced/slow counterparty once the bar closes against them. Tests whether price genuinely continues in the rejection's own implied direction vs. no effect, neither assumed.

## 2. Construction

Same NY-session 5-minute bars as the track's prior two screens. Bullish rejection: lower-wick ratio ≥0.6 of range, body ratio ≤0.3. Bearish rejection: mirror image on the upper wick. Forward 5/10/15-minute return signed onto the rejection's own implied direction. Same dev 2020–2022 / validation 2023–2025 split.

## 3. Results

| Block | Horizon | n | mean signed ret | Interpretation | p |
|---|---|---|---|---|---|
| Dev | 5m | 13,103 | -0.000020 | contradicts (continuation) | 0.0200 |
| Dev | 10m | 13,103 | -0.000036 | contradicts (continuation) | 0.0033 |
| Dev | 15m | 13,103 | -0.000033 | contradicts (continuation) | 0.0140 |
| Val | 5m | 13,180 | -0.000003 | contradicts (weak) | 0.7060 |
| Val | 10m | 13,180 | +0.000010 | confirms (weak) | 0.3227 |
| Val | 15m | 13,179 | +0.000013 | confirms (weak) | 0.3140 |

## 4. Interpretation

**Development shows a real, significant effect at all three horizons (p=0.02, 0.003, 0.014)** — and the sign *contradicts* the classic pin-bar-reversal prediction: rejection candles are followed by *continuation* in the wick's own extreme direction, not a reversal back through it. Validation shows no significance anywhere, with the sign flipping to weakly "confirms" (reversal) at the two longer horizons.

**This is a genuine divergence from MNQ's own parallel screen.** MNQ's rejection-candle test (v19.3) was a clean NULL from the start — no development-block signal to speak of. XAU/USD shows a real, well-powered (n>13,000) development effect here, even though it fades in validation exactly like the track's first two screens. This is the first point in the XAU/USD track's own record where its result *qualitatively differs* from the corresponding MNQ construction, rather than closely mirroring it — worth noting for the record, though not itself evidence of anything (Part I §22, no cross-instrument inference).

**Classification: MARGINAL.** Real development evidence, insufficient for SUPPORTED once validation is honestly checked. Not escalated.

## 5. Session status

**Three Discovery-phase screens now run on the XAU/USD track**, all MARGINAL. Two (extreme-move reversal, streak persistence) closely mirror MNQ's own shape; this one (rejection candle) diverges from MNQ's own parallel result at the development stage while still fading in validation. Natural next step: range compression/expansion, per Part I §25's own XAU/USD research order.
