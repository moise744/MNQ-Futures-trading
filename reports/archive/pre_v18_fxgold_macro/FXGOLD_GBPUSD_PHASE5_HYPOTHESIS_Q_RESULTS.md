# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis Q Results: NFP Release-Day Volatility Impact

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_Q_PREREGISTRATION.md`. The third and final leg of the NFP
release-day volatility-impact replication (USD/JPY-O, EUR/USD-Q, both already closed).

## Result: **NOT SUPPORTED** — dev block WRONG-signed and DECISIVELY SIGNIFICANT (the strongest wrong-signed result in this family), validation correctly signed but not significant

## Gate 1 — Development block (2008-2021)

NFP days: n=166, mean |2d reaction|=0.005802. Ordinary days: n=4,183, mean |2d reaction|=0.007184.
**Difference (NFP − ordinary): −0.001382, p=0.0116** — **wrong-signed and statistically significant**: NFP
release days show a genuinely *smaller* average 2-day reaction than ordinary days over 2008-2021, not merely a
near-miss.

**Gate 1 FAILS decisively.**

## Gate 2 — Validation block (2022-2024)

NFP days: n=33, mean |2d reaction|=0.007694. Ordinary days: n=896, mean |2d reaction|=0.006422. **Difference
(NFP − ordinary): +0.001272, p=0.2488** — correctly signed but not close to significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Completes the 3-pair NFP release-day volatility-impact replication (USD/JPY-O, EUR/USD-Q, GBP/USD-Q)** — all
three NOT SUPPORTED, but with three genuinely different failure shapes:

- **USD/JPY-O**: a decisive, uninformative null on both gates (dev p=0.6352, essentially flat; validation
  p=0.4852, not close).
- **EUR/USD-Q**: a wrong-signed near-miss on development (p=0.1264) and a correctly-signed near-miss on
  validation (p=0.0860) — genuine cross-block instability, neither gate close to decisive.
- **GBP/USD-Q**: a wrong-signed and **statistically significant** development-block result (p=0.0116, the
  single strongest result — in either direction — anywhere in this specific family), and a correctly-signed
  but non-significant validation-block result (p=0.2488).

**A genuinely notable 2-of-3-pair pattern emerges when EUR/USD-Q and GBP/USD-Q are read together**: both pairs
show NFP release days carrying a *smaller* average 2-day reaction than ordinary days over 2008-2021 (wrong-
signed relative to the predicted mechanism), with the relationship correctly signed but underpowered in the
more recent 2022-2024 validation block — GBP/USD's own version of this pattern is simply far more decisive on
the development block than EUR/USD's own near-miss. USD/JPY shows neither this pattern nor its opposite,
landing on a flat null throughout. **A plausible, undecided explanation, offered but not established**: this
could reflect NFP's own information content being substantially pre-absorbed via the extensive pre-release
leading-indicator process this track's own Kathy Lien corpus repeatedly describes (already offered in USD/JPY-
O's own results) — if genuine anticipatory positioning ahead of NFP releases is stronger for EUR/USD and
GBP/USD than for USD/JPY specifically (plausibly connected to the depth and frequency with which the corpus's
own reactive-trading process is demonstrated on EUR crosses relative to yen crosses), this could produce a
systematically *muted*, not merely absent, NFP-day reaction for those two pairs specifically. This is
speculative and not tested here — a dedicated hypothesis isolating pre-release positioning intensity by pair
would be required to check it, named as a legitimate future candidate, not pursued this round (RESEARCH_RULES.md 0.7).

**Contrasted with the FOMC meeting-tier family's own strong, tightly-clustered cross-pair consistency** (all
three pairs significant on development, 37-43bp, all in the *same* predicted direction), the NFP family shows
the opposite kind of cross-pair pattern: not a uniform confirmation, and not even a uniform absence of effect,
but a genuine, disclosed 2-of-3-pair *reversal* of the predicted sign on development, with USD/JPY as the
outlier this time (rather than USD/JPY being the outlier pair as it was in several other already-closed
families in this track). No prior hypothesis's own disposition changes as a result of this synthesis
(RESEARCH_RULES.md 0.7 — cross-hypothesis synthesis, not a reopening).

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=17`. **GBP/USD variant budget: 17 of 40 used, 23
remaining.**
