# XAU/USD Phase 5 — Hypothesis H36 Results: Pre/Post-COT-Release Volatility Regime — SUPPORTED, DESCRIPTIVE ONLY

**Result: SUPPORTED, DESCRIPTIVE ONLY** (no Category B/C — no options data owned to monetize a pure volatility
view; a disclosed Friday-vs-COT confound this construction cannot fully separate). Executed exactly as
pre-registered in `reports/XAUUSD_PHASE5_HYPOTHESIS_H36_PREREGISTRATION.md`. Script:
`scripts/xauusd_phase5_h36_cot_release_vol_regime.py`.

## 1. Result

| | n | mean diff (post−pre vol) |
|---|---|---|
| Fridays | 574 | −0.000017 |
| Mon–Thu | 2,296 | −0.000030 |

**Diff-in-diff = +0.000013, CI=[+0.000006, +0.000020], p=0.0000.** Decisively significant and correctly signed:
Friday's own post-15:30-ET volatility declines *less* (relatively rises more) than the Monday–Thursday baseline
across the same clock window — the same qualitative compression-then-expansion-relative-to-baseline signature
H12 (FOMC) and H30 (NFP) both already found.

## 2. Interpretation

**Third independent replication of the scheduled-information-arrival volatility-regime pattern** on this track,
now spanning a central-bank policy event (FOMC), a monthly government macro release (NFP), and a weekly
recurring positioning report (COT) — three structurally different event types, all showing the same directional
volatility signature. This strengthens the case, first raised at H30, that this is a general market-microstructure
phenomenon (information arrival → temporary realized-vol elevation) rather than something specific to any one
release type.

**The disclosed confound, addressed as honestly as it can be with owned data**: this construction cannot fully
separate "Friday, because COT is released" from "Friday, because it's the last trading day of the week" — no
COT-free Friday exists to use as a control within this instrument's own history. The effect could be COT-specific,
a generic pre-weekend-positioning effect, or (most likely, given the FOMC/NFP precedent) both contributing. This
is stated as a real limitation, not resolved by this test.

## 3. Disposition

**No Category A/B/C classification applies** — identical disposition to H12/H30, for the identical reason (a
volatility-difference statistic, not a monetizable return series, and no options data owned). This is Discovery
Phase-1 mechanism-confirmation work: informative about market structure, not a new tradable candidate. Per the
established H12/H30 precedent, this trial's own DSR contribution is similarly out-of-domain (Sharpe not
comparable to return-series trials) — flagged for the same future methodology-sensitivity follow-up already
noted for H12/H30, not resolved here.

## 4. Variant budget

Trial logged: `hypothesis_id="XAU_H36_cot_release_vol_regime"`, phase 5. XAU/USD trial count now **36 of 50,
14 remaining.**
