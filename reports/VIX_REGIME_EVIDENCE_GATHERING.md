# Evidence-Gathering: VIX-Level Regime-Conditioning Candidate — Disconfirmed at Discovery Stage

**Not a pre-registered hypothesis test.** Follows this project's own established two-stage precedent
(Hypothesis M and the COT contrarian-flow candidate both had a design-stage evidence-gathering check before
any pre-registration was written). **Result: the candidate's own predicted relationship does not hold in this
project's data, and what does appear is unstable across horizons and regimes — not carried forward to
pre-registration.** No variant-budget trial consumed.

## 1. The candidate, and why it was checked

Prompted directly by RESEARCH_RULES.md v16.0: with the stop-affordability filter removed, multi-week/month
macro-conditioned mechanisms (RESEARCH_RULES.md §0.16's "macroeconomic forces" row) are now philosophically admissible
at Stage 1 without needing to worry about implied stop width up front. VIX level — a freely available,
external, broad-market fear/complacency gauge — as a regime-conditioning input for MNQ's own subsequent
returns is a real, published academic claim (Giot 2005 and related variance-risk-premium literature: high
VIX levels tend to precede above-average subsequent equity returns; low VIX levels tend to precede
below-average returns — a forced-selling-exhaustion/complacency-correction mechanism). This is distinct from
the already-tested-and-rejected VIX-futures-roll-yield candidate (`ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md`
§4.6, about harvesting term-structure premium by being short VIX itself) and from Hypothesis M (MNQ's own
single-session price-based capitulation trigger, not an external volatility gauge).

**Data acquired and verified**: daily VIX closes, 2020–2023, from Yahoo Finance's public chart API (no
authentication required), saved to `data/vix/`. Verified against a known, widely-documented ground truth
before use — VIX's all-time closing high, 82.69 on 2020-03-16 (the COVID-crash peak) — matched exactly in the
downloaded data before being trusted (`scripts/build_vix_dataset.py`).

## 2. Checks performed (`scripts/vix_regime_evidence_gathering.py`)

VIX's causal trailing-252-day percentile rank was computed for each MNQ trading day (never using future VIX
information), then forward MNQ returns at 5/20/60-day horizons were compared across VIX-percentile regimes.

### Check 1 — do the extremes behave as Giot's mechanism predicts?

| Horizon | Overall mean (pts) | High-VIX (≥90th pctile) mean | p (vs overall) | Low-VIX (≤10th pctile) mean | p (vs overall) |
|---|---|---|---|---|---|
| 5d | +22.03 | +45.79 | 0.716 | **+77.47** | **0.006** |
| 20d | +72.99 | +156.22 | 0.360 | **+306.05** | **<0.001** |
| 60d | +156.50 | **−728.53** | **<0.001** | **+807.84** | **<0.001** |

**Low-VIX days show strong, significant, positive forward returns at every horizon — not the below-average
returns Giot's mechanism predicts.** High-VIX days show a positive but not-significant effect at 5d/20d, then
flip to a **strongly negative, highly significant** −728.53-point mean at 60 days — the opposite sign from the
"buy fear" mechanism, and an internal inconsistency (sign flipping with horizon) that a stable mechanism
should not produce.

### Check 2 — full-range correlation, not just the extremes

| Horizon | n | Pearson r (VIX pctile, fwd return) | p |
|---|---|---|---|
| 5d | 749 | −0.082 | 0.025 |
| 20d | 734 | −0.166 | <0.001 |
| 60d | 694 | −0.432 | <0.001 |

**The correlation is negative and significant at every horizon — the opposite direction from the mechanism
under test.** Higher VIX percentile associates with *lower*, not higher, subsequent MNQ returns in this
sample.

### Check 3 — regime breakdown (per RESEARCH_RULES.md §0.8's multi-regime disclosure discipline)

20-day correlation by year: 2021 r=−0.041 (p=0.514, essentially flat), 2022 r=+0.180 (p=0.004), 2023
r=+0.197 (p=0.003). **The relationship is not stable even in sign across sub-periods** — flat in 2021,
positive (Giot-consistent) in 2022/2023, and the pooled full-sample result is dominated by a strongly negative
relationship that neither single year individually reproduces at this horizon.

## 3. Interpretation

This is not a near-miss or an underpowered null — it is a **wrong-signed, internally inconsistent result**.
The most plausible honest explanation: this project's 2020–2023 window contains both a sharp, V-shaped shock
(the 2020 COVID crash, where elevated VIX genuinely was followed by a fast, strong recovery — consistent with
Giot) and a prolonged, grinding 2022 bear market (where elevated VIX persisted for many months without a
quick recovery within a 60-day window) — two structurally different volatility episodes that this simple,
unconditional VIX-percentile framing cannot distinguish, and whose combination produces an unstable, sign-
flipping aggregate result rather than a clean confirmation or a clean rejection.

**This candidate is not carried forward to pre-registration**, and — per RESEARCH_RULES.md §0.7's discipline against
re-specifying after seeing an unfavorable result — the apparent *opposite* pattern (low VIX associating with
strong continuation, closer to a volatility-clustering/momentum story than Giot's mean-reversion story) is
**not** adopted as a new hypothesis on the strength of this same look at the data. If a low-VIX-continuation
candidate is ever pursued, it must be independently motivated, mechanism-developed, and pre-registered on its
own terms — not smuggled in as a reinterpretation of a evidence-gathering check that set out to test something
else.

## 4. Disposition

**Closed at the Discovery stage, honestly, without forcing a trial.** No variant-budget cost (39/45 unchanged,
6 remaining). Data infrastructure (`data/vix/`, `scripts/build_vix_dataset.py`) is preserved as a reusable
project asset regardless of this outcome — VIX data is now available for any future, independently-motivated
candidate that needs it.
