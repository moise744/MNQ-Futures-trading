# MNQ Overnight-Level Confirmed Breakout — Continuation — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.339+)
**Status:** Track B, a fourth fresh BASE mechanism this session — the complement of the already-tested overnight-level sweep-failure-reclaim fade. Budget-free Discovery-phase, no variant budget consumed. **MARGINAL for CONTINUATION — a real, well-powered development effect that fades (partially flipping sign) in validation.**

## 1. Motivation

Tests the complement of the already-tested overnight-level sweep-failure-reclaim candidate (v21.6, MARGINAL, which fades sweeps that reclaim within 15 minutes): overnight-level sweeps that do NOT reclaim within the same 15-minute window (a genuine, sustained break), tested for continuation. Never tested on this reference level before.

**CONTINUATION account:** a sweep that survives 15 minutes without being reclaimed reflects a genuine, sustained shift beyond the overnight session's own boundary, favoring continuation. **EXHAUSTION/REVERSAL account:** the level-defense window itself consumes the breakout's own urgency, favoring reversal once RTH's own deeper liquidity fully engages. Both tested equally.

## 2. Construction

`scripts/mnq_overnight_confirmed_breakout_continuation_evidence_gathering.py`. Reuses the frozen overnight-level sweep detection verbatim (v21.6). A confirmed-breakout event fires at the bar exactly 15 bars after the sweep bar, for every sweep never reclaimed within that window — the earliest point "no reclaim occurred" is genuinely causally knowable. Forward return measured from that confirmation bar's own close.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=175) | **SIG 5m (p=0.0007), SIG 10m (p=0.0040)**, ns 15m (p=0.0713 near-miss) | mirror image |
| Validation (n=201) | ns at all 3, weak wrong-sign at 5m/10m, essentially exactly zero at 15m | mirror image |

Development decisively confirms the continuation account at the two shorter horizons, with a near-miss at 15m. Validation shows no significance anywhere and drifts to the opposite sign at the two shorter horizons — a partial fade with a mild sign flip, not a clean same-sign non-replication.

## 4. Classification

**MARGINAL for the CONTINUATION account.** A real, decisive development-block effect on a genuine event (only 175/201 events per block — sweeps of the overnight range that are never reclaimed are inherently rare, 79.0% of sweeps reclaim per v21.6's own descriptive statistic) that does not survive validation. Consistent with the program's own well-established "real dev effect, fades in validation" shape, here with a partial sign drift rather than a clean fade to zero.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
