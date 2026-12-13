# MNQ LOW-CLV/Reversal × Trend-vs-Range Regime Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.409)
**Track:** Track B, autonomous continuation — Phase 3/4 of the owner-directed research-strategy revision (v22.408)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

The first genuine "does market state make pattern X informative" test under the new v22.408 research framework — a multi-day TREND-VS-RANGE regime classifier (a genuine state variable, not a discrete trigger event) applied to the program's own best current lead: the LOW-CLV/REVERSAL directional-probability finding (v22.407, PROMISING/EXPLORATORY, reinforced by full parameter-robustness and a cost-surviving pooled point estimate, v22.409). Genuinely distinct from every prior gap-fill/CLV conditioning attempt this program has run — none used a multi-day trend/range regime classifier.

Mechanism, both tested with equal seriousness: the classical account predicts mean-reversion patterns like LOW-CLV/REVERSAL should concentrate their own edge in a RANGING regime (price oscillating without persistent momentum, where a weak close is more likely a temporary imbalance that corrects) and weaken or reverse in a TRENDING regime (where a weak close may instead reflect genuine, still-unfolding directional pressure that continues).

## 2. Construction

TREND regime classifier = Kaufman's Efficiency Ratio over a trailing 10-trading-day window (net move / sum of absolute daily moves, causal, fully known before the next day begins). Reuses `build_daily()` from the CLV module verbatim for the LOW-CLV/REVERSAL event population; median-split within each block into RANGING (bottom half) and TRENDING (top half). Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — no consistent discrimination, opposite of the classical ordering where anything clears significance

| Block | Regime | n | P(continuation=down) | prob p | mean REVERSAL return | ret p |
|---|---|---|---|---|---|---|
| Dev | RANGING | 132 | 0.4242 | 0.1080 | −12.10bp | 0.2047 |
| Dev | TRENDING | 123 | 0.4472 | 0.1733 | −16.45bp | 0.0807 |
| Val | RANGING | 125 | 0.4560 | 0.2480 | −15.12bp | 0.1120 |
| Val | TRENDING | 132 | **0.4015** | **0.0247 SIG** | −5.24bp | 0.5127 |

Development shows neither regime clearing significance on either metric, with TRENDING actually holding the (non-significantly) larger point estimate on the mean-return metric — the opposite of the classical prediction. Validation's only significant cell is TRENDING, again the opposite ordering from the classical prediction; RANGING shows nothing.

**Year-by-year, RANGING group**: only 2020 individually significant (p=0.0000); 2021 is exactly at chance (P=0.5000); 2022 flips to weak continuation-leaning (P=0.5641); 2023-2025 non-significant and inconsistent. No stable pattern.

## 4. Classification

**NULL for the discrimination hypothesis** — the classical "mean-reversion concentrates in ranging regimes" account is not confirmed; where anything clears significance (validation's TRENDING cell), it points the opposite way. Does not alter the underlying LOW-CLV/REVERSAL candidate's own PROMISING/EXPLORATORY classification, which stands entirely on its own already-established evidence (v22.407/409) and is unaffected by this conditioning attempt.

## 5. Interpretation

Matches this program's own repeated, well-documented non-generalizing-ordering pattern for regime-discrimination attempts (v22.2, v22.74, v22.109, v22.211, v22.331) — a theoretically sensible conditioning variable, tested honestly, that fails to cleanly separate a real base effect into a stronger and weaker sub-population. The LOW-CLV/REVERSAL edge appears fairly uniform across the trend/range dimension tested here, similar to how `MNQ_CAA1`'s own edge showed no clean discrimination across five independent conditioning attempts (v22.19-21). This is itself useful negative evidence under the new v22.408 framework's own phase 4 — not every regime dimension will discriminate a real base effect, and this is reported honestly as such.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
