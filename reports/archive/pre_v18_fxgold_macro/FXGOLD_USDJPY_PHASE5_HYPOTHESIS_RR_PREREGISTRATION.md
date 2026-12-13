# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis RR Pre-Registration: US Trade Balance (BOPGSTB) — Trade-Flow/Capital-Account Channel

**Status: PRE-REGISTERED, BEFORE ANY RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_fxgold_usdjpy_rr_trade_balance.py` is run. Neither the development nor the
validation block has been examined.

## Background

Fourth USD/JPY trial this stretch (following OO/Housing Starts, PP/Durable Goods, QQ/JOLTS Quits, all NOT
SUPPORTED), completing another deliberately-deferred cross-pair replication. US Trade Balance (BOPGSTB) was
already tested on EUR/USD (Hypothesis JJ, **NOT SUPPORTED**, wrong-signed and weak both gates) with that
pre-registration explicitly disclosing it was "tested EUR/USD-first given USD/JPY's own critically scarce
budget." Confirmed via full-text log search that BOPGSTB has never been tested for USD/JPY, and never for
GBP/USD either.

**A genuinely different mechanism TYPE from OO/PP/QQ**, not a further discount-rate-channel repeat: a
trade-flow/capital-account channel, distinct from the real-economy-activity-via-Fed-policy-path channel every
prior trial this stretch has tested.

## Mechanism (RESEARCH_RULES.md §0.6 — name the loser), explicitly disclosed as theoretically contested

US trade balance (exports minus imports) reflects the flow of dollars structurally sold abroad to finance
import purchases. Predicted mechanism (the classic textbook direction): an improving (less negative) trade
balance means fewer dollars sold to finance imports, reducing structural downward pressure on the dollar →
dollar strength → USD/JPY rises (JPY-per-USD convention, predicted positive — the mirror-opposite sign from
EUR/USD-JJ's own predicted negative, matching that pair's own USD-per-EUR convention).

**Disclosed explicitly, matching EUR/USD-JJ's own honesty**: this mechanism is theoretically contested in the
academic "twin deficits" literature — a widening trade deficit can also reflect strong domestic demand
financed by capital inflows (itself a sign of dollar strength, not weakness), meaning the textbook sign is not
uncontroversial. Named loser: a trader assuming the simple flow-based direction without accounting for the
demand/capital-inflow counter-mechanism.

## Data

`data/external_macro/fred_bopgstb.csv` (already owned — RESEARCH_RULES.md 0.11 reuse). Monthly resolution. Predictor
is the month-over-month LEVEL CHANGE (BOPGSTB is a level series, matching EUR/USD-JJ's own exact convention).

## Construction

Mirrors EUR/USD-JJ's own exact construction (RESEARCH_RULES.md 0.11), substituting `symbol="usdjpy"` and flipping the
predicted sign to POSITIVE.

## Decision Rule (frozen, two gates)

- **Gate 1** (dev block, 2008-2021): level change POSITIVE and p < 0.05.
- **Gate 2** (validation block, 2022-2024, reported regardless of Gate 1 for transparency): level change
  POSITIVE and p < 0.05.
- **Overall**: SUPPORTED only if both gates pass.

## Novelty (RESEARCH_RULES.md 0.19/0.22)

Genuinely new for USD/JPY — first test of this predictor for this pair (confirmed via full-text log search).
Not a reopening of EUR/USD-JJ (a different pair, tested on its own merits per 0.12).
