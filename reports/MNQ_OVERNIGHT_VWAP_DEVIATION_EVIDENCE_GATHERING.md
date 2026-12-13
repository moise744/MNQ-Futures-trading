# MNQ — RTH Open Deviation from the Overnight Session's Own VWAP

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.48)
**Status:** Discovery-phase screen, deliberately selective (per the owner's own explicit direction to slow down, 2026-09-05). Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_overnight_vwap_deviation_evidence_gathering.py`

## 1. Motivation

A carefully-considered candidate, distinct from three already-tested constructions: the overnight high/low sweep-failure-reclaim screen (v21.6, uses range extremes, not a volume-weighted average); the RTH-session VWAP-deviation screen (v22.25, measures deviation from the *current day's own still-forming* VWAP, not a completed prior session); and the overnight gap-fill screen (v22.26/v22.43, measures displacement from a single closing tick, not a volume-weighted summary of the whole overnight session). This screen tests whether the RTH open's own deviation from the *completed* overnight session's own VWAP — a single, cleanly available number by the time RTH opens — predicts the day's early direction.

## 2. Mechanism and named loser (Part II §II.6)

**Reversion account**: the overnight VWAP represents where the broadest volume-weighted consensus traded during the (thinner, but not volume-free) overnight session; the RTH open often reflects a burst of opening-auction-like activity that can temporarily overshoot that consensus, reverting back as RTH's own deeper liquidity reasserts a more considered price. **Continuation account**: a genuine displacement at the open reflects new information specifically arriving around the open (scheduled data, other markets closing/opening), which the RTH session should continue pricing in rather than erase. Both tested with equal seriousness.

## 3. Construction

Overnight-session VWAP computed via the efficient, binary-search-based window-slicing pattern from v21.6, extended to a volume-weighted typical-price average rather than a high/low. RTH open's own deviation from that VWAP, z-scored against a trailing 20-trading-day rolling standard deviation (causal, shifted). Extreme decile (top/bottom 10%) defines the event; forward return at 5/10/15/30/60 minutes signed onto the deviation's own direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | n | 5m | 10m | 15m | 30m | 60m |
|---|---|---|---|---|---|---|
| Dev | 152 | −0.000097 (0.76) | −0.000293 (0.46) | −0.000465 (0.20) | −0.000929 (**0.011**) | −0.001019 (**0.047**) |
| Val | 156 | −0.000144 (0.41) | −0.000261 (0.34) | −0.000146 (0.74) | −0.000510 (0.27) | −0.000418 (0.40) |

## 5. Interpretation

**A genuinely clean directional signature, though it does not clear the two-gate standard.** All ten cells (5 horizons × 2 blocks) lean reversion — no sign flip anywhere, a notably cleaner consistency than most screens in this program. Development shows a sensible, *strengthening-with-horizon* shape (weak and non-significant at 5–15 minutes, reaching significance at 30 and 60 minutes) — consistent with the proposed mechanism of a slow-building correction as RTH's own deeper liquidity gradually reasserts itself, rather than an instantaneous microstructure effect that would be expected to fade quickly. Validation stays correctly signed at every horizon but never approaches significance (best p=0.27, also at 30 minutes — the same horizon that was strongest in development).

**Classified MARGINAL.** The full sign consistency and the horizon-scaling shape are genuinely more encouraging than most of this program's other non-replicating candidates, but validation not clearing significance at any horizon means this does not meet the two-gate bar.

## 6. Addendum (2026-09-05) — parameter-robustness grid and a deliberate year-by-year replication exception

Given the unusually clean sign consistency above, two further checks were run — not to chase significance, but per Part I §11's own threshold-artifact-risk discipline and the precedent already established for similarly close candidates in this program (v19.21's own "deliberate replication exception... given the closeness and consistency").

**Robustness grid** (`mnq_overnight_vwap_deviation_robustness_check.py`): a pre-specified 3×3 grid (z-score window ∈ {10, 20, 30} trading days × extreme threshold ∈ {5%, 10%, 15%}), tested on the pooled 2020–2025 sample at the 60-minute horizon.

| Window | 5% | 10% | 15% |
|---|---|---|---|
| 10d | −0.000672 (0.144) | −0.000578 (0.072) | −0.000495 (**0.049**) |
| 20d | −0.001024 (**0.021**) | −0.000703 (0.069, original) | −0.000497 (0.070) |
| 30d | −0.000941 (0.068) | −0.000762 (**0.034**) | −0.000189 (0.489) |

**All 9 of 9 cells lean reversion — no sign flip anywhere across the entire grid**, with 3 of 9 independently clearing significance on the pooled sample. This is a genuinely clean pass of the threshold-artifact-risk check — the original (20-day, 10%) choice sits comfortably within a stable region, not an isolated peak.

**Year-by-year replication** (`mnq_overnight_vwap_deviation_replication_by_year.py`), using the frozen original (20-day, 10%) construction at the 60-minute horizon:

| Year | n | mean signed ret | p | Lean |
|---|---|---|---|---|
| 2020 | 48 | −0.001797 | **0.042** | Reversion |
| 2021 | 52 | −0.000475 | 0.485 | Reversion |
| 2022 | 52 | −0.000851 | 0.344 | Reversion |
| 2023 | 52 | +0.000163 | 0.769 | Continuation |
| 2024 | 52 | −0.000158 | 0.372 | Reversion |
| 2025 | 52 | −0.001408 | 0.081 | Reversion |

**5 of 6 years reversion-signed, 1 individually significant (2020).** 2023 is the lone dissenter, but its own point estimate (+0.000163) is essentially flat rather than a strong opposite-signed contradiction — closer to "no effect that year" than a genuine reversal.

**Taken together, this is now the second-most corroborated non-two-gate-passing candidate in this program's own record** (after `MNQ_CAA1` itself): full temporal sign-consistency (10/10, original test), full parameter-grid sign-consistency (9/9), and 5/6-year replication with only a near-zero dissent. **The classification remains MARGINAL** — the binding constraint is unchanged: the original validation block never clears significance at any individual horizon, and per this program's own repeatedly-learned lesson (Part I §10), consistency checks strengthen confidence that a real, small effect may be present, but do not substitute for an independently-significant validation result. This candidate is flagged as the most promising MARGINAL result to revisit if a genuinely new angle (a different validation window, more data, or a materially different confirmation approach) becomes available.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
