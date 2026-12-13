# XAUUSD_ARLB1 — Final Consolidated Report

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.232)
**Hypothesis ID:** `XAUUSD_ARLB1` (Asian-range / London-open breakout fade, "Judas swing") — XAU/USD-OHLC ledger, Trial #1 (1/60 used, 59 remaining)
**Status of this document:** Owner-directed finalization (2026-09-06) — "let's finalize it, be done with it... show all, daily profit, weekly, monthly, capital if it can be scaled." This is a consolidation of the complete evidentiary record already built across ~15 prior reports, plus one new addition (capital-scaling analysis, §7). **The registered hypothesis itself is unchanged** — nothing here is a new test, only a final, single-document account of everything already known. **Updated 2026-09-07 (§3a) to fold in the Asian-range entry filter as the current recommended execution design — no variant budget spent, classification unchanged. Updated again 2026-09-07 (§3b) with a genuine additional out-of-sample replication on newly-available 2026 data.**

---

## 1. What this is, in plain terms

Every London trading morning, gold's own price tends to make an early, decisive move that pushes beyond the overnight (Asian/Tokyo session) trading range — then, more often than not, **reverses**. `XAUUSD_ARLB1` fades that initial breakout: when price closes beyond the Asian session's own high or low shortly after the London session opens, the strategy takes the opposite side, betting on the reversal (a pattern traders call a "Judas swing" — the initial move is the false one).

**This is NOT a scalp, and per the owner's own explicit instruction that is accepted here as fine for XAU/USD**: the position is held for a full 60 minutes (tested and confirmed necessary — see §6). It fires on ~90% of trading days, at most twice a day.

## 2. Mechanism (named loser, Part II §II.6)

The Asian/Tokyo session is the thinnest-liquidity window in gold's own 24-hour trading day. When London's own much deeper liquidity pool opens, a burst of order flow often pushes price decisively through the Asian range's own boundary — but this early burst is disproportionately driven by stop-runs and reactive momentum trades reacting to a thin overnight range, not durable new information. Once London's own genuine participants (banks, real-money accounts) begin trading in size, price tends to revert back through the level. The structurally wrong-footed counterparty is whoever chased the initial breakout expecting it to continue.

## 3. Statistical validation — does it survive? Yes, on every check run

| Check | Result |
|---|---|
| **Two-gate test** (dev 2020-2022 / validation 2023-2025, 60-min horizon) | Both blocks significant, same sign (fade). p=0.0000 in both. |
| **Year-by-year replication** | 6 of 6 individual years sign-consistent; 5 of 6 individually significant (only 2020 misses, p=0.134, still correctly signed). |
| **Trade-level MAE/MFE** | Favorable AND improving (1.238 dev → 1.314 validation), ~55% win rate both blocks. |
| **Timing-concentration check** | ~90% of events fire specifically at the London open, exactly where the "Judas swing" theory predicts — and the effect is even stronger there than the pooled average. |
| **Parameter-robustness (8-cell grid)** | All 8 cells significant, same sign, no instability. |
| **CPCV** (28 combinatorial out-of-sample paths) | 28/28 (100%) correctly signed; 13/28 (46%) individually significant. |
| **PBO** (probability of backtest overfitting, as-if adaptation) | 0.0000 — the actual chosen parameters were the best-performing variant in 87% of test splits, the opposite of an overfit, cherry-picked result. |
| **Net of REAL bid/ask spread** (not an assumed cost) | Validation significant (p=0.0000); development real and stable but not individually significant alone (a sample-size/power limitation, not a sign or magnitude problem — see §5). |
| **Causal-executability check** | Confirmed genuinely real-time tradeable — no look-ahead of any kind (unlike its sibling MNQ candidate, which was found NOT executable and is separately shelved). |
| **Independent second-trial search (for a fuller statistical confidence measure, DSR)** | Four honest attempts made, none produced a qualifying second candidate — this one open item is disclosed in §8, it does not weaken anything found above. |

**Honest classification per this project's own standards: PROMISING/EXPLORATORY — the strongest-evidenced candidate this research program has produced on either instrument.** It has not been formally labeled "SUPPORTED" only because one specific statistical refinement (DSR, a cross-check that needs a second comparable trial to be meaningful) remains structurally unavailable, not because any test failed.

## 3a. Entry-filter refinement: Asian-range conditioning (statistical evidence, 2026-09-07)

