# MNQ — Accumulation/Distribution Line Divergence: Does Volume-Flow Non-Confirmation Predict Reversal?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.28)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — NOT a pre-registered formal hypothesis, no additional variant budget consumed (MNQ-OHLC ledger, 1/60 used by the already-logged `MNQ_CAA1` trial).
**Script:** `scripts/mnq_ad_line_divergence_evidence_gathering.py`

## 1. Motivation

A genuinely fresh, classical-TA-grounded candidate never before tested in this program: the Accumulation/Distribution (A/D) line (Chaikin), a running volume-weighted measure of buying vs. selling pressure within each bar's own range. Per the staleness gate (Part II §II.7), a real prior expectation this well-known, decades-old construction may simply be arbitraged away in a modern, algorithmically-monitored instrument is disclosed up front, not discovered only after the result comes back null.

## 2. Mechanism and named loser (Part II §II.6)

CLV = ((close−low)−(high−close))/(high−low); A/D = causal cumulative sum of CLV × volume. **Divergent** account: when price makes a new local (60-bar) high but the A/D line does *not* confirm it, the new price extreme was achieved on relatively weak internal buying pressure — plausibly late, uninformed breakout-chasers pushing price to a fresh extreme without genuine sustained participation behind it, a structurally weak position vulnerable to reversal. The symmetric account applies to new lows. **Confirmed** account (the natural contrast group): a genuinely new price extreme *with* strong underlying volume-weighted participation reflects real, participation-backed directional pressure — the continuation-consistent case.

## 3. Construction

RTH-only, OHLC+volume, rolling windows computed per-day to avoid cross-day contamination. A bar sets a fresh 60-bar (~1 hour) price extreme when its own high/low exceeds the prior 60 bars' own extreme (strictly prior, no lookahead). Divergent = new price extreme without a matching new A/D extreme; Confirmed = new price extreme with a matching new A/D extreme. Forward 5/10/15-minute return signed onto each group's own predicted direction (reversal for Divergent, continuation for Confirmed). Standard dev 2020-2022 / validation 2023-2025 split from the first run.

## 4. Results

| Block | Group | n | 5m (p) | 10m (p) | 15m (p) |
|---|---|---|---|---|---|
| Dev | Divergent (expects reversal) | 19,306 | +0.000039 (**0.0120**) | +0.000070 (**0.0093**) | +0.000063 (0.0680) |
| Dev | Confirmed (expects continuation) | 15,277 | −0.000056 (**0.0347**) | −0.000097 (**0.0227**) | −0.000122 (**0.0307**) |
| Val | Divergent | 18,730 | +0.000014 (0.2840) | +0.000023 (0.3193) | +0.000042 (0.1753) |
| Val | Confirmed | 13,914 | −0.000039 (0.0513) | −0.000031 (0.3373) | −0.000004 (0.9527) |

(A negative sign for the Confirmed group means the *continuation* hypothesis is contradicted — price actually reversed.)

## 5. Interpretation

**The divergence-discrimination hypothesis is not supported, and development actually points the opposite way from what it predicted.** Both groups lean reversal in development: the Divergent group clears significance at 5m/10m as its own hypothesis predicted, but the Confirmed group — which should have shown continuation, or at least a *weaker* reversal — instead clears significance at **all three horizons**, with a *larger* magnitude than the Divergent group at every horizon. If anything, a genuinely participation-backed new price extreme reversed more reliably in development than a thinly-backed one, the opposite ordering from the mechanism's own prediction.

This suggests the more likely underlying phenomenon in development is a general "any fresh 60-bar local price extreme tends to mean-revert" effect, largely independent of whether the A/D line specifically confirms it — the A/D-divergence framing does not appear to isolate a meaningfully different or stronger sub-population than the plain extreme itself.

**Neither survives validation.** The Divergent group stays correctly signed at all three horizons but never approaches significance (best p=0.175); the Confirmed group's own 5m cell lands at a near-miss (p=0.051, same sign as development) but 10m/15m fade toward zero, with 15m landing almost exactly at zero (p=0.953). This is the program's own recurring "real development effect, fails validation" shape, here affecting both halves of the comparison rather than discriminating between them.

**Classified NULL for the A/D-divergence discrimination hypothesis specifically** — volume-flow confirmation does not identify a meaningfully different reversal tendency than non-confirmation; if anything, the (small, non-replicating) development-block evidence points the other way. Consistent with the disclosed staleness-gate expectation for this well-known indicator.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
