# MNQ Phase 5 — Hypothesis UUUUUU Pre-Registration: Dry-Bulk Shipping Freight Rates (BDRY) as a Leading Indicator for MNQ

**Pre-registered BEFORE any result is seen (RESEARCH_RULES.md 0.7/0.20).** This document freezes the mechanism,
predictor, target, statistical test, and decision rule. Nothing below may be adjusted after the result is
computed.

## 0. Context — why this candidate, and a real methodological catch that led here

The owner authorized an eleventh MNQ variant-budget raise (175→185) specifically to test a GEX-conditioned
insider-flow entry filter. Before writing that pre-registration, a genuine problem was caught: the exact
regime split in question had already been computed and reported in today's own Phase 9 exploratory work
(`reports/PHASE9_MNQ_TTTTTT_RRRRRR_COMBINED_STRATEGY_ASSEMBLY.md`) — pre-registering it as a "fresh" test on
the identical data would not be a genuinely blind test, exactly the situation this project already declined to
escalate once before (RESEARCH_RULES.md v17.384, the H_HHHHHH residual). The owner was informed and chose to redirect
the raised budget to a genuinely new candidate instead.

A first candidate (copper/"Dr. Copper," a classic industrial-demand leading-indicator idea) was checked for
novelty and found **already explored at Discovery**: `reports/COPPER_EVIDENCE_GATHERING.md` closed it as a
clean null with wrong-signed marginal results, never logged as a formal trial. Re-proposing the identical
positive-sign construction now would repeat an already-known outcome, not test something genuinely unseen —
so copper was set aside in favor of a different candidate.

**This hypothesis, dry-bulk shipping freight rates, is confirmed genuinely novel**: a full-text search of
`RESEARCH_RULES.md`, `config/project_config.yaml`, and every file in `reports/` for "BDRY," "Baltic Dry," "shipping,"
and "freight rate" returns zero hits related to any MNQ (or XAU/USD/FX) hypothesis.

## 1. Mechanism (RESEARCH_RULES.md 0.6 — named loser)

Dry-bulk shipping freight rates reflect the real-time balance of global cargo demand (primarily bulk
industrial and agricultural commodities: iron ore, coal, grain) against vessel supply. Rising freight rates
signal robust global trade/industrial activity; falling rates signal contracting demand. This is a classic,
long-cited macro leading indicator (the Baltic Dry Index itself was widely watched as a leading recession
signal into 2008) — genuinely distinct in mechanism from copper's industrial-metal-specific demand story
(already closed, wrong-signed) and from oil's energy-cost channel (Hypothesis LLL, already closed), since
freight rates are additionally driven by vessel-supply dynamics (new-build deliveries, scrapping rates) that
neither commodity price reflects. **Named loser**: an equity-index participant not monitoring physical
global-trade-volume signals, who is therefore slower to price in a genuine shift in global industrial demand
than participants tracking freight markets directly.

**Predicted sign: POSITIVE.** Since MNQ (Nasdaq-100) is a growth-sensitive equity index, a strengthening
freight/shipping-demand signal (rising BDRY) is predicted to lead a subsequent MNQ gain; a weakening signal
(falling BDRY) is predicted to lead a subsequent MNQ decline.

## 2. Disclosed data-source limitation

BDRY is an ETF holding dry-bulk freight FUTURES contracts, not the raw Baltic Dry Index itself (which has no
clean, free, daily bulk-CSV source located this session) — its own price is therefore subject to futures
roll-cost/contango effects on top of the underlying freight-rate signal. This is disclosed as a genuine,
accepted limitation of the proxy, not treated as equivalent to a pure spot index.

## 3. Construction

- **Predictor**: BDRY's own 20-trading-day log return, known as of day t's close (a monthly-scale reading,
  matching the "leading indicator" framing already used for every macro-style predictor on this track).
- **Target**: MNQ's own forward 10-trading-day return, from day t's close to the close exactly 10 trading
  days later (identical horizon convention to Hypothesis TTTTTT, for consistency — reusing
  `build_daily_close` from `scripts/phase5_hypothesis_tttttt_ndx_insider_flow.py`, RESEARCH_RULES.md 0.11).
- **Statistical test**: `block_bootstrap_correlation` (block_size=5), matching this session's own standard tool.
- **Split**: dev = 2020-01-01 to 2023-12-31; validation = 2024-01-01 to 2024-12-31 (matching this track's own
  established convention; 2025 remains the permanently-spent one-shot holdout, not touched).

## 4. Decision rule (frozen)

**Gate 1 (dev)**: correlation must be POSITIVE (r > 0) AND p < 0.05. If Gate 1 fails, the hypothesis is
NOT SUPPORTED and validation is not touched. **Gate 2 (validation)**: same rule, only if Gate 1 passes.
**Overall SUPPORTED** requires both gates to pass.

## 5. What would falsify this

A null or wrong-signed (negative) correlation on the dev block decisively falsifies this hypothesis, exactly
as a wrong-signed result already falsified the analogous copper candidate.
