# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis U Pre-Registration: Equity-Index Co-Movement (Unconditional Lead-Lag)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 21 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely distinct, unconditional continuous correlation, not a re-specification of Hypothesis N

Kathy Lien seed #51 (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` line 3445): **"equity-index returns as a
co-moving/leading signal for CHF/JPY specifically"** — a named, chart-demonstrated correlation between US
equity indices and JPY crosses, distinct from the general USD-driver and "war trade" mechanisms already
logged, explicitly named in the source material as testable via a direct correlation/lead-lag raw-edge test.

**Genuinely distinct from the already-tested USD/JPY Hypothesis N** (equity-selloff carry-unwind barometer,
NOT SUPPORTED): Hypothesis N tested a **group-difference** between bottom-decile ("extreme selloff") MNQ days
and ordinary days. **This hypothesis tests the seed's own more general claim**: a **continuous, unconditional
correlation** between MNQ's own daily return and USD/JPY's own forward return, across the *entire* sample, not
only extreme tail days — directly matching the seed's own framing ("a co-moving... signal," not an
extreme-event-conditioned one). This is a materially different statistical object (continuous correlation vs.
group mean-difference on a tail subset), and this hypothesis was designed independently of Hypothesis N's own
already-seen NOT SUPPORTED result (RESEARCH_RULES.md 0.7 — this candidate exists because the seed itself proposes a
general correlation claim, not because N's own tail-only test failed).

**Data**: identical to Hypothesis N — MNQ (CME Micro E-mini Nasdaq-100) reused as a broad US-equity-index proxy,
since FRED's own equity-index series are confirmed licensing-restricted (§1 of Hypothesis N's own
pre-registration). Data reuse only, never as a conclusion (RESEARCH_RULES.md 0.11/0.12).

**Mechanism**: during risk-on periods (equities rising), carry trades funded in low-yielding JPY are
favored — capital flows out of JPY into higher-yielding risk assets, weakening JPY (raising USD/JPY); during
risk-off periods (equities falling), the reverse. This predicts USD/JPY's own forward return co-moves
*positively* with the equity-index return, continuously across the full range of daily moves, not only at
extremes.

**Named participant**: leveraged carry-trade position holders and broader risk-sentiment-driven capital
allocators — the same participant class already named in Hypothesis N's own §2, here operating continuously
rather than only during forced-deleveraging tail events.

**Sign, stated in advance**: **positive** — MNQ's own daily return on day `t` is positively correlated with
USD/JPY's own forward 1-day return, `t → t+1`.

## 2. Construction — frozen

**Predictor (MNQ)**: identical to Hypothesis N — MNQ's continuous front-month 1-minute series
(`engine.corpus.load_continuous_front_month`, `roll_adjust=True`), resampled to daily close-to-close log
returns. **No threshold or extremity condition** — every trading day's own return is used.

**Response (USD/JPY)**: for every MNQ trading day `t`, USD/JPY's own forward 1-day log return, `t → t+1` (the
next USD/JPY trading day after MNQ day `t`'s own calendar date) — lagged, forward-predictive, matching
Hypothesis N's own construction exactly except for the removed extremity filter.

**Statistical tool**: `block_bootstrap_correlation` (Pearson correlation between paired MNQ-day and
forward-USD/JPY-day returns), `block_size=5`.

## 3. Sample period and split — identical to Hypothesis N's own disclosed departure

Development block: 2020-01-01 to 2023-12-31 (MNQ-data-availability-driven, per Hypothesis N's own §4
disclosure). Validation block: 2024-01-01 to 2024-12-31. 2025 not used, matching Hypothesis N's own convention.

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_correlation`, α=0.05, one-tailed positive (r > 0). Gate 2 (validation
block): same construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_U_equity_comovement_unconditional"`, phase 5, trial 21 of the declared 40. Logged
via `engine/fxgold_usdjpy_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim about Hypothesis N's own (already NOT SUPPORTED) extreme-tail-conditioned
result — this is a structurally distinct, continuous-correlation claim, tested on its own terms. No claim
about same-day contemporaneous co-movement (explicitly out of scope, lagged/forward-predictive only). MNQ is
used purely as a data source (0.11/0.12) — no MNQ-track finding is treated as evidence for this FX hypothesis.
