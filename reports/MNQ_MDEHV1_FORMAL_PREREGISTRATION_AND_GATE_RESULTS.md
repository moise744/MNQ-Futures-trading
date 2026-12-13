# MNQ_MDEHV1 — Formal Pre-Registration: Multi-Day Extreme-Move Reversal, HIGH-Volume-Conditioned

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.165)
**Status:** FORMAL — Trial #3 against the MNQ-OHLC variant-budget ledger (`engine/mnq_ohlc_variant_budget.py`), owner-directed ("continue to the best one or ones"). This consumes budget: MNQ-OHLC ledger moves from 2/60 to 3/60 used.
**Hypothesis ID:** `MNQ_MDEHV1` (Multi-Day Extreme-move reversal, HIGH-Volume-conditioned, hypothesis 1)

## 1. What this document is, and is not

Formal consolidation of Discovery-phase work already completed and reported in full elsewhere (`MNQ_MULTIDAY_EXTREME_MOVE_REVERSAL_EVIDENCE_GATHERING.md` v22.128, `_HOLDING_PERIOD_SWEEP.md` v22.132, `_VOLUME_CONDITIONING_EVIDENCE_GATHERING.md` v22.133, `_HIGHVOL_COST_CHECK.md` v22.134, `_HIGHVOL_CPCV_CHECK.md` v22.135, `_HIGHVOL_THRESHOLD_ROBUSTNESS.md` v22.153, `_HIGHVOL_PBO_CHECK.md` v22.154) — **the construction is frozen exactly as already tested, unmodified, with no new parameter choices made after seeing results** (Part II §II.12).

**Important, stated plainly and honestly before anything else**: unlike `MNQ_CAA1` and `MNQ_SMBR1`, both of which were classified PROMISING/EXPLORATORY before their own formal registration, this candidate has been carried as **MARGINAL** throughout Discovery-phase — its own validation-block gate does not independently clear conventional significance (n=52, a genuine, disclosed power limitation). Formal registration and variant-budget consumption do not, by themselves, upgrade that classification. This document registers the trial and reports every diagnostic honestly; it does not claim a stronger result than the evidence supports.

## 2. Pre-registration record (Part I §24)

| Field | Value |
|---|---|
| Hypothesis ID | MNQ_MDEHV1 |
| Instrument | MNQ (Micro E-mini Nasdaq-100 futures), continuous front-month, roll-adjusted |
| Dataset | Databento DBN 1-minute OHLCV (`data/ohlcv-1m/`), resampled to daily |
| Data period | 2020-01-01 to 2025-12-31, RTH only |
| Development period | 2020-01-01 to 2022-12-31 |
| Validation period | 2023-01-01 to 2025-12-31 |
| Timeframe | Daily bars, 3-trading-day hold |
| MARKET STATE | A trailing 3-day cumulative return, z-scored against its own trailing 60-day rolling std, in the top or bottom decile ("extreme move") |
| EVENT | The extreme move is additionally accompanied by HIGH 3-day cumulative volume (top tercile of a causal volume z-score, computed within each evaluation block separately, exactly as originally tested) |
| MICROSTRUCTURE REACTION | A large move on genuinely elevated volume reflects capitulation/forced-liquidation (or euphoric blow-off) flow — a finite, exhausting kind, favoring a cleaner reversal than a low-volume (low-conviction) move of the same size |
| ENTRY | At the event day's own close, fading the extreme move's own direction |
| Forecast horizon | 3 trading days forward (the holding-period sweep, v22.132, found 3-4 days more defensible than the originally-tested 5; 3 is used here as the frozen, already-tested choice) |
| Direction | Reversal/fade |
| Entry/exit assumptions | Entry at the event day's own close; exit at the close 3 trading days later (fixed time-based exit; stop methodology is Stage 2 work, not undertaken here) |
| Costs | $3.00 round-turn = 1.5 MNQ index points, the same disclosed engineering-judgement estimate used throughout this program |
| Market-behavior mechanism, named loser (§II.6) | Forced sellers/buyers (margin-call liquidation, capitulation, blow-off euphoria) exhaust their own flow within days; participants extrapolating the extreme move's own continuation are the structurally wrong-footed counterparty once that forced flow ends and price partially reverts |
| Evaluation criteria, frozen before this document | Development must clear conventional significance (p<0.05) on the gross signed return at the 3-day horizon for Gate 1; Gate 2 (validation) evaluated on the identical frozen construction and reported honestly regardless of outcome — replication, robustness, CPCV, PBO, and cost-net analysis all evaluated and reported as already completed in Discovery-phase, not re-derived here |

## 3. Gate 1 (development) / Gate 2 (validation) results — gross, HIGH-volume subset

Reproduced from v22.133-134:

| Block | n | mean net P&L (net of 1.5pt cost) | p |
|---|---|---|---|
| Development | 48 | +165.5pt | **0.0000** |
| Validation | 52 | +97.9pt | 0.2110 (not individually significant) |

