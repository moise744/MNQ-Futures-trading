# XAU/USD Phase 5 — Hypothesis H7 Pre-Registration: Gold/Silver Ratio Mean-Reversion

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20).

## 1. Candidate and data

Phase 1 candidate **#7** (gold/silver ratio mean-reversion), ranked #7 in the Phase 4 queue — explicitly flagged there for genuine multi-year non-reversion regime risk (the ratio trended for years without reverting on any tradeable horizon in the 1990s–2000s), carried forward here rather than dropped. **Source**: XAG/USD (spot silver), same Dukascopy downloader already used for XAU/USD (`xauusd-dukascopy-downloader`, `instruments.py` confirms `XAGUSD` support, `minute_candles_start=2003-05-05`, identical start to gold) — no new vendor, per RESEARCH_RULES.md 0.3's preference for reusing the same, already-audited feed. Downloaded bid+ask, 2003-05-05 → 2018-12-31 (matching the gold development block).

## 2. Mechanism and named loser (0.6) — directionally predicted, sign-gated per the H4 lesson

The gold/silver price ratio has historically traded within a range relative to its own trailing baseline, with deviations attributed to temporary relative supply/demand or positioning imbalances between the two metals rather than a permanent repricing of their relationship — predicting that a large deviation from the ratio's own trailing baseline should **partially revert** toward it. **Named loser**: relative-value/pairs traders on the other side of the reversion, if it is real; the flagged regime risk above is the honest acknowledgment that this reversion may not hold reliably on any specific tradeable horizon.

**Directional prediction**: deviation from baseline should **negatively** predict the ratio's own subsequent change (a positive deviation — ratio above baseline — should be followed by the ratio falling; a negative deviation should be followed by the ratio rising). Per the H4-derived standing methodology note, Gate 1 requires both significance and this predicted sign.

## 3. Construction — frozen, log-ratio / relative-return methodology (distinct from H1–H6, justified)

This is a **relative-value** mechanism (a bet on the relationship between two prices, not either price alone), so unlike H1–H6's absolute-point markouts, returns and costs are measured in **log-ratio (relative percentage) terms** — the standard, appropriate unit for a pairs/ratio trade:

1. `log_ratio[t] = log(gold_close[t]) - log(silver_close[t])`, monthly (both bid-close-based, same construction as gold's own hypotheses).
2. `baseline[t] = trailing 24-month rolling mean of log_ratio` (a genuinely long baseline window, chosen specifically because of the flagged regime risk — a short baseline would too easily mistake an emerging new trend for a "deviation").
3. `deviation[t] = log_ratio[t] - baseline[t]`.
4. `log_ratio_change[t] = log_ratio[t+1] - log_ratio[t]` (the pairs trade's approximate next-month relative return).

## 4. Sample period

**2008-01 → 2018-12** (not the full 2003 start) — this hypothesis relies on real spread-cost data for **two** legs (gold and silver), and silver's own liquidity in Dukascopy's earliest years is plausibly at least as thin as gold's own measured 2003–2007 elevation (Phase 2 audit) — the same liquidity-sensitivity reasoning as H1/H4, applied here because Gate 2 depends on both legs' spread reliability, not because the ratio mechanism itself is inherently short-horizon. Combined with the 24-month baseline burn-in, effective testable months begin in 2010.

## 5. Statistical test and decision rule — directionally gated (H4/H6 pattern)

**Gate 1**: `block_bootstrap_correlation(deviation, log_ratio_change)`, block_size=3, n_bootstrap=2000, seed=0. Decision requires **both** p<0.05 **and** the correlation being **negative** (matching the predicted reversion direction). A significant positive correlation is reported as FALSIFIED — wrong-signed (would suggest deviation trending further rather than reverting), not as passing.

**Gate 2** (only if Gate 1 passes): implied rule `trade_side = -sign(deviation[t])`, applied to `log_ratio_change[t]` → `realized_relative_return[t] = trade_side * log_ratio_change[t]`. Cost: approximate round-trip percentage cost for the two-legged trade = `2 * (gold_spread[t]/gold_close[t] + silver_spread[t]/silver_close[t])` at the entry month-end bar (the `2×` reflecting the worst-case inflation factor used throughout this track's hypotheses — entering AND exiting both legs), compared against `realized_relative_return`.

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, mean realized_relative_return ≤ mean cost → Category B.**
- **Gate 1 passes, mean realized_relative_return > mean cost → Category C.**

## 6. Variant-budget logging

`hypothesis_id="XAU_H7_gold_silver_ratio_reversion"`, phase 5, trial 7 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A different baseline window, a different sample period, or testing the ratio's *level* rather than deviation-from-trailing-baseline would each be a new, separately-logged variant.
