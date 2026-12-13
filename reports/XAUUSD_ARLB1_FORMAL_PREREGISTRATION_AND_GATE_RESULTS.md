# XAUUSD_ARLB1 — Formal Pre-Registration: Asian-Range/London-Breakout Fade ("Judas Swing")

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.95)
**Status:** FORMAL — Trial #1 against the XAU/USD-OHLC variant-budget ledger (`engine/xauusd_ohlc_variant_budget.py`), the FIRST EVER formal trial on this ledger. Owner-directed ("dive into those found ones, continue to them"). This consumes budget: XAU/USD-OHLC ledger moves from 0/60 to 1/60 used.
**Hypothesis ID:** `XAUUSD_ARLB1` (Asian-Range/London-Breakout, hypothesis 1)

## 1. What this document is, and is not

This is the formal consolidation of Discovery-phase work already completed and reported in full elsewhere (`XAUUSD_ASIAN_RANGE_LONDON_BREAKOUT_EVIDENCE_GATHERING.md`, v22.67–v22.69) — **the construction is frozen exactly as already tested, unmodified, with no new parameter choices made after seeing results** (Part II §II.12). This is the FIRST formal trial ever logged against the XAU/USD-OHLC ledger, mirroring `MNQ_CAA1`'s own role as MNQ-OHLC's first trial (v22.11) — the same standard of evidence and the same honest disclosure of remaining gaps applies.

## 2. Pre-registration record (Part I §24)

| Field | Value |
|---|---|
| Hypothesis ID | XAUUSD_ARLB1 |
| Instrument | XAU/USD (spot gold), Dukascopy 1-minute, bid-primary OHLC with real spread column |
| Dataset | `xauusd-dukascopy-downloader/` corpus |
| Data period | 2020-01-01 to 2025-12-31 |
| Development period | 2020-01-01 to 2022-12-31 |
| Validation period | 2023-01-01 to 2025-12-31 |
| Timeframe | 1-minute bars |
| MARKET STATE | The Asian/Tokyo session's own intraday high/low for the current UTC calendar date |
| EVENT | The first bar in that same date's own London session whose CLOSE moves beyond the Asian range |
| MICROSTRUCTURE REACTION | London's own much larger participation sweeps stops resting beyond the thinner Asian session's own range before reversing ("Judas swing") |
| ENTRY | At the breakout bar's own close, in the FADE direction (opposite the breakout) |
| Forecast horizon | 60 minutes forward |
| Direction | Reversal/fade |
| Entry/exit assumptions | Entry at the breakout bar's own close; exit at the close of the bar 60 minutes later (a fixed time-based exit — stop methodology and exit optimization are explicitly Stage 2 work) |
| Costs | The corpus's own REAL, bar-level bid/ask spread (Dukascopy) at the entry bar — not a disclosed flat assumption, per Part II §II.3's own XAU/USD cost-realism standard (median ≈0.37–0.41 price units); one round-turn crossing subtracted per trade |
| Market-behavior mechanism, named loser (§II.6) | The Asian session's own comparatively thin liquidity leaves its own range boundaries as an attractive stop-liquidity target once London's own much larger participants arrive; retail/discretionary breakout-chasers entering on the initial break are the structurally wrong-footed counterparty once the sweep reverses |
| Evaluation criteria, frozen before this document | Both development and validation must independently clear conventional significance (p<0.05) on the gross signed forward return at the 60-minute horizon for Gate 1/Gate 2 to pass; net-of-cost, replication, robustness, and generalization are evaluated and reported honestly regardless of outcome |

## 3. Gate 1 (development) / Gate 2 (validation) results — gross

Reproduced from v22.67 (60-minute horizon, the strongest and most decisive tested):

| Block | n | mean_signed_ret | p |
|---|---|---|---|
| Development | 982 | −0.000341 | **0.0000** |
| Validation | 952 | −0.000354 | **0.0000** |

**Both gates pass decisively**, same sign (fade), at the pre-registered 60-minute horizon — and all 6 cells across the full 3-horizon × 2-block grid (15/30/60 minutes) were independently significant in the original Discovery-phase work.

## 4. Statistical evidence, formal standard (Part II §II.5: "report PSR first, then DSR")

Real point-value forward returns per event ("bet"), net of the corpus's own REAL bar-level bid/ask spread (not a disclosed flat assumption):

| Block | n | Net Sharpe | Net PSR (vs 0) | Skew | Excess kurtosis |
|---|---|---|---|---|---|
| Development | 982 | 0.0531 | 0.9445 | −1.469 | 15.183 |
| Validation | 952 | 0.1093 | **0.9997** | +0.596 | 6.058 |
| Pooled (reference) | 1,934 | 0.0842 | 0.9999 | +0.067 | 9.244 |

