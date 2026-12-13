# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis N Pre-Registration: Equity-Selloff Carry-Unwind Barometer

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 14 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new predictor type (equity-index extreme moves)

Kathy Lien seed #61 (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` line 3490): **"USD/JPY as a
carry-trade-funding/margin-liquidation risk-barometer for equities"** — a specific causal mechanism (forced
unwinding of JPY-funded carry positions during equity drawdowns), explicitly distinguished by the report's own
source material from the general equity/CHF-JPY co-movement candidate (#51), testable as its own hypothesis:
"does a sharp equity drawdown predict a disproportionately sharp USD/JPY decline, beyond general correlation."

**Genuinely new predictor family for this track**: every prior USD/JPY hypothesis has used a yield series (A,
B), VIX (C), oil (D), calendar position/identity (E, M), CFTC positioning (G, H), a dollar index (F), gold
(K), FOMC meeting dates (I, J), or USD/JPY's own price action (L) as the predictor. This is the first hypothesis
in this track to use a broad **equity-index return** as the predictor.

**Data-availability disclosure, per RESEARCH_RULES.md 0.18**: FRED's own equity-index-level series (`SP500`, `DJIA`)
were checked directly and confirmed to return only a rolling ~10-year window via FRED's public CSV endpoint
(2016-08-19 → present as of this check) — a licensing restriction, the same pattern already documented for the
ICE BofA credit-spread series (`reference_ice_bofa_fred_blocked.md`). This is too short for the standard
2008-2021 development block used elsewhere in this track. **Substituted with this project's own already-owned
MNQ (CME Micro E-mini Nasdaq-100) 1-minute OHLCV corpus** (`data/ohlcv-1m/`, 2020-01–2025-12, the archived MNQ
track's own primary dataset) as a broad US-equity-index proxy — reused as **data only**, never as a conclusion
(RESEARCH_RULES.md 0.11/0.12: MNQ-track findings are never inherited as evidence for an FX hypothesis; this is simply
reusing an already-owned, already-audited price series as an external predictor input, exactly as XAU/USD's own
corpus was reused as a cross-asset predictor for Hypotheses K/G). This forces a **fresh, disclosed,
data-availability-driven sample period** for this hypothesis specifically (§4), materially shorter than every
other USD/JPY hypothesis's own 2008-2021/2022-2024 split — stated plainly as a limitation, not glossed over.

## 2. Mechanism, named participant, and sign

**Mechanism**: during sharp equity-index selloffs, leveraged carry-trade positions funded in low-yielding JPY
(borrow JPY, buy higher-yielding assets, including equities) are forced to unwind — margin calls and
risk-off deleveraging require selling the funded asset and buying back JPY to repay the loan, mechanically
strengthening JPY (lowering USD/JPY) specifically during and immediately after severe equity drawdowns, beyond
whatever general risk-sentiment co-movement a milder equity move would produce.

**Named participant**: leveraged carry-trade position holders (hedge funds, proprietary trading desks) forced
to deleverage under margin pressure — a specific, structurally-motivated (forced, not discretionary) seller,
satisfying RESEARCH_RULES.md 0.6's name-the-loser standard.

**Sign, stated in advance**: **negative** — USD/JPY's forward 1-day return following a day classified as an
extreme equity-index selloff is lower (more JPY-strengthening) than USD/JPY's forward 1-day return following an
ordinary day.

## 3. Construction — frozen

**Predictor (MNQ, the equity-index proxy)**: load MNQ's continuous front-month 1-minute series
(`engine.corpus.load_continuous_front_month`, `roll_adjust=True` — appropriate here since only returns, not
absolute price levels, are used), resample to daily close-to-close log returns.

**Extreme-selloff threshold**: the **10th percentile** (bottom decile) of MNQ's own daily log returns, computed
and frozen from the **development-block MNQ data only**, then applied unchanged to the validation block (the
same frozen-threshold discipline already used for Hypotheses H/L's own percentile-threshold constructions).

**Response (USD/JPY)**: for every MNQ trading day `t` in the extreme-selloff group, take USD/JPY's own forward
1-day log return, `t → t+1` (the next USD/JPY trading day after MNQ day `t`'s own calendar date) — a genuinely
lagged, forward-predictive construction, not same-day contemporaneous co-movement (explicitly avoiding the same
mechanical-co-movement critique already disclosed for Hypotheses K/G's own gold-lead-lag design).

**Group A = "extreme selloff"**: USD/JPY's forward 1-day return following an MNQ day in the bottom decile.
**Group B = "ordinary"**: USD/JPY's forward 1-day return following every other MNQ day.

**Statistical tool**: `block_bootstrap_difference` (mean Group A − mean Group B), `block_size=5` (consistent
with this track's own established default for daily-return group-difference tests, e.g. Hypotheses E/M).

## 4. Sample period and split — a fresh, disclosed, data-availability-driven departure (RESEARCH_RULES.md 0.19)

**MNQ's own owned corpus spans only 2020-01 through 2025-12** (72 months) — far shorter than this track's
standard 2008-2021/2022-2024/2025-present split. **Development block: 2020-01-01 to 2023-12-31** (matching the
archived MNQ track's own established dev-block boundary, for consistency, though not itself required).
**Validation block: 2024-01-01 to 2024-12-31.** **2025 is explicitly not used at all** for this hypothesis — not
because it is being reserved as this track's own holdout in the usual sense (that concept applies to the
*response* variable's own untouched final year, and USD/JPY's own 2025-present holdout is unaffected and
remains fully reserved regardless of this hypothesis), but simply because MNQ's own owned corpus does not
extend meaningfully past 2025-12 and the same discipline of "reserve the most recent complete year, do not peek
at it" is applied here too, for cleanliness.

**Disclosed power limitation, stated up front**: extreme-decile subsetting on an already-short ~4-year
development block will yield roughly 100 qualifying "extreme selloff" days in Group A (10% of ~1,000 trading
days) and a validation-block Group A of roughly 25 days — a real, honest constraint on this hypothesis's own
statistical power, disclosed here rather than only after seeing a possibly-underpowered result (matching the
same up-front disclosure standard already used for Hypotheses H and L's own rare-event constructions).

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed negative (Group A mean < Group B mean).
Gate 2 (validation block): same construction, frozen threshold reused unchanged, run and reported regardless of
Gate 1's outcome for transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy; no entry timing, execution
  modeling, cost analysis, or position sizing follows from this pre-registration).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_N_equity_selloff_carry_unwind"`, phase 5, trial 14 of the declared 40. Logged via
`engine/fxgold_usdjpy_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim about the general (non-extreme) equity/USD-JPY co-movement candidate (#51,
already logged as a separate, not-yet-tested seed) — this hypothesis tests specifically the *extreme-selloff*
carry-unwind claim (#61), a materially different, magnitude-conditioned relationship. No claim about same-day
contemporaneous co-movement (explicitly out of scope, §3). MNQ is used here purely as a data source for a broad
US-equity-index proxy — no claim is made or implied about MNQ's own tradability, and no MNQ-track finding is
treated as evidence for this FX hypothesis (RESEARCH_RULES.md 0.12).
