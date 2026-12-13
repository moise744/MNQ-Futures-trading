# OHLC-Based Technical Edge Discovery Program — MNQ Phase E, First Screen: Multi-Timeframe Structure (HTF Trend + LTF Pullback)

**RESEARCH_RULES.md v19.15, Part I §25 Phase E (multi-timeframe — higher-timeframe structure with lower-timeframe
confirmation). Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.** The
program's first Phase E candidate, following Phase A–D (13 screens, all closed). Genuinely distinct from every
prior screen: uses a 15-minute higher-timeframe (HTF) trend context together with a 1-minute lower-timeframe
(LTF) pullback entry signal — the classic multi-timeframe alignment idea named in Part I §5/§25.

## Mechanism, named loser (Part II §II.6), staleness gate applied explicitly (Part II §II.7)

Buying pullbacks in an established uptrend / selling rallies in an established downtrend is one of the most
widely taught technical-analysis prescriptions — **this screen is explicitly flagged with the staleness gate
before any result was seen**, since a positive finding here would need unusually strong justification given how
well-known the idea is. Named loser, if real: late trend-followers entering purely on lower-timeframe noise
without the higher-TF context would be the structurally uninformed counterparty systematically avoided by this
alignment.

## Construction

`scripts/mnq_phaseE_multitimeframe_evidence_gathering.py`. RTH-only, pure OHLC. HTF context: RTH 1-minute bars
resampled to 15-minute bars per trading day (label="right", i.e. a bar is only "known" as of its own actual
close time — a genuine no-lookahead fix caught and corrected before running, since the default resample
labeling would have falsely made a 15-minute bar's own close appear known at the *start* of its own window).
HTF context is UP if the most recently closed 15m bar's own close > the closed 15m bar before it, DOWN is the
mirror image. LTF entry: the first 1-minute bar, within an established non-zero HTF context, whose own
directional bar reverses the immediately preceding 1-minute bar's own direction (a naive single-bar pullback).
Forward 5/10/15-minute return signed onto the HTF context's own direction. Same dev 2020-2022 / validation
2023-2025 split. A very high-frequency signal — 286,751 total entries across the full period (roughly 48% of
all RTH bars), since the underlying pullback condition (opposite direction from the immediately preceding bar)
is common by construction.

## Result — a clean, high-power null

| Block | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 141,320 | -0.000001 | contradicts HTF | 0.9100 |
| Dev (2020-2022) | 10m | 141,320 | -0.000003 | contradicts HTF | 0.8247 |
| Dev (2020-2022) | 15m | 141,320 | -0.000013 | contradicts HTF | 0.4000 |
| Val (2023-2025) | 5m | 145,429 | +0.000001 | confirms HTF | 0.8507 |
| Val (2023-2025) | 10m | 145,426 | +0.000004 | confirms HTF | 0.6733 |
| Val (2023-2025) | 15m | 145,426 | +0.000003 | confirms HTF | 0.8580 |

No cell reaches significance at any horizon in either block — and unlike several prior screens, this is not a
low-power null: n exceeds 141,000 per block, among the largest samples in the program. The point estimates
themselves are essentially zero (all well under 2 basis points) and the sign flips between blocks, offering no
consistent lean to investigate further. This is a decisively clean null, entirely consistent with the staleness
gate's own expectation for a widely-known prescription.

## Classification (Part I §23)

**NULL.** With this much statistical power and no detectable effect whatsoever, this is among the most
confidently negative results in the program so far — not merely "insufficient evidence," but strong evidence of
no effect at this construction's own specific definition. Not escalated, not re-tested with a different HTF
window (e.g. 5 or 30 minutes) or a different LTF pullback definition in this same session (Part II §II.7/§15).

## What this adds to the program's own record

A useful contrast to the volatility-regime findings of Phase D: those screens showed real, if ultimately
non-durable, development-block effects concentrated in specific conditions (high volatility, specific years).
This screen shows nothing at all, at any scale, in either block — the naive HTF-trend/LTF-pullback alignment
appears to carry no information whatsoever in this instrument's own 1-minute OHLC data, at this specific
construction.

## Next steps

- This specific construction (15m/1m timeframe pair, single-bar pullback definition) is closed for now.
- Phase E could be extended with a genuinely distinct multi-timeframe pairing (e.g. a longer HTF such as 60
  minutes, or a more selective LTF entry trigger such as a rejection candle within the HTF context rather than
  a naive single-bar reversal) — or, given 14 Discovery-phase screens have now been run across five phases with
  a consistent negative/marginal record and one genuinely reinforcing cross-cutting theme (volatility-regime
  concentration in the 2020-2022 window), this is a reasonable point to synthesize findings before continuing
  further individual screens.