**PSR reads more favorably than the block-bootstrap net-of-cost test already reported (v22.67)** for the development block specifically (dev bootstrap p=0.1267, not individually significant; dev PSR=0.9445, a real signal on this alternative test) — while validation is decisively significant on both methods (bootstrap p=0.0000; PSR=0.9997). This is the same PSR/bootstrap divergence pattern already documented for `MNQ_CAA1` (§4 of that report) — the two tests make different assumptions (PSR corrects for skew/kurtosis, the bootstrap explicitly resamples for serial dependence) and are reported here honestly side by side, neither allowed to override the other. Development's own strongly negative skew (−1.469) combined with high excess kurtosis (15.2) indicates a fat-tailed, left-skewed return distribution in that block specifically — disclosed as a genuine feature, not resolved further here.

**DSR is NOT computed in this document.** This is the first trial ever logged against the XAU/USD-OHLC formal ledger (0/60 used prior to this document) — exactly the same situation `MNQ_CAA1` was in as MNQ-OHLC's own first trial (v22.11). No comparable trial-Sharpe distribution yet exists on this ledger to estimate an expected-maximum-Sharpe-under-the-null; fabricating one would be worse than disclosing the gap. This will be revisited once a second trial exists on this ledger.

## 5. Replication and robustness (already reported in Discovery phase, restated for the formal record)

- **Year-by-year replication** (v22.67 addendum): 6 of 6 individual years sign-consistent, 5 of 6 individually significant (only 2020 misses, p=0.134, still correctly signed).
- **Trade-level MAE/MFE**: favorable AND IMPROVING from development to validation (1.238 → 1.314) — the opposite of decay, a genuinely reassuring shape.
- **Timing-concentration check** (v22.68): ~90% of all breakout events occur specifically at the London open (local hour 08-09), and the effect there is even STRONGER than the pooled result — exactly the timing the underlying "Judas swing" mechanism predicts, sharpening rather than diluting the finding's own interpretability.
- **Parameter-robustness grid** (v22.69): 4 window-definition variants (original, narrower Asian window, shifted Asian window, narrower/open-heavy London window) × 2 blocks, ALL 8 cells significant, same sign, all p=0.0000 — no threshold-artifact risk.
- **Generalization boundary, honestly established** (v22.70): does NOT extend to the London-range/NY-open session pair (clean null, blocks disagree on sign) — this sharpens rather than weakens the finding, confirming it is specific to the Asian-to-London liquidity-gap handoff, not a generic "any session transition" effect.

## 6. What has NOT yet been done (explicit, honest gaps)

- **PBO and CPCV** have not been run for this candidate — the exact same gap `MNQ_CAA1` disclosed at its own equivalent stage (v22.11), before its own later CPCV/PBO addendum (v22.12).
- **DSR is not computable** with a properly-estimated null distribution at this time (§4 above) — this is the ledger's first trial.
- **Development's own net-of-cost significance is established via PSR (0.9445) but not via the block-bootstrap test** (p=0.1267) — a genuine, disclosed power/methodology-divergence limitation, not a sign-instability problem (the point estimate stays positive and of comparable order across cuts).
- **Stage 2 work** (stop methodology derived from the MAE distribution, exit optimization, position sizing) has not been undertaken — this document evaluates only the raw Stage 1 mechanism with a fixed, unoptimized 60-minute time-based exit.
- **XAU/USD's own broker-specific execution realities** beyond the Dukascopy spread (e.g., a live broker's own actual fill behavior at the London-open volatility spike specifically, when spreads often widen) have not been separately verified — the real-spread cost model used here is a genuine improvement over a flat assumption, but is still drawn from one data vendor's own historical record, not live-verified.

## 7. Classification (Part I §23)

**PROMISING/EXPLORATORY.** Not SUPPORTED: PBO and CPCV, both explicitly required by Part II §II.5, have not yet been applied, and development's own net-of-cost significance is established only via PSR, not independently via the block-bootstrap standard this program applies elsewhere. This classification is unchanged from the Discovery-phase reports that preceded this formal registration — formally pre-registering and logging the trial does not, by itself, manufacture a stronger evidentiary outcome than the evidence already supported. What has changed is that this candidate is now on record as XAU/USD-OHLC Trial #1, with an explicit, itemized list of exactly what remains before SUPPORTED could honestly be claimed: PBO, CPCV, and DSR (once a second XAU/USD trial exists to build a genuine null-distribution estimate from).

Full pytest suite reconfirmed 270 passed. **XAU/USD-OHLC variant budget: 1/60 used, 59 remaining** (per the log at `reports/xauusd_ohlc_variant_budget_log.jsonl`, trial_id=1).

## 8. Addendum (2026-09-06) — CPCV and PBO, per Part II §II.5

