# MNQ Phase 5 — Hypothesis KKK: Gold's Own Return as a Risk-Appetite Signal for MNQ

**Status: pre-registered, frozen before any result is computed.** A genuinely new mechanism layer — cross-asset
risk-appetite rotation — distinct from the rates-discount-rate family (FFF/GGG/HHH), volatility/fear-exhaustion
(III), and the dollar-strength/earnings-translation channel (JJJ).

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

**Hypothesis**: gold is a classic safe-haven asset — it tends to rally during "risk-off" episodes (flight to
safety, deteriorating growth/risk sentiment) and underperform during "risk-on" episodes. The Nasdaq-100, at
the opposite end of the risk spectrum (high-beta, growth-heavy), should move inversely to this same
risk-appetite rotation. This predicts a **negative** correlation between gold's own daily return and MNQ's
same-day return — a cross-asset risk-appetite channel, genuinely distinct from anything tested this session
(not a rates-discount-rate story, not a currency-translation story, not a volatility-spike story).

**Data**: this project's own XAU/USD Dukascopy corpus (`engine.xauusd_corpus`), already owned, resampled to
daily — no new data acquisition. Reusing data-agnostic infrastructure across tracks, per RESEARCH_RULES.md 0.11.

**Named loser**: the same general timing-based/estimate-lag story as this session's other macro-channel
candidates (FFF/GGG/HHH, JJJ) — systematic/momentum strategies and asset-allocation processes that reallocate
across the risk spectrum with a lag, rather than a forced-seller population. Honestly disclosed as a weaker
"loser" story than a forced-liquidation mechanism, consistent with how this project has treated its other
macro-channel candidates.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "gold as a risk-off barometer" is a well-known market
narrative, not a novel discovery — tested here with full rigor rather than assumed either way.

## 2. Construction, fixed in advance

- **Signal**: gold's own daily return (XAU/USD close-to-close, bid-based per this project's own corpus
  convention), no magnitude threshold — a first-stage pooled/unconditioned test.
- **Direction**: `-sign(gold_return)` — negative-sign prediction stated in advance (gold up → short MNQ, gold
  down → long MNQ).
- **Timing convention**: same-day, contemporaneous — matches this session's own established convention
  throughout (FFF, GGG, JJJ). The same general caveat already disclosed for those candidates (a genuine result
  could partly reflect same-day contemporaneous macro-news co-movement rather than a cleanly anticipatory
  relationship) applies here too.
- **Data/split**: dev block 2020-2023, validation block 2024, identical convention to every prior trial this
  session. 2025 MNQ holdout untouched for this specific hypothesis (JJJ's own prior 2025 check does not carry
  over to a different candidate).

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(gold_return, mnq_return) — must be NEGATIVE (matching the
stated prediction) and p<0.05.

**Gate 2 (dev block)**: mean signed edge (using the `-sign(gold_return)` direction) vs. the 2.0pt materiality
floor.

**Gate 3 (validation block)**: same construction, tested fresh on 2024. SUPPORTED only if all three gates
pass.

## 4. Variant budget

MNQ trial, spending 1 of 8 remaining. MNQ track: 87/95 before this trial, 88/95 after.