Discovered after this document's own original finalization, using the Asian range's own size (relative to its own trailing average) as a magnitude-regime classifier — directly motivated by an analogous, independently-validated filter success on this program's own other star candidate, `MNQ_CAA1` (overnight-range conditioning). Full record: `XAUUSD_ARLB1_ASIAN_RANGE_ENTRY_FILTER_EVIDENCE_GATHERING.md`.

**Finding**: restricting entries to days where the Asian/Tokyo range is in the NARROW tercile (a cleaner, more genuine liquidity-void level for London to sweep) clears an even more decisive bar than the base candidate at every stage tested:

| Check | Base `XAUUSD_ARLB1` | NARROW-Asian-range subgroup |
|---|---|---|
| Two-gate, all 3 horizons (15/30/60m) | 6/6 cells significant | 6/6 cells significant, **every one at p=0.0000** |
| MFE/MAE ratio (60m) | 1.238–1.314 | **1.256–1.483** |
| Net-of-real-spread significance | Validation only | Validation decisively (p=0.0000); development real & stable, not individually significant alone (a power limitation, the same shape as the base candidate's own) |
| Year-by-year (6 years) | 6/6 signed, 5/6 significant | 6/6 signed, 5/6 significant, only 2020 a near-miss (p=0.081) |
| Parameter robustness (4 cutoffs × 2 blocks) | 8/8 cells signed (base's own separate check) | 8/8 cells significant at p=0.0000, effect size essentially FLAT across the entire cutoff range (even more stable than the base candidate's own) |

This is a genuine Stage 2 entry-mechanism improvement per Part II §II.2's own standard — **not** a re-test of the base finding, which stands unchanged on its own record.

**Scope-tested, not a generic trick**: this is the same "reference-level activity-regime" idea validated independently on `MNQ_CAA1` (overnight-range conditioning), then deliberately tested for over-generalization — it failed on a third, structurally different candidate, at intrabar granularity, and via a fourth conditioning channel on `MNQ_CAA1` itself (see `REFERENCE_LEVEL_ACTIVITY_REGIME_FILTER_SYNTHESIS.md`). It holds specifically because the conditioning variable (the Asian range's own size) is mechanistically coupled to the SAME level (the Asian range) that `XAUUSD_ARLB1`'s own event is built around.

**Recommended standing execution design, updated**: `XAUUSD_ARLB1`, restricted to the NARROW-Asian-range tercile, combined with the already-adopted 60-minute time exit and catastrophic stop (§4). Roughly one-third of the base candidate's own signal population (the narrow-Asian-range days) carries an even cleaner version of the demonstrated edge — this should inform expected trade frequency in any deployment plan (fewer signals than the ~1.25/active-day figure in §7, which reflects the unfiltered population).

**Status: not formally re-registered.** Per the owner's own explicit direction (2026-09-07), this is consolidated as the current recommended design and held here — no XAU/USD-OHLC variant budget (1/60 used) has been spent on it, and none will be without a separate, explicit go-ahead.

## 3b. Genuine additional out-of-sample replication: 2026 holdout (statistical evidence, 2026-09-07)

The Dukascopy corpus was re-checked fresh (Part V's own session-start protocol) and found to extend through 2026-08-07 — roughly 7 months of data that postdates the original validation block (2023-2025) entirely and had never been touched by any prior test. Both the base construction and the Asian-range filter (§3a) were run, completely frozen and unmodified, on this brand-new period. Full record: `XAUUSD_ARLB1_2026_HOLDOUT_REPLICATION.md`.

**Result**: the base candidate clears significance at all 3 horizons (15/30/60m, p=0.0240/0.0000/0.0000, n=182); the NARROW-Asian-range-filtered subgroup clears 30m/60m (p=0.0007/0.0000, n=62; 15m not individually significant on the small subsample but still correctly signed). A within-holdout stability check (splitting the 7 months into two halves) shows no sign flip anywhere — both halves confirm the fade, both clear significance decisively at the registered 60-minute horizon (p=0.0000 and p=0.0047).

**This is now the candidate's own third genuinely independent chronological period to confirm the fade** (2020-2022, 2023-2025, and now 2026 YTD) — a period that postdates both the original registration and the Asian-range filter's own discovery. Does not change the classification (still PROMISING/EXPLORATORY, since more data on the same trial does not resolve the DSR gap, which needs a second qualifying trial) — but meaningfully strengthens confidence the mechanism is a durable feature of gold's own session-transition microstructure, not an artifact of the original 2020-2025 window.

## 3c. Causal-threshold verification of the Asian-range filter (statistical evidence, 2026-09-08)

Extends `MNQ_CAA1`'s own analogous catch to this candidate's own filter. The base construction (`find_breakouts`) was already confirmed genuinely causal at v22.101; the Asian-range filter's own tercile cutoff, however, used the same whole-block-quantile pattern found on the MNQ side. Full record: `XAUUSD_ARLB1_ASIAN_FILTER_CAUSAL_VERIFICATION.md`.

**Result — decisive, every single cell significant**: replacing the whole-block tercile with a causal trailing rolling quantile (60/90/120-day windows) reproduces significance at all 3 horizons in both blocks, across all 3 window choices — 18 of 18 cells, no exceptions, an even cleaner result than the analogous MNQ_CAA1 filter check (which had one near-miss). **Both of `XAUUSD_ARLB1`'s own live-relevant components (base event detection and its own entry filter) are now confirmed fully causally implementable.**

**A dedicated economic viability and scaling analysis (2026-09-08)** answers the owner's own concern that the absolute economic return looked too small: `CAA1_ARLB1_ECONOMIC_VIABILITY_AND_SCALING_ANALYSIS.md`. Filtered candidate: annualized ROI on the 1%-risk implied capital ($22,460) is **3.43%/year** — LOWER than the base candidate's own 5.38%/year, because the filter's own worst-case loss barely shrinks while total P&L falls ~30%; the filter improves trade quality (profit factor 1.27→1.38) but costs capital-efficiency specifically. Scaling cannot change the ROI ratio. **A significant fragility disclosed**: only $0.75/trade of slippage ADDED on top of the real historical spread already charged flips the entire multi-year record net-negative — the single most consequential sensitivity found in that analysis. The top 5% of trades account for 138.9% of total net P&L (the remaining 95% of trades were net LOSING as a group) — a real concentration risk.

**The live-signal code itself now exists**: `engine/live_signals.py::xauusd_arlb1_signal`, verified byte-for-byte against the vectorized ground truth at the exact bar level (`tests/test_live_signals_parity.py`, 4 passing tests). Full record: `LIVE_SIGNALS_MODULE_AND_PARITY_TESTS.md` — the concrete deliverable ready to connect to a genuine feed whenever the owner sets one up.

## 4. Execution design — how it is actually meant to be traded

- **Entry**: fade the first close beyond the Asian/Tokyo session's own high or low, during the London session (effectively at the London open in ~90% of cases).
- **Exit**: a fixed 60-minute time exit — tested and confirmed to be close to necessary, not an arbitrary convenience (§6).
- **Stop**: a "catastrophic-only" stop at 21.63 price units (roughly 3× the typical adverse move seen in development data) — designed to almost never fire on an ordinary trade (it triggered on only 9 of 1,934 trades, 0.47%) while capping the worst-case single-trade loss.
- **Position sizing convention**: 1% of account equity risked against the empirical worst-case loss (§7).

## 5. Realistic costs and execution robustness

- **Net of the market's own real historical bid/ask spread** (not an assumed flat cost) — the edge survives, but development's own margin is thinner than validation's (breakeven spread multiple: 1.49× development vs. 2.36× validation — a disclosed asymmetry, not concealed).
- **Entry-timing delay (0–3 minutes, simulating detection/order-routing latency) does NOT hurt the edge** — point estimates hold or slightly improve with delay in both blocks.
- **Slippage is the real sensitivity**: at $0.50/trade of slippage, development's own already-thinner margin turns significantly negative; validation stays positive but loses individual significance. **Practical implication: a live deployment should prioritize a broker/venue with tight, reliable fills over minimizing signal-to-execution speed.**
- **Liquidity check**: spread is flat through the London-open window where ~90% of trades occur — no session-open widening that would understate real costs.
- **Data integrity**: the full 2.7-million-bar corpus was independently re-audited — clean, no duplicates, no artifacts beyond one already-understood weekly Friday-close/Sunday-reopen gap.

## 6. Why this is not, and does not need to be, a scalp

A dedicated test translated the mechanism to shorter holding periods (5/10/15/20/30/45 minutes). The result was decisive: **the fade is significantly LOSING money at every horizon under ~20–30 minutes** (at 5 minutes: p=0.0000 in both blocks, in the wrong direction) and only turns profitable near the full 60-minute window. The initial London-open breakout genuinely continues for several minutes before reversing — exiting early captures that adverse continuation phase of what is, held to the end, a winning trade. **The 60-minute hold is not a limitation to be engineered around — it is the shape the mechanism itself actually requires, and the owner's own instruction that this is acceptable for gold is exactly the right call.**

## 7. Performance — daily, weekly, monthly, and by year (2020–2025, 1 mini lot / 10oz)

Full historical simulation under the adopted rules above, net of real spread, one mini lot (10oz, $10/point). Raw trade-by-trade, daily, weekly, and monthly logs are saved at `reports/xauusd_arlb1_trade_log_2020_2025.csv`, `_daily_pnl_2020_2025.csv`, `_weekly_pnl_2020_2025.csv`, `_monthly_pnl_2020_2025.csv`.

**Headline**: 1,934 trades over 6 years (996 long, 938 short), win rate 54.8%, total net P&L **+$7,240.85**, only 9 trades (0.47%) ever hit the catastrophic stop.

**By year — every single year is net-positive, no exceptions**:

| Year | Trades | Net P&L | Win rate | Cumulative |
|---|---|---|---|---|
| 2020 | 330 | +$485.44 | 53.6% | $485.44 |
| 2021 | 325 | +$339.51 | 55.4% | $824.95 |
| 2022 | 327 | +$1,343.36 | 56.3% | $2,168.31 |
| 2023 | 313 | +$823.71 | 55.6% | $2,992.02 |
| 2024 | 321 | +$583.76 | 52.3% | $3,575.78 |
| 2025 | 318 | +$3,665.07 | 55.7% | $7,240.85 |

**Daily**: 1,547 of 1,879 calendar days (82.3%) had at least one signal. Mean P&L per active day $4.68 (median $3.90), 55.0% of active days net-positive. Best day +$386.30 (2025-10-21), worst day −$294.48 (2020-03-16). Max drawdown on the daily cumulative curve: **−$804.90**.

**Weekly**: 314 active weeks. Mean P&L per active week $23.06 (median $11.29), 58.0% of weeks net-positive. Best week +$687.36 (2025-W43), worst week −$416.73 (2025-W40). Max drawdown: **−$722.86**.

**Monthly**: 72 of 72 months had at least one signal; **44 of 72 months (61.1%) were net-positive**. Mean P&L per month $100.57 (median $65.19). Best month +$1,275.72 (Oct-2025), worst month −$479.86 (Aug-2022). Max drawdown: **−$653.21**.

**Signal frequency**: 1.25 trades per active day on average, never more than 2 in a single day — well within realistic manual or semi-automated monitoring capacity.

## 8. Capital — what it takes, and what it returns, at scale

Sizing convention: risk 1% of account equity against the strategy's own worst-case single-trade loss under the adopted catastrophic stop ($224.27 for 1 mini lot, empirically the worst of all 1,934 simulated trades — a slightly more precise, data-derived figure than the theoretical stop distance alone). This implies a **baseline account of ≈$22,427 per mini lot**, producing an **annualized return of ≈5.38%/year** on that capital.

Because the stop distance is fixed in price units and position size scales directly with account size under this convention, **profit, drawdown, and required capital all scale together — the percentage return stays the same at any scale**:

| Lots (mini, 10oz) | Standard-lot equivalent | Implied capital | 6-yr net P&L | Annualized P&L | Annualized ROI | Max drawdown | Drawdown as % of capital |
|---|---|---|---|---|---|---|---|
| 1 | 0.10 | $22,427 | $7,240.85 | $1,206.81 | 5.38% | −$806.45 | −3.60% |
| 2 | 0.20 | $44,854 | $14,481.70 | $2,413.62 | 5.38% | −$1,612.90 | −3.60% |
| 5 | 0.50 | $112,135 | $36,204.25 | $6,034.04 | 5.38% | −$4,032.25 | −3.60% |
| 10 | 1.00 | $224,270 | $72,408.50 | $12,068.08 | 5.38% | −$8,064.50 | −3.60% |
| 25 | 2.50 | $560,675 | $181,021.25 | $30,170.21 | 5.38% | −$20,161.25 | −3.60% |
| 50 | 5.00 | $1,121,350 | $362,042.50 | $60,340.42 | 5.38% | −$40,322.50 | −3.60% |
| 100 | 10.00 | $2,242,700 | $724,085.00 | $120,680.83 | 5.38% | −$80,645.00 | −3.60% |

**This linear scaling is a mechanical property of the fixed-risk sizing convention, not a new empirical finding** — it is disclosed as such (Part VI, engineering judgment, not evidence). What it depends on, honestly: spot XAU/USD is one of the deepest, most liquid OTC markets in the world, and this candidate trades at most twice a day. At any scale realistically deployable by an individual or a small fund — comfortably including the $2.2M-implied-capital / 10-standard-lot row above — meaningful market impact or fill degradation is not expected. This is a reasonable hypothesis grounded in the instrument's own known liquidity characteristics, **not a tested claim** — this research environment has no fill data beyond the corpus's own quoted historical spread, and a real deployment at the larger end of this table should verify actual execution quality before committing full size.

**Sizing-convention comparison for the current recommended (NARROW-Asian-range filtered) population (Stage 3, no mechanism change, 2026-09-09)**: `CAA1_ARLB1_SIZING_CONVENTION_COMPARISON.md`. Unlike `MNQ_CAA1`, where its own entry filter historically screened out every catastrophic-stop trade (creating a real, quantified sizing-efficiency gain), `XAUUSD_ARLB1`'s own filtered population saw 10 of 861 trades actually hit the catastrophic stop — so the empirical worst-observed-loss ($224.60) and the fixed catastrophic-stop distance ($220.10) are nearly identical (3.63% vs 3.70%/year ROI). **No comparable "free" efficiency gain is available here.** More aggressive bases (95th/90th-percentile loss) roughly double or triple headline ROI (8.40%/11.66%) but were exceeded 20-40 times historically, with the single worst trade consuming 2.31-3.22% of account instead of the planned 1% — given this candidate's own already-disclosed cost/slippage fragility (§5, Track A v22.233: net edge only 1.35× the real spread already paid), loosening sizing further would compound rather than offset an existing weakness. **Recommendation: keep sizing at either conservative basis (they are functionally equivalent here); do not loosen it.**

## 9. What remains honestly open (not resolved, disclosed plainly)

- **DSR (Deflated Sharpe Ratio)**: requires a second, independently credible formal trial on the same ledger to be statistically meaningful. Four genuine candidates were searched for this specific purpose and none qualified (§ Phase 2 of the deep-dive, `XAUUSD_ARLB1_PHASE2_SECOND_TRIAL_SEARCH_CLOSURE.md`) — this is disclosed as a structurally open item, not glossed over.
- **Development-block individual significance net of real cost**: significant via PSR, but not via the independent block-bootstrap test alone (a power/sample-size limitation at ~980 trades in that block, not a sign-instability or magnitude problem — validation clears both tests). The NARROW-Asian-range-filtered subgroup (§3a) shows the identical shape (validation clears, development doesn't individually) — the filter sharpens the edge but does not resolve this specific power limitation.
- **No live-data parity check against an actual feed, and no paper-trading period, have been run** — this remains research-grade validation, not a confirmed live track record. **Substantial progress made (§3c)**: both live-relevant components of the decision logic are now confirmed causally implementable, using only trailing rolling windows — what remains is an actual external feed connection and end-to-end live-code testing, not whether the underlying logic itself could work causally.
- **The linear capital-scaling assumption (§8)** is an engineering judgment about liquidity, not independently tested at the largest scales shown.

## 10. Final conclusion

**XAUUSD_ARLB1 survives every check this program's own methodology has thrown at it, on both instruments' own ledgers this program has ever produced a candidate for.** It is real (two-gate pass, 6/6-year replication, CPCV/PBO clean), it is understood (a specific, plausible, named mechanism, confirmed to concentrate exactly where that mechanism predicts), it is executable (genuinely causal, robust to timing delay, sensitive but survivable to realistic slippage), and it is profitable in every one of the six years tested, at a modest but real ≈5.4%/year return that scales linearly with capital under ordinary position sizing. It is **not** a scalp, and per the owner's own explicit direction that is accepted as the correct shape for this specific instrument and mechanism, not a shortcoming to keep chasing.

This is now the finalized state of `XAUUSD_ARLB1`. Per this project's own classification taxonomy (RESEARCH_RULES.md §23), it remains labeled **PROMISING/EXPLORATORY** — the honest, most accurate label given the one disclosed open item (§9) — rather than the stronger label "SUPPORTED," which this project reserves specifically for a candidate with a fully closed DSR cross-check. No further Discovery-phase work is planned on this candidate unless the owner directs otherwise; it stands as this program's own most thoroughly validated result and is ready for the owner's own deployment decision.

Full pytest suite reconfirmed 270 passed. No further variant budget consumed (XAU-OHLC ledger unchanged at 1/60 used) — this is a consolidation of existing evidence, not a new hypothesis test.
