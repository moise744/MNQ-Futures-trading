# MNQ — Phase 6 — Stage 2 Engineering: VIX-Scaled Position Sizing for Monday-RTH

**Date:** 2026-08-23
**Status:** Stage 2 engineering exploration (RESEARCH_RULES.md 0.14) on an already-validated strategy — **not** a new
Stage 1 hypothesis, not logged against the MNQ variant budget (matching this project's own established
precedent that Stage 2 work on an already-validated mechanism, e.g. H_S's own V1/V2/V3 stop-design
comparisons, is budget-free). Logged as a "look" for future thread-level DSR tracking if this line of work is
pursued further.

---

## 1. Motivation

Both Hypothesis XXXX (VIX level → MNQ's own forward RTH range) and Hypothesis BBBBB (the joint VIX+own-range
model) were closed this session as SUPPORTED, validated raw EDGE-layer findings (RESEARCH_RULES.md 0.2) — explicitly
scoped as carrying no direction of their own, but licensing exactly this kind of downstream Stage 2 work: using
a validated volatility forecast to condition an *existing* directional signal's own risk management. This is
the first concrete follow-through on that explicitly-named future candidate.

**Why Monday-RTH, not H_S**: Monday-RTH is RESEARCH_RULES.md 0.23-compliant (zero overnight exposure, intraday only)
and its own stop is already known to be effectively inert (binds on <1% of trades — see
`strategies/monday_rth_effect_mnq/STRATEGY_DETAILS.md` §2) — meaning **position sizing, not stop width, is
the only risk-management lever this strategy actually has**, making it the natural candidate for a sizing-
focused engineering test.

**Explicitly NOT a re-test of Hypothesis H_CCC** (Monday-RTH split by a binary VIX≥20/<20 regime threshold,
already closed as a Discovery-phase-era check, `H_CCC_monday_rth_vix_regime`, trial 83). This trial uses a
**continuous** sizing scheme derived from Hypothesis XXXX's own fitted linear model, a materially different,
non-overlapping construction — not a binary include/exclude filter, and not re-using an industry-standard
threshold.

## 2. Construction

- **Entry/exit/stop logic**: reused verbatim from `scripts/monday_rth_strategy_backtest_v3.py`, completely
  unchanged (unconditional long every Monday, RTH-open entry, RTH-close exit, 51.63pt fixed stop). No signal
  or execution-layer change of any kind — sizing is the sole variable isolated in this test.
- **Volatility forecast**: for each Monday trade, the last available VIX close strictly before that Monday
  (the preceding Friday's close, or earlier across a holiday) is fed through Hypothesis XXXX's own frozen
  dev-block-fitted regression (intercept + VIX-coefficient, refit here on the identical construction as a
  consistency check — reproduced coefficient +49.21, close to XXXX's own already-published +48.62; the small
  ~1% discrepancy is disclosed honestly, plausibly a minor date-boundary/sample-buffer difference between the
  two scripts, not investigated further since it does not change the qualitative picture).
- **Sizing rule**: `size_multiplier = clip(target_range / predicted_range, 0.25, 4.0)`, where `target_range`
  is the dev-block's own mean actual RTH range (224.48pt) — a natural, non-arbitrary anchor (not searched or
  tuned), and the clip bounds are a disclosed practical safeguard against pathological extreme sizing, not a
  tuned parameter.
- **No new free parameter search of any kind** — every input (the regression itself, the target-range anchor)
  was already fixed by a prior, independently-closed hypothesis before this trial began.

## 3. Result

| Metric | Original (constant 1x size) | VIX-scaled sizing |
|---|---|---|
| Mean net pts/trade | +5.77 | +6.46 |
| Std net pts/trade | 90.07 | 97.46 |
| Sharpe (mean/std, per-trade) | 0.0641 | 0.0663 |
| Total net pts (2020-2024) | +1,482.83 | +1,660.89 |
| Max drawdown (equity curve) | −1,179.44 | **−1,040.82** |
| Win rate | 34.6% | 34.6% (unchanged, by construction — sizing never changes win/loss) |
| Return / \|max drawdown\| | 1.26 | **1.60** |

