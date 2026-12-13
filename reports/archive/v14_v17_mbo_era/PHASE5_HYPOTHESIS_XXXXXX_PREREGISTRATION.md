# MNQ Phase 5 — Hypothesis XXXXXX Pre-Registration: Small-Cap vs. Large-Cap-Growth Breadth Divergence (Russell 2000 vs. MNQ) as a Mean-Reversion Predictor

**Pre-registered BEFORE any result is seen (RESEARCH_RULES.md 0.7/0.20).** This document freezes the mechanism,
predictor, target, statistical test, and decision rule. Nothing below may be adjusted after the result is
computed.

## 0. Novelty check (confirmed genuinely fresh)

A full-text search of every MNQ `PHASE5_HYPOTHESIS_*` report and `config/project_config.yaml`'s `mnq_track`
section for "Russell," "small-cap," "IWM," and "market breadth" returns zero hits related to any prior
mechanism — this is a genuinely new information source and mechanism, distinct from every cross-asset
commodity/macro predictor already tested (dollar/JJJ/RRRRR/WWWWWW, gold/KKK, oil/LLL, copper/Discovery-closed,
shipping/UUUUUU, EPU/VVVVVV).

## 1. Mechanism (RESEARCH_RULES.md 0.6 — named loser)

Market breadth/leadership divergence is a classic, widely-cited technical concept: when large-cap growth
stocks (Nasdaq-100) rally sharply while small-cap stocks (Russell 2000) lag or decline, market strength is
concentrated in a narrow set of leaders rather than broadly participating — historically regarded as a fragile,
less sustainable form of strength, since a narrow rally is more vulnerable to reversal once its few leading
names falter, face profit-taking, or rotation occurs into previously-lagging segments. **Predicted sign:
NEGATIVE.** A wide, positive divergence (MNQ's own trailing performance far exceeding Russell 2000's) is
predicted to precede a WEAKER subsequent MNQ return — a mean-reversion/breadth-deterioration story, not a
momentum-continuation one.

**Named loser**: a momentum-chasing participant extrapolating narrow, large-cap-only leadership forward
without accounting for the historical tendency of unusually narrow rallies to underperform their own recent
pace once breadth fails to confirm the move.

## 2. Construction

- **Predictor**: the trailing 20-trading-day return SPREAD, `MNQ_20d_return − Russell2000_20d_return`, known
  as of day t's close (using MNQ's own daily close via `build_daily_close`, reused from
  `scripts/phase5_hypothesis_tttttt_ndx_insider_flow.py`, RESEARCH_RULES.md 0.11; Russell 2000's own daily close from
  the newly-downloaded `data/external_macro/russell2000_daily_full_history.csv`).
- **Target**: MNQ's own forward 10-trading-day return, from day t's close to the close exactly 10 trading days
  later (identical horizon convention to TTTTTT/UUUUUU/VVVVVV, for consistency).
- **Statistical test**: `block_bootstrap_correlation` (block_size=5).
- **Split**: dev = 2020-01-01 to 2023-12-31; validation = 2024-01-01 to 2024-12-31 (2025 remains the
  permanently-spent one-shot holdout, not touched).

## 3. Decision rule (frozen)

**Gate 1 (dev)**: correlation must be NEGATIVE (r < 0) AND p < 0.05. If Gate 1 fails, the hypothesis is NOT
SUPPORTED and validation is not touched. **Gate 2 (validation)**: same rule, only if Gate 1 passes. **Overall
SUPPORTED** requires both gates to pass.

## 4. What would falsify this

A null or wrong-signed (positive) correlation on the dev block decisively falsifies this hypothesis — a
positive correlation would instead suggest narrow leadership CONTINUES (momentum), the opposite of the
breadth-deterioration/mean-reversion story tested here.
