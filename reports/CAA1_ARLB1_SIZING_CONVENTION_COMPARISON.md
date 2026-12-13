# `MNQ_CAA1` / `XAUUSD_ARLB1` — Capital-Sizing Convention Comparison (Stage 3, Frozen Mechanisms)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.238)
**Status:** Owner-directed (2026-09-09, chosen via AskUserQuestion: "Revisit capital-sizing convention"). **This is a Stage 3 capital-allocation analysis (Part II §II.9) — not a mechanism test.** Neither `MNQ_CAA1` nor `XAUUSD_ARLB1` is modified in any way: entry, exit, thresholds, stops, and the current recommended execution filters (LOW-overnight-range for `MNQ_CAA1`, NARROW-Asian-range for `XAUUSD_ARLB1`, per v22.225/227-229) are all held exactly frozen. This asks a single, narrower question: given the SAME already-executed historical trades under the SAME already-registered execution design, what are the honest tradeoffs of the project's own primary sizing convention (1% risk vs. the single worst historical trade) against several other still-disciplined bases?

## 1. Motivation

Track A's own forensic diagnostic (v22.233) found that sizing against the 95th-percentile MAE instead of the single worst historical trade roughly doubles both candidates' own reported annualized ROI — but that comparison used MAE (max adverse excursion, computed on the base/unfiltered event population) rather than realized outcomes under the actual current recommended (filtered) execution design, and did not disclose how often, or by how much, each alternative basis would actually have been exceeded historically. This analysis closes that gap: it uses each candidate's own filtered trade log's **realized net P&L** (the actual dollar outcome under the current recommended stop/exit design, catastrophic stop already included) as the loss distribution, and for every sizing basis reports the implied account size, the resulting ROI, **and** the number of historical exceedances and the worst-case % of account a single trade would actually have consumed — no basis is presented without its own downside disclosed.

## 2. Method

`scripts/caa1_arlb1_sizing_convention_comparison.py`. Loads `reports/mnq_caa1_filtered_trade_log_2020_2025.csv` and `reports/xauusd_arlb1_filtered_trade_log_2020_2026.csv` (the current recommended filtered execution designs, already causally verified live-implementable). For each candidate, computes five disciplined sizing bases from the realized-loss distribution: the worst observed loss (primary convention), the 99th/95th/90th-percentile loss, and the fixed catastrophic-stop distance (established in Stage 2, 3× dev-p95 MAE, unchanged: $552.08/contract for `MNQ_CAA1`, $220.10/mini-lot for `XAUUSD_ARLB1`). For each basis: implied 1%-risk account size, resulting annualized ROI, count of historical trades that exceeded that basis, and the % of account the single worst historical trade would actually have consumed.

## 3. Results

### `MNQ_CAA1` (LOW-overnight-range filtered: n=459, span=5.55yr, total net P&L=$5,636.00, **0 stopped-out trades**)

| Basis | Basis $ | Account $ | ROI/yr | # historical exceedances | Worst trade as % of account |
|---|---|---|---|---|---|
| **Worst observed loss (PRIMARY)** | $357.00 | $35,700 | **2.84%** | 0 | 1.00% |
| 99th-percentile loss | $239.55 | $23,955 | 4.24% | 2 | 1.49% |
| 95th-percentile loss | $152.35 | $15,235 | 6.67% | 10 | 2.34% |
| 90th-percentile loss | $117.00 | $11,700 | 8.68% | 20 | 3.05% |
| Catastrophic-stop distance (fixed) | $552.08 | $55,208 | 1.84% | 0 | 0.65% |

Loss distribution: mean $54.18, median $36.50, n=199 losing trades of 459 total.

**A genuinely useful finding, not an artifact**: the catastrophic stop never actually fired within the filtered (LOW-overnight-range) trade population — the filter itself historically screened out every trade that would have reached that tail. Consequently, sizing to the *fixed catastrophic-stop distance* ($552.08) is **less** capital-efficient (1.84% ROI) than sizing to the *empirical worst observed loss of this specific filtered population* ($357.00, 2.84% ROI) — the opposite of the usual pattern, where the catastrophic stop is the more efficient choice because it structurally bounds an otherwise-uncapped tail. Both bases have **zero historical exceedances** — the empirical worst-loss basis is not a riskier choice in the historical record.

