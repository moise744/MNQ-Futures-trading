# H_S improvement family (v22.437) -- NULL, nothing adopted

Script `scripts/hs_improvement_family.py`. Unsized per-contract P&L on all raw signals (n=193 trades, dev 2020-22 / val 2023-25), entry + 2xATR stop untouched, adopted arm/trail 1.0xATR baseline reproduced exactly (24,547).

## Predictors (7, causal at signal close, partial on causal_vol, Holm)
vol_ratio, prior-day VA width/ATR, signal-day CLV, distance vs 200d SMA, prior 5d return, distance to prior POC, count of prior-10-day closes below VAL. None passes. Nearest: ext200 (val p .045, dev p .23, Holm .46) -- sign consistent (closer to/above the 200d average = worse) but not significant; not adopted. All others null.

## Exit levers (all reported)
| design | dev total / DD | val total / DD |
|---|---|---|
| hold5 (adopted) | 3,149 / -11,801 | 21,399 / -6,900 |
| hold3 | 4,424 / -7,360 | 8,615 / -9,335 |
| hold4 | 6,735 / -8,982 | 18,448 / -6,860 |
| hold7 | 5,936 / -14,712 | 31,155 / -6,860 |
| hold10 | 5,586 / -14,436 | 32,650 / -6,860 |
| POC target (h5) | -6,608 / -11,581 | 8,118 / -5,356 |
| no trail (h5) | 1,335 / -12,753 | 16,156 / -7,761 |
None meets the fixed rule (better total AND no-worse DD in both blocks). Read: the trailing stop clearly helps (no-trail worse in both blocks); a POC target destroys the dev block (caps winners while the losers remain); longer holds (7-10) raise total in both blocks but deepen the dev drawdown, would create overlapping positions with MIN_GAP=5 (not modelled), and the validation gain tracks the 2023-25 bull market -- a tunable parameter with a monotone, regime-flavoured pattern is exactly the overfit shape, so hold 5 is kept.

## Conclusion
H_S entry, exit, and risk layers are at the point where remaining changes are either tuning or fail. The adopted hybrid stands. Genuine remaining upside is outside the strategy: out-of-sample data past 2025-12 (cannot be tested now), cost-net/paper trading, and portfolio combination with other strategies. Not a hypothesis test; no variant budget.