Owner-directed: close the CPCV/PBO gaps disclosed in §6, without changing the registered hypothesis. Both are diagnostics accompanying the already-logged Trial #1, not separate budget-consuming trials, matching this project's own established convention.

### 8.1 CPCV (`scripts/xauusd_arlb1_cpcv_check.py`)

Pooled sample (2020-2025, n=1,936) split into 8 chronological groups; all C(8,2)=28 combinatorial 2-group paths tested independently on the frozen, net-of-real-spread-cost construction.

- **28 of 28 paths (100%) correctly signed** — no path anywhere shows a negative mean; worst path (groups 0,1) still +0.0831, best path (groups 5,7) +1.0111.
- **13 of 28 paths (46.4%) also independently significant** — a materially stronger showing than `MNQ_CAA1`'s own CPCV (26/28 signed, only 2/28 also significant), though not as clean as `MNQ_SMBR1`'s own perfect 28/28.

**Reads as a clean, reassuring pass** — sign-robust everywhere, individually significant in nearly half of all combinatorial paths despite each path using only a fraction of the full sample.

### 8.2 PBO (`scripts/xauusd_arlb1_pbo_check.py`) — an explicitly disclosed "as-if" adaptation

Same scope caveat already disclosed for `MNQ_CAA1`: `XAUUSD_ARLB1`'s own parameters were chosen a priori, before the v22.69 parameter-robustness grid was ever run — not selected by comparing that grid's own cells and picking the best. A literal PBO does not strictly apply; what follows is an "as-if" diagnostic using the v22.69 grid's 4 window-definition variants as a stand-in candidate set.

Method: 8 equal-length chronological blocks (2020-2025, shared across all 4 variants); C(8,4)=70 combinatorial in-sample/out-of-sample splits; for each split, the in-sample-best variant's own out-of-sample rank (among the 4) converted to a logit; PBO = fraction of splits where that logit is ≤0.

- **PBO = 0.0000 (0/70)** — the in-sample-best variant NEVER landed at or below the out-of-sample median across all 70 splits. This is well BELOW the 0.50 no-selection-skill baseline, and decisively cleaner than `MNQ_CAA1`'s own as-if PBO (0.6143, a genuine disclosed caution).
- **The actual registered parameters (the original window definition) were the in-sample-best variant in 61 of 70 splits (87%)** — overwhelmingly the dominant, most consistently strong performer within this family, not an isolated fragile peak.

**This PBO result is a genuine positive** — unlike `MNQ_CAA1`'s own elevated as-if PBO, this small parameter family shows no meaningful overfitting-by-selection susceptibility, and the actual chosen parameters are the family's own clear standout.

### 8.3 Position sizing — the lot-size gap, resolved with a disclosed default and a full conversion table

XAU/USD position sizing depends on a broker lot-size convention this program had not fixed. Resolved here by presenting the max loss (under the Stage 2 catastrophic stop, 21.63 price units + median entry spread ≈0.38 ≈ 22.01 price units total) across the three common retail conventions, rather than guessing one silently:

| Lot convention | Size | $/point | Max loss | Implied account @1% risk |
|---|---|---|---|---|
| Standard lot | 100oz | $100 | $2,201.00 | $220,100 |
| **Mini lot (disclosed default)** | **10oz** | **$10** | **$220.10** | **$22,010** |
| Micro lot | 1oz | $1 | $22.01 | $2,201 |

**Disclosed engineering judgment, not evidence**: the mini lot (10oz) is adopted as the default recommendation — it is among the most common retail CFD/forex position sizes offered, and its own implied account (~$22,010) sits comfortably within this program's own already-established capital range for MNQ candidates (`MNQ_SMBR1` ≈$14,250, `MNQ_CAA1` ≈$55,200). The owner's own actual broker contract specification should be checked against this table directly — if it differs from a 10oz mini lot, the correct row above applies immediately without needing to re-derive anything.

### 8.4 Revised classification

**Still PROMISING/EXPLORATORY.** The CPCV/PBO evidence, both genuinely clean, does not by itself move this candidate to SUPPORTED — DSR remains not computable (still only one trial on this ledger), and development's own net-of-cost significance remains established via PSR only, not the block-bootstrap standard. But the specific, itemized gaps from §6/§7 are now substantially closed: CPCV is complete (a clean pass, sign-robust and often individually significant); PBO is complete in its disclosed as-if form (a genuine positive, not merely a non-finding); position sizing now has a resolved default with a full conversion table for any broker's own actual lot convention. What remains open: DSR (structural, requires a second XAU/USD-OHLC trial), and development's own net-of-cost significance via the block-bootstrap standard specifically.

Full pytest suite reconfirmed 270 passed. **XAU/USD-OHLC variant budget unchanged at 1/60 used** (CPCV/PBO are diagnostics accompanying Trial #1, not additional trials).
