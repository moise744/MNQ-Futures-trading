# XAU/USD Phase 5 — Hypothesis H47 Results: Top-Quartile Threshold Replicates Strongly OOS — SUPPORTED

**Result: SUPPORTED under its own frozen decision rule — the strongest result yet on this candidate.**
Executed exactly as pre-registered in `reports/XAUUSD_PHASE5_HYPOTHESIS_H47_PREREGISTRATION.md`. Script:
`scripts/xauusd_phase5_h47_top_quartile_validation.py`.

## 1. Result

Fixed threshold `|breakeven_change| ≥ 0.0300` (H45's own 75th-percentile value, computed on the 2008-2018 dev
block, carried forward unchanged), tested fresh on the untouched 2019-2022 validation block.

- **Gate 1**: n=345, r=+0.2418, CI=[+0.1225, +0.3496], p=0.0000. **PASSES.**
- **Gate 2**: mean edge = +3.4693 pts vs. H43's own worst-case cost of 1.5855 pts. **Exceeds cost by 2.19x.**
- **Decision: SUPPORTED.**
- Sharpe = +0.18864. DSR = 0.000000 (fails).

## 2. The pattern across every magnitude-threshold trial on this candidate

| Trial | Sample | n | r | p | Clears cost |
|---|---|---|---|---|---|
| H43 (pooled) | dev | 2,869 | +0.0647 | 0.0072 | no (~2.76x short) |
| H44 (above-median) | dev | 1,427 | +0.0847 | 0.0020 | no (~1.23x short) |
| H45 (top-quartile) | dev | 730 | +0.1212 | 0.0020 | yes, 1.50x |
| H46 (median, FIXED) | **validation** | 598 | +0.1713 | 0.0000 | yes, 1.03x |
| **H47 (top-quartile, FIXED)** | **validation** | 345 | **+0.2418** | 0.0000 | **yes, 2.19x** |

**Both magnitude thresholds derived on the dev block now independently replicate on the untouched validation
block, and in both cases the out-of-sample effect is LARGER than the in-sample effect that produced the
threshold** — the opposite of what overfitting or threshold-mining would predict (those would show shrinkage
OOS, not growth). This is now the second consecutive non-adaptive fixed-threshold OOS test on this candidate to
show this pattern, not a one-off.

## 3. DSR still fails, and what that now means given the fuller picture

Sharpe improved substantially with the tighter threshold (0.0897 at H46's median cut → 0.1886 at H47's
top-quartile cut) — a meaningfully better risk-adjusted number, moving in the right direction as the signal is
concentrated further. It is still not enough to clear the DSR bar given this track's own now-large (48-trial)
ledger, most of whose entries are null results with Sharpe near zero — the benchmark for "best Sharpe expected
by chance across this many trials" is itself elevated by the ledger's own size, a property of DSR's own
design (0.5), not evidence against this specific candidate. Vol-scaling (this session's own immediately prior
diagnostic) ruled out a simple position-sizing fix; the remaining honest interpretation is that this candidate's
Sharpe, while improving and directionally consistent with tighter concentration, has not yet reached the level
DSR demands at this track's current trial count.

## 4. Updated overall assessment of the breakeven-inflation candidate

Now the single most extensively and rigorously tested candidate on the XAU/USD track: dev-block discovery
(H43) → magnitude concentration (H44) → adaptive-threshold-artifact lesson learned and disclosed (H45) →
non-adaptive fixed-threshold OOS replication, twice, both strengthening rather than weakening (H46, H47) →
CPCV path-stability check (25/28 paths positive, one named weak region) → vol-scaling ruled out as a DSR fix
(this session). **Correlation/p-value evidence, cost-clearance evidence, and OOS-replication evidence are all
now strong and mutually reinforcing. DSR remains the one unresolved leg of RESEARCH_RULES.md 0.5's full toolkit.**
Per 0.5's own explicit standard — PSR/DSR, PBO, CPCV, and purged/embargoed CV are named as complementary,
non-substitutable tools, none individually sufficient — this candidate still cannot be called Category C
(cost-net tradable, fully validated) on DSR grounds alone, however strong the other legs now are. This is
disclosed plainly, not resolved by argument.

## 5. Variant budget

XAU/USD trial 48 of 50 (2 remaining after this trial).

## 6. CORRECTION (added same session, after further DSR investigation)

The DSR figure above (0.000000) was computed against a **biased benchmark** — 3 unrelated trials (H12/H30/H36)
had logged a volatility-difference metric, not a trading return series, as their `return_series`, inflating
the expected-max-Sharpe-under-null benchmark from a corrected 0.154 to a biased 0.760. **Corrected DSR for
H47: 0.7448** — a materially stronger result than originally reported. Full detail, methodology, and the
same correction applied to every other affected trial on this track:
`reports/XAUUSD_VARIANT_BUDGET_DSR_BENCHMARK_CORRECTION.md`. This does not change Gate 1/Gate 2/the SUPPORTED
decision above (neither used the DSR benchmark) — only the DSR figure itself and this doc's own §3 discussion
of what DSR failure meant are superseded.
