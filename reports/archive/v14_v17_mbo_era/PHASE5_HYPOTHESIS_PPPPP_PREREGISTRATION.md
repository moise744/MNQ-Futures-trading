# Phase 5 — Hypothesis PPPPP Pre-Registration: NFP Release-Day Volatility Impact on MNQ

**Status: FROZEN before any result is seen (RESEARCH_RULES.md 0.20).** Trial 145 of the declared 155 (11 remaining
before this trial).

## 1. Novelty check (RESEARCH_RULES.md 0.22) and motivation

**Genuinely distinct from every already-closed MNQ hypothesis using this data**: Hypothesis W tested a narrow
pre/post-release volatility *spike* within a 1-hour window immediately around the 8:30 ET NFP release
(`07:30-08:30 ET` vs. `08:30-09:30 ET`, same-day only) — a fine-grained intraday-volatility-regime question,
NOT SUPPORTED. Hypothesis IIIII (this same round) tested whether SEP-tier FOMC meetings carry a larger 2-day
reaction than intermeeting FOMC decisions — an extraordinarily clean null (SEP and intermeeting reactions
identical to 5 decimal places). **PPPPP tests a genuinely different question from both**: does an NFP release
day carry a larger overall multi-day price reaction than an ORDINARY (non-event) trading day — mirroring the
FX & XAU/USD track's own already-tested NFP-magnitude family (Hypotheses USD/JPY-O, EUR/USD-Q, GBP/USD-HH),
which found genuinely informative and mixed results there (USD/JPY a clean uninformative null; EUR/USD and
GBP/USD both WRONG-signed and statistically significant — NFP days showed a *smaller*, not larger, reaction).
Testing this same construction on MNQ, given IIIII's own already-extreme null for the FOMC-family version of
this question, is directly motivated: does MNQ show any scheduled-macro-event magnitude effect at all, under
a genuinely different event type (a monthly labor-market release, not a policy decision)?

## 2. Mechanism

NFP (Non-Farm Payrolls) is the single most closely-watched monthly US macro release, carrying genuine new
information about labor-market conditions with direct implications for Fed policy expectations and equity
valuations. **Predicted sign: positive** — mean absolute 2-day price reaction is larger on NFP release days
than on ordinary (non-NFP) days. **This is a magnitude/impact claim, not a directional one** — no named-loser
counterparty is asserted, matching this project's own already-established convention for this test type
(IIIII, and the FX track's own I/O/Q/HH family).

## 3. Construction — frozen, mirroring the FX track's own already-established NFP-magnitude convention

For each NFP release date `d` present in `data/external_macro/nfp_release_dates.csv`, restricted to MNQ's own
corpus window: `|2-day reaction| = |ln(close[d+2]) − ln(open[d])|`, computed from MNQ's own RTH bars (open of
day d's own RTH session, close 2 trading days later). **Group A = NFP release days. Group B = every ordinary
(non-NFP) trading day**, identical construction. **Statistical tool**: `block_bootstrap_difference` (mean
Group A − mean Group B), `block_size=5` (matching the FX track's own convention for this exact test).

## 4. Sample period and split

Dev block: 2020-01-01 to 2023-12-31. Validation block: 2024-01-01 to 2024-12-31 (the NFP calendar's own
extended coverage, per this project's own already-confirmed 2024-inclusive record, covers this window in
full — verified before running, not assumed). 2025 holdout untouched.

## 5. Decision rule

- Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed positive (Group A mean > Group B mean).
- Gate 2 (validation block): identical construction, reported for transparency regardless of Gate 1's
  outcome, decisive only if Gate 1 first passes.
- Both pass → SUPPORTED at the raw-edge level only (RESEARCH_RULES.md 0.2 — a magnitude claim, not a strategy).

## 6. Self-test plan (before any real-data result is seen)

A synthetic boundary-case test verifying: (a) the `|2-day reaction|` computation correctly uses day d's own
RTH open and the close 2 trading days later, including a weekend gap adjacent to the event date (matching
IIIII's own already-verified weekend-gap handling); (b) Group A/B partitioning correctly isolates NFP dates
from every other day; (c) a synthetic larger-magnitude Group A vs. Group B produces a significant, positive
`block_bootstrap_difference`.

## 7. Variant-budget logging

`hypothesis_id="H_PPPPP_nfp_magnitude_mnq"`, phase 5, `dev_2020_2023_then_validation_2024`. Trial 145 of 155.
