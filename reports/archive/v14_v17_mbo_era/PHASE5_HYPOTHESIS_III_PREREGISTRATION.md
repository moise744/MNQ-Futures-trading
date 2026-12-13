# MNQ Phase 5 — Hypothesis III: VIX Spike Exhaustion / Next-Day Reversion

**Status: pre-registered, frozen before any result is computed.** Genuinely distinct from the just-closed
rates-channel family (FFF/GGG/HHH) — a volatility/fear-based mechanism, not a rates/discount-rate one.
Deliberately NOT a same-day VIX-change-vs-MNQ-return test (that relationship is near-tautological: VIX is
itself derived from S&P 500 option prices, so a same-day pairing would mostly just reconfirm that stocks and
their own implied volatility move inversely by construction, not a genuine tradeable signal). This tests a
forward-looking, behaviorally-grounded question instead.

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

**Hypothesis**: a large one-day spike in VIX reflects acute fear/panic — often accompanied by forced or
mechanical selling (margin calls, vol-targeting funds cutting equity exposure as realized/implied volatility
rises, retail panic selling). This kind of forced, urgency-driven selling plausibly overshoots relative to
fundamentals in the short run, creating a next-day reversion opportunity once the most acute panic-driven
flow is exhausted — a well-documented pattern in the volatility-trading literature (distinct from, not
identical to, the well-known and heavily-arbitraged VIX futures term-structure roll-yield trade, which this
project has previously and separately reviewed and rejected for crowding reasons in `ACCESSIBLE_TRADING_EDGE_
RESEARCH_MAP.md`).

**Named loser**: forced/mechanical sellers during the acute spike itself (margin-call liquidations, systematic
vol-targeting/risk-parity funds reducing equity exposure as their own realized-vol inputs jump) — sellers
acting on funding/risk-limit constraints rather than a reassessment of fundamental value, who by definition
cannot participate in the next-day recovery even if fundamentals didn't actually deteriorate as much as the
panic implied.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "buy the VIX spike" is a known practitioner heuristic, not
an obscure discovery — tested here with full rigor rather than assumed either way, consistent with this
project's standing treatment of well-known ideas (0.7's staleness gate raises suspicion, it does not
auto-reject).

## 2. Construction, fixed in advance

- **Spike threshold**: `VIX daily % change >= 90th percentile of the dev block's own distribution of daily VIX
  % changes` — a single, non-adaptive quantile threshold computed once on the dev block (2020-2023), then
  frozen and applied unchanged to the validation block (2024), matching this session's own established
  fixed-threshold discipline (H46/H47/FFF/GGG precedent).
- **Signal**: on day `i`, if VIX's % change from day `i-1` to day `i` exceeds the frozen threshold, predict
  MNQ's return on day `i+1` (the NEXT trading day, genuinely forward-looking — not the spike day itself).
- **Direction**: long MNQ only (the mechanism predicts reversion/recovery after a fear spike, not a
  symmetric two-sided signal — VIX spikes are inherently one-directional events, unlike the rates-channel
  family's own two-sided signal).
- **Data/split**: MNQ continuous front-month daily bars + FRED VIXCLS (already owned, full history confirmed).
  Dev block 2020-2023 (threshold derivation + Gate 1/2), validation block 2024 (Gate 3). 2025 holdout untouched.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap mean of MNQ's next-day return following a qualifying spike, tested
against 0 — must be positive and p<0.05.

**Gate 2 (dev block)**: mean edge vs. the 2.0pt materiality floor.

**Gate 3 (validation block)**: same construction (frozen threshold, not re-derived), tested fresh on 2024.
SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of the 10 newly-available trials (95-trial ceiling, v17.7). MNQ track: 85/95 before this
trial, 86/95 after.