**The honest caveat, disclosed explicitly**: "zero historical exceedances" describes the past, not a structural guarantee. The catastrophic stop caps risk **by construction** — no future trade, however extreme, can lose more than $552.08 (modulo fill/slippage on the stop itself, Part II §II.4). The empirical worst-observed-loss basis ($357.00) carries no such guarantee — if a future filtered trade ever reaches the catastrophic stop (something that never happened in 2020-2025 but is not structurally precluded by the filter), it would consume up to $552.08/$35,700 ≈ 1.55% of equity under this basis, not the planned 1%. This is the same empirical-vs-structural tradeoff already disclosed for the project's own primary convention throughout this program (v22.17 and others) — it is not eliminated here, only quantified precisely for the current filtered population.

### `XAUUSD_ARLB1` (NARROW-Asian-range filtered: n=861, span=6.25yr, total net P&L=$5,089.80, **10 stopped-out trades**)

| Basis | Basis $ | Account $ | ROI/yr | # historical exceedances | Worst trade as % of account |
|---|---|---|---|---|---|
| **Worst observed loss (PRIMARY)** | $224.60 | $22,460 | **3.63%** | 0 | 1.00% |
| 99th-percentile loss | $224.01 | $22,401 | 3.64% | 4 | 1.00% |
| 95th-percentile loss | $97.04 | $9,704 | 8.40% | 20 | 2.31% |
| 90th-percentile loss | $69.85 | $6,985 | 11.66% | 40 | 3.22% |
| Catastrophic-stop distance (fixed) | $220.10 | $22,010 | 3.70% | 9 | 1.02% |

Loss distribution: mean $33.57, median $20.40, n=398 losing trades of 861 total.

**A materially different shape from `MNQ_CAA1`**: 10 trades in the filtered population actually hit the catastrophic stop, so the empirical worst-observed-loss ($224.60) and the fixed catastrophic-stop distance ($220.10) are nearly identical — there is essentially no efficiency gap between the two conservative bases here (3.63% vs 3.70% ROI). Unlike `MNQ_CAA1`, the Asian-range filter does **not** historically screen the catastrophic-tail events out.

**The more aggressive bases carry a real, disclosed cost specific to this candidate**: the 95th-percentile basis roughly doubles ROI (8.40% vs 3.63-3.70%) but would have been exceeded 20 times, with the single worst historical trade consuming 2.31% of account — more than double the planned 1%. Given `XAUUSD_ARLB1`'s own already-disclosed cost/slippage fragility (Track A, v22.233: net edge is only 1.35× the real spread already paid), stacking a materially looser sizing convention on top of an already cost-thin candidate compounds two separate sources of fragility rather than addressing either — a genuinely different risk profile than `MNQ_CAA1`'s own comparatively larger cost buffer.

## 4. Interpretation and recommendation (engineering judgment, disclosed as judgment per Part VI — not evidence, and not a unilateral decision)

- **For `MNQ_CAA1`**: sizing to the empirical worst-observed-loss of the current recommended (filtered) trade population — $357.00, implying a ≈$35,700 account and 2.84%/yr ROI — is a genuinely more capital-efficient choice than the fixed catastrophic-stop basis, with **zero** historical exceedances, at the honestly-disclosed cost of losing the catastrophic stop's own structural (by-construction) guarantee against a future outlier the filter has not yet been tested against. This is a real, quantified improvement over both the fixed catastrophic-stop-sized filtered candidate (1.84%) and the already-reported base/unfiltered candidate (2.16%, v22.232) — achieved purely by resizing against the ALREADY-EXISTING filtered trade population's own realized outcomes, no mechanism change.
- **For `XAUUSD_ARLB1`**: the worst-observed-loss and catastrophic-stop-distance bases are essentially interchangeable (≈3.6-3.7% ROI either way) — there is no comparable "free" efficiency gain available here, because the filtered population's own realized tail already reaches the catastrophic stop. Moving to a materially looser basis (95th/90th-percentile) is possible but not recommended given the candidate's own already-thin cost margin — the tail risk taken on would compound, not offset, an already-disclosed fragility.
- **Neither candidate's own registered specification, entry filter, exit rule, or stop is altered by this analysis.** This is presented as a genuine Stage 3 capital-allocation option for `MNQ_CAA1` specifically (an empirically-clean, zero-historical-exceedance resizing of the SAME filtered trades) and as a caution against loosening `XAUUSD_ARLB1`'s own sizing given its distinct fragility — the final choice of which basis to adopt for either candidate remains the owner's own Stage 3 decision.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Stage 3 capital-allocation analysis, not a hypothesis test.