Size multiplier across the 257 Monday trades: mean 1.084, range [0.472, 1.392], std 0.187 — a modest, not
extreme, range of position-size variation given the [0.25, 4.0] clip bounds were never actually approached.

## 4. Interpretation

**A modest but consistently positive-leaning result across every metric, not a dramatic or formally validated
win.** The Sharpe improvement (0.0641 → 0.0663) is small and has **not** been tested for statistical
significance — this is a single point-estimate comparison, not a hypothesis test, and no claim of significance
is made. The more meaningful, consistent signal is on the **drawdown side**: max drawdown falls by ~11.7%
while total return rises ~12%, pushing the simple return-to-drawdown ratio from 1.26 to 1.60 — directionally
exactly what the mechanism predicts (smaller size in weeks flagged as higher-volatility should disproportionately
trim the worst drawdown-contributing weeks, while larger size in calmer weeks compounds the more typical
positive weeks).

**Honest limitations, stated plainly**:
- This is exploratory Stage 2 engineering, not a re-validated statistical claim — no purged/embargoed CV, no
  PSR/DSR recomputation, no bootstrap significance test on the Sharpe or drawdown difference has been run.
- The comparison is in size-multiplier-adjusted point-equivalents, not a fixed-notional dollar comparison —
  appropriate for a shape (Sharpe, drawdown-ratio) comparison, but not directly a "how many more dollars would
  this have made" claim without a further, separate capital-sizing translation.
- The ~1% discrepancy between this trial's own reproduced VIX regression coefficient and Hypothesis XXXX's own
  published figure is disclosed, not resolved — plausibly a minor sample-window difference, judged immaterial
  to the qualitative result but not formally investigated.

**Practical conclusion (as originally written, before the significance test below)**: this is encouraging,
well-motivated evidence that VIX-conditioned sizing is a promising direction for Monday-RTH's own risk
management, worth a more rigorous follow-up — not yet a settled improvement to the strategy's own frozen
design (`STRATEGY_DETAILS.md` is not modified by this exploration; V3's own unconditional 1x sizing remains
the strategy's own documented, frozen design).

## 5. Follow-up: formal significance test (2026-08-23, same day) — the improvement is NOT statistically
significant

The named gap above ("no formal significance test has been run") was closed immediately as a same-session
follow-up (`scripts/monday_rth_vix_sizing_significance_test.py`). **Correctly treats the two series as
PAIRED, not independent** (`engine/features/significance.py`'s own `block_bootstrap_difference` explicitly
assumes independent samples and would have been the wrong tool) — reuses `block_bootstrap_mean` correctly on
the per-trade *difference* series, plus a custom paired-index bootstrap (same resampled trade indices feed
both series each draw, preserving the pairing) for the Sharpe-ratio difference specifically.

| Test | Point estimate | 95% CI | p-value | Significant at 0.05? |
|---|---|---|---|---|
| Paired mean P&L improvement (scaled − original) | +0.69 pts/trade | [−1.86, +3.09] | 0.590 | **No** |
| Paired Sharpe-ratio difference (scaled − original) | +0.0019 | [−0.022, +0.024] | 0.848 | **No** |

**Honest, corrected conclusion**: the earlier point-estimate improvement (§3-4 above) is well within what
sampling noise alone could produce on this 257-trade sample — **neither the mean-P&L improvement nor the
Sharpe-ratio improvement clears conventional statistical significance.** The drawdown reduction (§3) remains
a real, single-path descriptive fact about this specific historical sample, but is not itself evidence of a
generalizable improvement (a single equity-curve's own drawdown is not a distribution that can be bootstrapped
the same way a mean or Sharpe ratio can, and no claim to the contrary is made). **VIX-conditioned sizing for
Monday-RTH is, on the evidence gathered so far, an unconfirmed, plausible-but-unproven idea — not a validated
enhancement.** This does not mean the underlying mechanism is wrong; it means this specific 257-trade,
weekly-cadence sample does not carry enough statistical power to distinguish this modest an effect from noise.
A larger sample (more years of data, once available) or a more responsive/aggressive sizing scheme (this
trial's own multiplier range was modest, mean 1.084, rarely straying far from 1.0) are both named as
legitimate ways a future attempt could sharpen this test — not pursued further in this pass.
