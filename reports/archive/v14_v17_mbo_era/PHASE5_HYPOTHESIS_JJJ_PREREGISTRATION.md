# MNQ Phase 5 — Hypothesis JJJ: Dollar Strength (Broad Trade-Weighted Index) Effect on MNQ

**Status: pre-registered, frozen before any result is computed.** Genuinely distinct mechanism layer from
everything tested so far this session (rates/discount-rate family: FFF/GGG/HHH; volatility/fear-exhaustion:
III) — a fundamental, earnings-translation channel.

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

**Hypothesis**: the Nasdaq-100 is unusually concentrated in large multinational technology companies that
derive a substantial share of revenue from outside the US. A strengthening US dollar (a) mechanically reduces
the dollar value of overseas revenue when translated back to USD (the "earnings translation" effect,
well-documented in equity-analyst commentary around large-cap tech earnings), and (b) can pressure export
competitiveness for hardware/product-exporting constituents. This predicts a **negative** correlation between
the dollar index's daily change and MNQ's same-day return — a fundamental/earnings channel, genuinely
distinct from the rates-discount-rate mechanism (FFF/GGG/HHH) and the volatility/fear-exhaustion mechanism
(III) already tested this session.

**Data**: Federal Reserve Board H.10 Trade Weighted U.S. Dollar Index: Broad, Goods and Services (DTWEXBGS),
freely available from FRED with full daily history back to 2006 — confirmed NOT subject to the ICE-licensing
truncation that blocked Hypothesis III's original credit-spread attempt (`reference_ice_bofa_fred_blocked.md`).
New data acquisition, justified per RESEARCH_RULES.md 0.15 (a primary, Federal-Reserve-published source).

**Named loser**: less a specific forced-seller population and more a systematic earnings-estimate lag —
analysts and algorithmic strategies slow to reprice multinational tech valuations for a same-day currency
move, honestly disclosed as a timing-based edge rather than a forced-liquidation mechanism (the same category
of limitation already disclosed for the rates-channel family).

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: dollar strength pressuring large-cap multinational earnings
is a well-known narrative in financial media, not a novel discovery — tested here with full rigor rather than
assumed either way.

## 2. Construction, fixed in advance

- **Signal**: DTWEXBGS daily change (dollar index today minus yesterday), no magnitude threshold at this
  stage — a first-stage pooled/unconditioned test, matching this project's own established first-stage design
  (H43's own pooled test before any magnitude conditioning).
- **Direction**: `-sign(dollar_change)` — negative-sign prediction stated in advance (rising dollar → short
  MNQ, falling dollar → long MNQ).
- **Timing convention**: same-day, contemporaneous (dollar_change[i] vs. MNQ's own return[i], both
  same-day diffs) — matches this session's own established convention throughout (H43-H47, FFF, GGG). The
  same general caveat already disclosed for those candidates (a genuine result could partly reflect
  same-day contemporaneous macro-news co-movement rather than a cleanly anticipatory relationship) applies
  here too, and will be restated in the results if a positive result is found.
- **Data/split**: dev block 2020-2023, validation block 2024, identical convention to every prior trial this
  session. 2025 holdout untouched.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(dollar_change, mnq_return) — must be NEGATIVE (matching
the stated prediction) and p<0.05.

**Gate 2 (dev block)**: mean signed edge (using the `-sign(dollar_change)` direction) vs. the 2.0pt
materiality floor.

**Gate 3 (validation block)**: same construction, tested fresh on 2024. SUPPORTED only if all three gates
pass.

## 4. Variant budget

MNQ trial, spending 1 of 9 remaining. MNQ track: 86/95 before this trial, 87/95 after.
