# MNQ Extension-from-SMA Regime × Daily Lag-1 Reversal — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.411)
**Track:** Track B, autonomous continuation — Phase 3 of the owner-directed research-strategy revision (v22.408)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

A genuinely fresh STATE-FIRST regime investigation, not anchored to the CLV lead (which has already had two regime-conditioning attempts closed NULL, v22.410/411, a reasonable stopping point per this program's own precedent). Tests a state variable never yet used as a regime classifier in this program: PRICE EXTENSION FROM ITS OWN TRAILING AVERAGE (how far the day's own close sits, in percentage terms, from a 20-day SMA of daily closes) — distinct from the already-tested "trend context" (v22.402, a directional sign classifier) and from volatility-LEVEL regime (v19.14/15, v22.411, which measures how much price moves, not how far it currently sits from its own recent average).

Applied to an already-established base signal genuinely distinct from CLV: the simplest possible daily lag-1 return-sign autocorrelation (v22.364, MARGINAL — a real development-block reversal effect, p=0.0067, that fades in validation while staying correctly signed).

Mechanism, both tested with equal seriousness: the classical account predicts mean-reversion (the already-observed reversal lean) should concentrate in the EXTENDED regime (price far from its own recent average) and weaken or reverse in the EQUILIBRIUM regime (near its own recent average).

## 2. Construction

Extension = |(day_close − SMA20) / SMA20|, causal (SMA computed on the trailing 20 days including today, fully known at today's own close). Median-split within each block into EXTENDED (top half) and EQUILIBRIUM (bottom half). Forward target = tomorrow's own full RTH-session return, signed onto REVERSAL of today's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a decisively clean null on both counts

| Block | Regime | n | P(reversal) | prob p | mean reversal return | ret p |
|---|---|---|---|---|---|---|
| Dev | EXTENDED | 378 | 0.5291 | 0.3680 | +11.12bp | 0.0600 |
| Dev | EQUILIBRIUM | 378 | 0.5132 | 0.6647 | +9.42bp | 0.0540 |
| Val | EXTENDED | 386 | 0.5104 | 0.5953 | +6.08bp | 0.3093 |
| Val | EQUILIBRIUM | 386 | 0.4793 | 0.3707 | −2.07bp | 0.6207 |

No cell approaches significance on either metric in either block. Development's two near-misses on the mean-return metric (EXTENDED p=0.060, EQUILIBRIUM p=0.054) are essentially identical in magnitude — the regime split does not discriminate between them at all. Validation shows nothing meaningful in either regime.

**Year-by-year**: only one isolated cell (EQUILIBRIUM, 2020, p=0.037) reaches significance across the entire 12-cell grid (2 regimes × 6 years), with no supporting pattern in adjacent years or the other regime.

## 4. Classification

**NULL for the discrimination hypothesis, decisively** — extension from the trailing average does not discriminate the already-established (and already-weak) daily lag-1 reversal tendency; the two regimes are essentially indistinguishable from each other in both blocks.

## 5. Interpretation

A third consecutive regime-conditioning NULL this stretch (after trend-vs-range and volatility-regime conditioning of the CLV lead, v22.410/411), now on a genuinely different state variable and a genuinely different base signal. Unlike the CLV lead's own conditioning attempts — where the unconditioned base signal remained real and well-established even as regime splits failed to discriminate it — here the underlying daily lag-1 reversal signal was already only MARGINAL to begin with (v22.364), and splitting it further simply dilutes an already-thin effect rather than revealing a cleaner sub-population. This is a genuinely informative negative result for the broader state-first search: not every plausible state variable, applied to any plausible base signal, will yield a discrimination — the search continues with this noted honestly.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
