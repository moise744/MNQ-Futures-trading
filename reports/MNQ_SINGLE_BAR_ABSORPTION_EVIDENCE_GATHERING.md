# MNQ Single-Bar Absorption — Track B Evidence Gathering (Including a Caught Lookahead Bug)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.259)
**Status:** Track B, refocused on genuinely fresh OHLC-native price-structure mechanisms per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **Classified NULL — after a significant lookahead bug was caught, diagnosed, and fixed before the result was trusted.**

## 1. Motivation

A single-bar-level "absorption bar": a 1-minute bar with unusually HIGH volume (top-decile, causal) AND unusually SMALL range (bottom-decile, causal) — a genuinely fresh, joint high-effort/low-result condition never tested at this granularity. Distinct from the already-tested daily-level Amihud illiquidity construction (v22.161, NULL) and from the already-validated multi-day range-persistence/clustering-ratio classifiers.

**Mechanism, named loser, both tested equally**: a bar where heavy volume produces almost no net price movement reflects a genuine, temporary absorption of one-sided pressure — plausibly a "coiled spring" that BREAKS OUT once the absorbing side is exhausted, tested by checking whether the eventual break (in either direction) shows momentum continuation or reversal.

## 2. A genuine construction-emptiness discovery before any directional test was run

The originally-specified thresholds (top-decile volume AND bottom-decile range, jointly) produced **exactly ZERO events in both blocks**. Diagnosis: volume and range are strongly POSITIVELY correlated at the 1-minute bar level (r=0.80, full 2020-2022 sample) — more volume mechanically produces more price movement within the same bar, so a genuinely extreme "high volume, tiny range" bar essentially does not exist in this data at the 90th/10th percentile intersection. This is itself a genuine, informative microstructure fact about MNQ, not a coding bug. Loosened to top-tercile volume (67th percentile) AND bottom-tercile range (33rd percentile), yielding a reasonable event count (1,618 dev / 1,834 validation).

## 3. A serious lookahead bug caught, diagnosed, and fixed before trusting the result

**The first (flawed) run produced a startlingly decisive two-gate pass**: both blocks significant at p=0.0000 across all three horizons, same sign (continuation). This was immediately suspicious given the magnitude of the effect and the cleanliness of the pass on a first, unrefined construction — exactly the kind of result this program's own standing discipline treats as a signal to check causality before reporting anything (the `MNQ_SMBR1` lesson, v22.100).

**Diagnosis**: the original construction measured the forward return FROM the absorption bar's own timestamp (T to T+5/10/15m), but signed that return by the EVENTUAL breakout direction — a fact only knowable once a subsequent bar's own close actually breaks beyond the absorption bar's own range, up to 30 bars later. When a breakout resolves quickly (which it usually does, since the entire point of the construction is to find the *first* bar that breaks the range), the T-to-T+15m window substantially OVERLAPS with the period during which price was already moving toward that eventual direction — making the correlation between "return during T+0-15m" and "eventual breakout direction" close to tautological, not a genuine discovery. This is structurally the same class of error as `MNQ_SMBR1`'s own confirmed flaw (using knowledge only available in retrospect to define or sign an ostensibly real-time signal).

**Fix**: the forward return is now measured starting from the BREAKOUT BAR's own timestamp — the earliest point at which the breakout direction is genuinely, causally known — never from the absorption bar that preceded it.

## 4. Result — after the fix, the effect vanishes entirely

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Development | 5m | 1,618 | +0.000005 | 0.9227 |
| Development | 10m | 1,618 | −0.000002 | 0.8987 |
| Development | 15m | 1,618 | +0.000035 | 0.5960 |
| Validation | 5m | 1,834 | +0.000015 | 0.6220 |
| Validation | 10m | 1,834 | +0.000010 | 0.7327 |
| Validation | 15m | 1,834 | +0.000033 | 0.4573 |

No cell approaches significance anywhere, and the point estimates are an order of magnitude smaller than the flawed version's own — the entire original "decisive" result was an artifact of the lookahead bug, not a real effect diluted by the fix.

## 5. Classification

**NULL**, confirmed after a genuinely causal reformulation. A reusable methodological lesson for any future construction of this shape (an event whose own resolution requires scanning forward to find a confirming bar): always measure the forward-return window starting from the CONFIRMATION bar itself, never from the trigger bar that preceded it, however tempting the trigger bar's own timestamp is as an "entry point."

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