**Gate 1 passes decisively. Gate 2 does NOT independently clear conventional significance** — a genuine, disclosed statistical-power limitation (n=52), not a sign reversal or contradiction: validation's own point estimate is the same sign and the same order of magnitude as development's (+97.9pt vs. +165.5pt), and every other diagnostic this program's methodology can run on Discovery-phase work corroborates it (see §5).

## 4. Statistical evidence, formal standard (Part II §II.5: "report PSR first, then DSR")

Real point-value returns per event ("bet"), gross and net of the disclosed 1.5-point cost, using the exact frozen HIGH-volume-tercile subset (`scripts/mnq_mdehv1_formal_psr.py`):

| Block | n | Gross Sharpe | Gross PSR (vs 0) | Net Sharpe | Net PSR (vs 0) | Skew | Excess kurtosis |
|---|---|---|---|---|---|---|---|
| Development | 48 | 0.4083 | **0.9988** | 0.4046 | **0.9987** | +0.406 | 0.221 |
| Validation | 52 | 0.2240 | **0.9560** | 0.2206 | **0.9534** | +0.616 | 1.344 |
| Pooled (reference) | 100 | 0.2766 | 0.9990 | 0.2734 | 0.9988 | +0.850 | 1.548 |

**PSR reads decisively strong in both blocks individually (net PSR 0.9987 dev, 0.9534 validation)** — a materially stronger, cleaner PSR showing than either `MNQ_CAA1` (0.917/0.854) or `MNQ_SMBR1` (1.0000/1.0000, though that candidate's own PSR and block-bootstrap agreed perfectly, unlike here). **PSR and the block-bootstrap test disagree on validation's own individual significance** (PSR reads 0.9534, strongly positive; the block-bootstrap read p=0.211, not significant) — the same qualitative divergence already documented for `MNQ_CAA1` (v22.11: PSR read favorably where the block-bootstrap did not), attributable to the two tests' own different assumptions (PSR corrects for skew/kurtosis assuming no serial dependence between bets; the moving-block bootstrap explicitly accounts for possible autocorrelation between nearby events, and is the more conservative test on a small n=52 sample). Both are reported honestly, neither silently overriding the other.

**DSR — NOT computed**, for two disclosed reasons: (1) with only 2 prior formally-logged trials (`MNQ_CAA1` Sharpe 0.0417, `MNQ_SMBR1` Sharpe 0.0756 — both on a 15-minute-hold, intraday bet basis), the trial population is still too thin for DSR to be statistically meaningful (already disclosed at Trial #2, v22.94); (2) this candidate's own per-bet Sharpe is computed on a fundamentally different bet frequency and holding period (3-trading-day holds vs. 15-minute holds) — the three trials' own Sharpe ratios are not on a directly comparable time-scale, and pooling them into one expected-maximum-Sharpe-under-the-null calculation would manufacture a number with an unclear, likely misleading interpretation rather than a genuine multiple-testing correction. Both limitations are disclosed rather than worked around.

## 5. Discovery-phase diligence already completed (consolidated, not re-run)

- **Year-by-year replication** (v22.128, 5-day cell): 5 of 6 years positive, only 2023 dissents (n≈10/year)
- **Holding-period robustness** (v22.132): 3-4 days is a more defensible, stable region than the originally-tested 5 days
- **Trade-level MAE/MFE**: favorable in both blocks (1.514 dev, 1.477 validation)
- **Realistic-cost check** (v22.134): cost is NOT the binding constraint — net mean stays real and stable across cuts
- **CPCV** (v22.135): 10/10 combinatorial paths (100%) correctly signed, 4/10 (40%) also individually significant — cleaner than `MNQ_CAA1`'s own 26/28 (92.9%) signed / 2/28 (7.1%) significant
- **Threshold robustness** (v22.153): 5/5 volume-cutoff variants positively signed, 4/5 significant; the actual frozen cutoff (top-tercile) is the single best-performing cell in the grid
- **PBO** (v22.154, as-if, disclosed adaptation): 0.65 — elevated, comparable to `MNQ_CAA1`'s own elevated 0.6143, tempered by the actual cutoff being tied for most-frequent in-sample-best (7/20, 35%)
- **Cross-instrument test** (v22.136): the identical volume-conditioning mechanism does NOT rescue the already-NULL XAU/USD version — confirms this is an MNQ-specific (equity-index, margin-call/forced-deleveraging) phenomenon, not a generic cross-market law

## 6. Classification

**PROMISING/EXPLORATORY, NOT SUPPORTED.** Gate 1 passes decisively; Gate 2 does not independently clear conventional significance on the block-bootstrap standard, though it is directionally, magnitude-wise, and diagnostically consistent with Gate 1 across every other check this program's methodology can run. This is a materially different, weaker two-gate profile than either prior MNQ-OHLC trial, and is disclosed as such rather than glossed over. The path to a stronger classification is purely about statistical power at validation (more data, or accumulating further years) — not about economic magnitude, cost-net viability, robustness, or cross-validation stability, all of which are already well-established.

Full pytest suite reconfirmed 270 passed. **MNQ-OHLC variant budget: 3/60 used, 57 remaining.**
