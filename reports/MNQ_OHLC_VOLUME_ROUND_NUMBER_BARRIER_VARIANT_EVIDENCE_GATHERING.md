# OHLC-Based Technical Edge Discovery Program — Explicit OHLC+Volume Variant: Round-Number Barrier × Volume Regime

**RESEARCH_RULES.md v19.25. Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed.**
**The first screen this entire session to use MNQ's own volume data**, explicitly labeled as a distinct
"OHLC + volume" variant per Part I §3 Restriction 3 — MNQ volume is genuinely exchange-reported (unlike
XAU/USD's own banned broker-specific volume) but must never be silently merged with pure-OHLC findings. Every
prior screen this session was pure-OHLC only.

## Mechanism, named loser (Part II §II.6)

Tests the classic "volume confirms breakout" idea (e.g. Karpoff 1987, "The Relation Between Price Changes and
Trading Volume: A Survey," *Journal of Financial and Quantitative Analysis*), applied to the round-number
barrier construction tested pure-OHLC earlier this session (classified MARGINAL/weaker: real at 15m in
development, p=0.0013, not confirmed in validation). A round-level break on disproportionately high volume
plausibly reflects genuine, broad participation absorbing the level's own resting-order concentration; a
low-volume break is more likely a thin, easily-reversed crossing. **This is explicitly not a rescue attempt**
of the earlier pure-OHLC finding — a distinct, separately-labeled variant, both regimes reported in full.

## Construction

`scripts/mnq_phaseB_round_number_barrier_volume_variant.py`. Reuses the identical frozen round-100 crossing
construction. Adds a causal volume z-score (current bar's own volume relative to its trailing ~20-day
distribution, shifted), median-split into HIGH-volume and LOW-volume break regimes within each block. Same dev
2020-2022 / validation 2023-2025 split.

## Result — the hypothesis is contradicted: the weak signal concentrates in LOW volume, not high

| Block | Regime | Horizon | n | mean signed ret | Lean | p |
|---|---|---|---|---|---|---|
| Dev | HIGH-vol | 5m | 8,311 | +0.000003 | acceleration | 0.8953 |
| Dev | HIGH-vol | 10m | 8,311 | -0.000002 | fade | 0.9240 |
| Dev | HIGH-vol | 15m | 8,311 | -0.000041 | fade | 0.1793 |
| Dev | LOW-vol | 5m | 8,312 | -0.000013 | fade | 0.2907 |
| Dev | LOW-vol | 10m | 8,312 | -0.000032 | fade | 0.0780 |
| Dev | LOW-vol | 15m | 8,312 | -0.000052 | fade | **0.0253** |
| Val | HIGH-vol | 5m | 8,873 | -0.000009 | fade | 0.5620 |
| Val | HIGH-vol | 10m | 8,873 | -0.000010 | fade | 0.6607 |
| Val | HIGH-vol | 15m | 8,873 | -0.000007 | fade | 0.8020 |
| Val | LOW-vol | 5m | 8,874 | +0.000021 | acceleration | 0.1440 |
| Val | LOW-vol | 10m | 8,874 | +0.000011 | acceleration | 0.4880 |
| Val | LOW-vol | 15m | 8,873 | +0.000001 | acceleration | 0.9387 |

**The pure-OHLC screen's own 15m development significance (p=0.0013, all breaks pooled) turns out to be
concentrated in the LOW-volume regime (p=0.0253 here), not the high-volume regime (p=0.18, not significant)** —
the opposite of the "volume confirms breakout" prediction. Validation shows no significance in either regime,
and low-volume validation flips entirely to a weak acceleration lean (opposite of low-volume development's own
fade lean) — the same cross-block disagreement found throughout this session.

## Classification (Part I §23)

**NULL for the volume-confirmation hypothesis** — not merely unconfirmed, contradicted (low volume, not high
volume, carries what little development-block signal the underlying construction has). The underlying
round-number MARGINAL/weaker classification is unchanged; this variant adds no support to it, and actively
undercuts the most intuitive economic story for why it might work. Not escalated, not re-tested with a
different volume lookback or threshold in this same session (Part II §II.7/§15).

## What this adds to the program's own record

The first use of MNQ volume this session, properly labeled as a distinct OHLC+volume variant per Part I §3.
Like the skewness-regime test of the "crash-character" hypothesis, this is a second instance this session of a
plausible, literature-grounded refinement being directly tested and found to point the *opposite* direction
from its own prediction — a genuinely valuable pattern of honest, disconfirming results rather than confirming
ones, consistent with this program's own standing commitment to report exactly what is found.

## Next steps

- This specific variant (volume-regime conditioning of the round-number construction) is closed for now.
- Volume remains a large, still mostly-untapped dimension for this program (Part I §3 Restriction 3 explicitly
  permits it as a separately-labeled variant) — a genuinely fresh direction if continued, though this first
  attempt found no support for the most natural, literature-motivated volume hypothesis.
