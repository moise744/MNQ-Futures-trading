# Phase 5 — Hypothesis LLLLLLL Pre-Registration: NFCI Week-Over-Week Change Predicts MNQ's Forward RTH Range

**Status: PRE-REGISTERED, BEFORE THE VALIDATION-BLOCK RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_lllllll_nfci_change_forward_range.py` is run past Gate 1. The dev-block result was
already examined during a Discovery-phase free screen (`scripts/nfci_forward_range_evidence_gathering.py`) —
explicitly permitted under RESEARCH_RULES.md 0.20 — but the 2024 validation block has NOT been touched and remains
genuinely blind.

## Mechanism (RESEARCH_RULES.md 0.6)

The Chicago Fed National Financial Conditions Index (NFCI) — a genuinely new predictor and mechanism TYPE for
this track — is a broad, weekly-updated composite financial-stress/tightness index (money markets, debt/
equity markets, and the banking system, ~105 individual indicators), distinct from every already-tested
series: CFNAI/INDPRO/RSAFS (real-economy ACTIVITY, not financial-system conditions); VIX/VXN/GEX (options-
market-specific implied volatility/dealer positioning, not a broad cross-market financial-stress composite);
the yield-curve-slope family (a single rate relationship, not a composite index). A rising NFCI week-over-week
(financial conditions genuinely TIGHTENING, not merely sitting at an elevated level) reflects a fresh,
directional cross-market stress shock — widening credit spreads, falling equity valuations, elevated funding
costs, all moving together — plausibly preceding or coinciding with elevated realized volatility in risk
assets generally, including MNQ specifically. Named loser: a trader sizing a position uniformly regardless of
the broader financial-system stress trajectory, when a genuine week-over-week tightening shock itself carries
real forward information about how large the next session's own price swings are likely to be.

## Why CHANGE, not LEVEL — a disclosed, honest Discovery-phase finding

The Discovery-phase screen tested BOTH constructions. **NFCI's own raw level** showed a significant pooled
dev-block correlation (r=+0.1618, p=0.0004) but a genuinely UNSTABLE year-by-year pattern — 2020 (r=+0.2792,
p=0.0020) and 2021 (r=+0.3730, p=0.0000) correctly signed, but **2022 flips to strongly, significantly WRONG-
signed (r=−0.3595, p=0.0000)**, and 2023 is flat (r=−0.0331, p=0.4670) — a genuine sign reversal across years,
not merely a single-year artifact. This construction is **not** pursued further given this instability.
**NFCI's own week-over-week CHANGE** showed a materially stronger, and — critically — a genuinely more stable
pattern: pooled r=+0.3146, p=0.0000, with **all four dev years correctly signed** (2020 r=+0.4923 p=0.0020;
2021 r=+0.0411 p=0.6970, weak but not wrong-signed; 2022 r=+0.2202 p=0.0010; 2023 r=+0.1253 p=0.1750, weak but
not wrong-signed) — no sign reversal anywhere. This is the construction pre-registered here.

## Construction

MNQ RTH-only 1-minute bars, aggregated to daily RTH range (`build_daily_rth_range`, reused from Hypothesis
VVVV/RRRRRR). NFCI's own week-over-week change (`nfci.diff()`), matched to each MNQ trading day via the most
recent NFCI observation date STRICTLY BEFORE that day (never same-day or later — a causal, look-ahead-safe
lookup, matching RRRRRR's/AAAAAAA's own already-verified convention exactly). Predicted sign: POSITIVE
(a larger positive change — genuine tightening — predicts a larger forward RTH range).

## Decision Rule (frozen, two gates, mirroring RRRRRR's own established template)

- **Gate 1** (dev block, 2020-2023): `block_bootstrap_correlation(nfci_change, mnq_range, block_size=5)` must
  show `point_estimate > 0` AND `p_value < 0.05`. Already known from Discovery: PASS (r=+0.3146, p=0.0000,
  n=1,032).
- **Gate 2** (validation block, 2024, genuinely blind): the identical test, same construction, no threshold or
  parameter re-derived. **NOT yet computed — this is the genuinely blind test this pre-registration exists to
  protect.**

**Overall decision**: SUPPORTED only if both gates pass. If Gate 2 fails, NOT SUPPORTED — no construction
change permitted in response (RESEARCH_RULES.md 0.7/0.20).

## Novelty (RESEARCH_RULES.md 0.22)

Genuinely new data source, first use on this track. Not a re-test of any existing hypothesis — CFNAI (real-
economy activity), the yield-curve family (a single rate spread), and VIX/VXN/GEX (options-market/dealer-
positioning-specific) are all conceptually and empirically distinct predictors.
