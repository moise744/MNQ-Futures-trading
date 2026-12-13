# XAU/USD Phase 5 — Hypothesis H26 Pre-Registration: Extreme Managed-Money Positioning Reversal

**Track:** XAU/USD. **Phase:** 5 — a genuinely new mechanism family (positioning/sentiment-based, not price-action, macro, or behavioral), sourced from a fresh WebSearch discovery pass, with genuinely new data acquisition (CFTC COT). **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Source, mechanism, and named loser

A fresh discovery search (WebSearch, gold-market practitioner/research sources on CFTC Commitment of Traders positioning) surfaced a specific, commonly-cited claim: extreme Managed Money (hedge funds, CTAs, commodity pools) net positioning in COMEX gold futures — historically, readings above the 80th percentile (crowded long) or below the 20th percentile (crowded short) of recent positioning — coincides with price inflection points, since a one-sided, crowded market has structurally fewer new participants left to extend the move and is vulnerable to a shock-triggered unwind. **Named loser**: late-arriving trend-followers who add to an already-crowded position just as it becomes unsustainable, providing the liquidity that a subsequent reversal is realized against. This is directionally predicted (mean-reversion from positioning extremes), sign-gated per the established H4 lesson.

**Data provenance, a genuinely new acquisition this session**: CFTC's public, free, no-registration Disaggregated Commitments of Traders historical archive (`https://www.cftc.gov/files/dea/history/fut_disagg_txt_<year>.zip`), reusing the MNQ track's own proven acquisition method (`scripts/build_mnq_cot_dataset.py`) for a new instrument (`scripts/build_gold_cot_dataset.py`), per RESEARCH_RULES.md 0.11. **A real data-availability constraint, disclosed rather than worked around**: the Disaggregated report format did not exist before 2010 (2008/2009 both return HTTP 404 from CFTC's own archive, confirmed by direct attempt) — this hypothesis's sample period is **2010–2018**, not this track's usual 2008 start, for this reason specifically. A second real formatting inconsistency was caught and fixed before use, not after: CFTC's own market-name field and date-column name both changed partway through the archive (trailing whitespace on the market name through 2014; the date column's own name changing from `Report_Date_as_MM_DD_YYYY` to `Report_Date_as_YYYY-MM-DD` around 2015) — both caught via resulting zero-row/KeyError failures during data assembly and fixed by using the one consistently-named field (`As_of_Date_In_Form_YYMMDD`) and a whitespace-tolerant market-name match, not discovered after publishing a result.

## 2. Construction — frozen, no parameter search

1. `net_managed_money[week] = M_Money_Positions_Long_All - M_Money_Positions_Short_All` (weekly, from the assembled CFTC dataset).
2. `percentile_rank[week] = ` the trailing 104-week (2-year) percentile rank of `net_managed_money[week]` — computed causally (using only the 104 weeks strictly before and including the current week, never future data). 104 weeks is a stated, round, non-fitted lookback matching the literature's own general framing of "recent" positioning history.
3. **Extreme-long weeks**: `percentile_rank >= 0.80`. **Extreme-short weeks**: `percentile_rank <= 0.20`. Moderate weeks are excluded from this specific test (a stated, disclosed restriction, matching the literature's own extreme-positioning framing, not a silent one).
4. `regime[week] = +1` (extreme long) or `-1` (extreme short).
5. `forward_return[week] = gold_close(next COT report week) - gold_close(current COT report week)` — using gold's own weekly-resampled close aligned to each COT report date, a horizon matching COT's own natural weekly cadence.
6. `signed_reversal_return[week] = -regime[week] * forward_return[week]` — positive values confirm the predicted reversal-from-extreme mechanism.

## 3. Sample period

**2010-01-01 → 2018-12-31** — the Disaggregated COT report's own real availability window, not this track's usual 2008 start, per Section 1's disclosed data constraint.

## 4. Statistical test and decision rule — sign-gated per the H4 lesson

**Gate 1**: `block_bootstrap_mean(signed_reversal_return, block_size=3, n_bootstrap=2000, seed=0)` vs. null=0. Decision requires **both** p<0.05 **and** a positive mean (reversal confirmed). A significant negative mean is FALSIFIED — wrong-signed.

**Gate 2** (only if Gate 1 passes): mean `signed_reversal_return` vs. mean worst-case round-trip spread cost (gold's own spread on the report-week and forward-week bars, same construction as prior hypotheses).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory as part of this hypothesis's own results report**, per the standing requirement.

## 5. Variant-budget logging

`hypothesis_id="XAU_H26_extreme_managed_money_reversal"`, phase 5, trial 26 of the declared 50.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different percentile threshold, a different lookback window, or testing the Swap Dealer category (the literature's own "confirms how stretched the speculative side has become" counterparty framing) instead of Managed Money would each be a new, separately-logged variant.
