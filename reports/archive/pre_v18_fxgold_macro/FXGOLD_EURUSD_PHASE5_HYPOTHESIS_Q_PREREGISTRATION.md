# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis Q Pre-Registration: NFP Release-Day Volatility Impact

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 17 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — closing a genuine gap: EUR/USD and GBP/USD were never tested for NFP's own scheduled-event magnitude/impact

A direct audit of every pair's own tested-hypothesis list (the same technique that surfaced the EUR/USD oil
gap, GBP/USD's 2-year-yield gap, and the CFTC positioning flow gap on both EUR/USD and GBP/USD, all closed in
the four immediately preceding rounds) finds a fifth gap: **USD/JPY Hypothesis O tested whether NFP release
days show a larger 2-day price reaction than ordinary days — a magnitude/impact-comparison design mirroring
this track's own only SUPPORTED hypothesis (I, FOMC meeting-tier). EUR/USD and GBP/USD have never been tested
for NFP's own scheduled-event impact directly** — every FOMC-family hypothesis on those pairs (E/F/J/M) used
FOMC dates, never NFP dates as the event classifier. This hypothesis closes the gap for EUR/USD; a matching
GBP/USD hypothesis is named as the natural next step to complete this replication.

**Mechanism**: identical to USD/JPY-O's own — NFP is the single most closely-watched monthly US macro release,
carrying more genuine new information than an ordinary trading day, expected to produce a measurably larger
short-horizon price reaction. Directly relevant to EUR/USD given the depth of NFP-reaction coverage throughout
the Kathy Lien corpus's own two-branch conditional reactive-trading process, most often demonstrated on EUR/USD
and USD/JPY together.

**Named participant**: not applicable — a magnitude/impact claim, not a directional one, matching USD/JPY-O's
own explicit non-directional framing.

**Sign, stated in advance**: **positive** — mean absolute 2-day price reaction is larger on NFP release days
than on ordinary (non-NFP) days. No quoting-convention flip is needed for this hypothesis, since it compares
the *magnitude* of |log return|, not its signed direction — the same non-directional property already noted
for the FOMC meeting-tier family (Hypotheses I/E/E, J/F/F), which all used an identical positive-sign
convention across all three pairs with no flip.

## 2. Data — reused, already extended, no new download

`data/external_macro/nfp_release_dates.csv`, already extended through 2024-12 (`scripts/extend_nfp_calendar_
2024.py`, run for USD/JPY-O) — covers this track's own standard 2022-2024 validation block in full. No new
data acquisition.

## 3. Construction — frozen, identical to USD/JPY-O except the FX pair

For each NFP release date `d` (2008-2024), compute the 2-day absolute log return from `d`'s own market open
through the close 2 trading days later, `|ln(close[d+2]) − ln(open[d])|`. **Group A = NFP release days.**
**Group B = ordinary days**: identical construction for every non-NFP trading day. **Statistical tool**:
`block_bootstrap_difference` (mean Group A − mean Group B), `block_size=5`.

## 4. Sample period and split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-present,
reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed positive (Group A mean > Group B mean).
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only
if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_Q_nfp_volatility_impact"`, phase 5, trial 17 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that EUR/USD's own result will match USD/JPY-O's own (NOT SUPPORTED — dev
wrong-signed and essentially flat, p=0.6352; validation correctly signed but not significant, p=0.4852) — each
pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12. Given the FOMC meeting-tier family's own
strong cross-pair consistency (all three pairs significant on the development block, 37-43bp, per RESEARCH_RULES.md
v17.162), while USD/JPY's own NFP result showed no comparable gap at all, no assumption is made about whether
EUR/USD will replicate USD/JPY-O's own decisive null or diverge from it.
