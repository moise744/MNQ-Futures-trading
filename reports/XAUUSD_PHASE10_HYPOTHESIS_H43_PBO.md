# XAU/USD Phase 10 — H43/H44/H45 PBO (Probability of Backtest Overfitting) Check

**Status: pre-registered, frozen before any result is computed.** Direct response to H46's own recommended
next step ("PBO and/or CPCV — neither has been applied to this specific candidate") — CPCV has since been run
(`XAUUSD_PHASE10_HYPOTHESIS_H43_CPCV_RESULTS.md`); this closes the PBO gap, the one remaining tool RESEARCH_RULES.md
0.5 names as complementary to DSR and CPCV.

## 1. Purpose

H43→H44→H45 is an escalating magnitude-threshold sequence (no filter → median → top-quartile), and H45 was
explicitly diagnosed as showing signs of adaptive-search artifact risk when evaluated on the dev block alone.
PBO (Bailey, Borwein, López de Prado & Zhu, 2017) directly tests this concern: across many combinatorial
in-sample/out-of-sample splits of the data, does the configuration that looks best in-sample tend to also rank
well out-of-sample, or does it systematically degrade — the hallmark of overfitting to the specific in-sample
data rather than a genuine, order-preserving edge?

## 2. Construction, fixed in advance

- **Variants (3)**: the three already-computed, already-frozen magnitude thresholds on this candidate —
  V0 = no threshold (all valid days), V1 = `|breakeven_change| ≥ 0.0200` (H44's), V2 = `|breakeven_change| ≥
  0.0300` (H45's). No new variant is introduced.
- **Data**: full combined 2008–2022 period (dev + validation, matching the CPCV check's own scope; 2023+
  holdout untouched).
- **Partition**: chronological trading days split into **N=8 contiguous blocks**, matching this project's own
  CPCV convention exactly (methodological consistency).
- **Combinatorial splits**: all `C(8,4) = 70` ways to select 4 of the 8 blocks as the in-sample (IS) set, the
  remaining 4 as out-of-sample (OOS).
- **Per split**: for each variant, compute the Sharpe ratio of its own qualifying-day signed returns restricted
  to the IS blocks, and separately restricted to the OOS blocks. Rank the 3 variants by IS Sharpe (rank 1 =
  worst, 3 = best). Identify the IS-best variant's OOS rank.
- **Logit**: `rank_pct = OOS_rank / (n_variants + 1)`; `logit = ln(rank_pct / (1 - rank_pct))`.
- **PBO** = fraction of the 70 splits where `logit ≤ 0` (the IS-best variant is at or below the OOS median).

## 3. What is reported

PBO (the fraction of splits showing IS-best-is-OOS-below-median), the distribution of logits, and which
variant is IS-best most often. **No new pass/fail decision rule for the candidate as a whole** — this
supplements H43-H47/CPCV, per RESEARCH_RULES.md 0.5's "PBO, CPCV, and stochastic-process-derived thresholds are
complementary, non-substitutable" standard. A low PBO (well below 50%) would meaningfully strengthen the
already-positive picture; a high PBO would be a genuine warning sign about the threshold-escalation sequence,
disclosed regardless of outcome.

## 4. Acknowledged limitation, stated in advance

With only 3 variants, PBO's resolution is coarse relative to the method's typical use with many more candidate
configurations — this is disclosed as a limitation of what is available to test here (no new variants are
being manufactured merely to give PBO more resolution, which would itself be exactly the kind of undisciplined
expansion RESEARCH_RULES.md 0.19 warns against), not hidden.

## 5. Variant budget

Not logged against the variant budget — a Phase 10 validation-rigor diagnostic on an already-tested candidate,
matching the CPCV and vol-scaling precedents this session.
