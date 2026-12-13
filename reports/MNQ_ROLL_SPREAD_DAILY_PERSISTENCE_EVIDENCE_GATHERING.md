# MNQ Roll-Implied-Spread Daily Persistence (Illiquidity Clustering) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.398)
**Track:** Track B, autonomous continuation (fresh magnitude classifier — illiquidity persistence, not volatility/range)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

Extends the already-validated "coiled spring" persistence chain — now confirmed across overnight range/swing-density (v22.381/382), full-day RTH range (v22.379), and 30-minute RTH range blocks (v22.166) — to a data channel never yet tested for its *own* day-to-day persistence: Roll's (1984) implied bid-ask spread (v22.290, already validated as an intraday magnitude classifier predicting *forward realized volatility*, but never tested for whether the day's own average illiquidity level persists into the following day's own average). This is a genuinely distinct question from v22.290's own finding: "illiquidity predicts volatility" is a cross-variable relationship; "illiquidity predicts tomorrow's illiquidity" is a same-variable persistence question, well documented in the market-microstructure literature as a real, separate phenomenon from volatility clustering.

## 2. Construction

Reuses `build_panel()` from `mnq_roll_implied_spread_volatility_evidence_gathering.py` verbatim (the already-verified causal, day-boundary-respecting Roll-spread estimator — 20-bar rolling covariance of consecutive close-to-close price changes, per-day, no cross-day contamination). The per-bar `roll_spread` column is aggregated to one mean value per RTH trading day, causally normalized by a trailing 20-day rolling average (shifted one day), terciled within each block; forward target = the following trading day's own mean Roll spread. Question A (magnitude) ONLY.

**Construction verified against a hand-built synthetic boundary case before trusting any real-data result**: 30 synthetic days with a strictly-increasing mean roll_spread (1, 2, ..., 30) confirmed the trailing-average's own causal shift (never includes the current day) and the forward-target shift (always the immediately following day) — 0 errors.

## 3. Result — a genuine two-gate pass, decisive on both metrics

| Block | n LOW-illiquidity days | n HIGH-illiquidity days | LOW mean next-day roll_spread | HIGH mean next-day roll_spread | diff | p |
|---|---|---|---|---|---|---|
| Dev (2020–2022) | 252 | 252 | 2.3036 | 3.4682 | +1.1646 | **0.0000** |
| Val (2023–2025) | 257 | 258 | 3.1762 | 4.3128 | +1.1366 | **0.0000** |

Both blocks decisively significant, same sign (persistence — a high-illiquidity day is followed by a materially more illiquid next day than a low-illiquidity day), remarkably consistent magnitude across both blocks.

**Year-by-year replication:**

| Year | n LOW | n HIGH | diff | p |
|---|---|---|---|---|
| 2020 | 80 | 80 | +1.2059 | **0.0020** |
| 2021 | 86 | 86 | +1.1731 | **0.0000** |
| 2022 | 86 | 86 | +0.8677 | **0.0010** |
| 2023 | 86 | 86 | +0.6628 | **0.0000** |
| 2024 | 87 | 87 | +0.9097 | **0.0030** |
| 2025 | 85 | 85 | +2.2312 | **0.0000** |

**All 6 individual years significant, zero dissent** — the cleanest replication shape this program has repeatedly documented for its best magnitude classifiers (activity-clustering v22.1, range-persistence v22.166/379, overnight range/swing-density v22.185/372/381/382).

**Redundancy check against the already-validated daily RTH-range persistence classifier (v22.379)**: on the full 2020-2025 overlap (n=1,527), correlation r=0.5533, r²=0.3062 — a real but moderate overlap (~31% of variance shared), leaving ~69% of variance genuinely distinct. This sits comfortably alongside this program's own already-established range of "meaningfully distinct but related" classifier-pair overlaps (e.g. overnight volume vs. overnight range, r²=0.541; overnight range vs. overnight swing-density, r²=0.0997) — a real, largely-independent illiquidity-clustering dimension, not a redundant restatement of price-range clustering.

## 4. Classification

**PROMISING/EXPLORATORY for magnitude, decisively** — a genuine, well-corroborated two-gate pass with 6/6-year replication and zero sign instability, matching this program's own cleanest evidentiary shape. Explicitly Question A ONLY — no directional claim, and this construction has not been paired with any directional target.

## 5. Interpretation

MNQ's own effective bid-ask spread (as estimated by the classical Roll bid-ask-bounce measure) clusters over time at daily resolution, independent of — though moderately related to — its own price-range clustering. This is a genuinely new dimension of the "coiled spring" account this program has now validated across five distinct sampling resolutions (30-minute intraday, overnight session, full RTH day, now confirmed to hold for a liquidity measure specifically rather than only a volatility/range measure) — consistent with the standard microstructure-literature finding that liquidity provision itself is a persistent, slow-moving state variable, not merely a byproduct of contemporaneous volatility.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
