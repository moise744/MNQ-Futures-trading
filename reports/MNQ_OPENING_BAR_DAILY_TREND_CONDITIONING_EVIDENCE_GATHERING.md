# MNQ Opening-Bar Direction × Daily-Trend Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.401)
**Track:** Track B, autonomous continuation, a Phase F-style combination
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

Conditions the already-established opening-bar-direction continuation candidate (v22.256, MARGINAL — development significant continuation p=0.0047, validation fades to a smaller, non-significant but correctly-signed point estimate) on the RTH session's own preceding daily trend context — a conditioning variable never tried on this candidate before. A classical "buy the dip in an uptrend" swing-trading account, operationalized at the opening-bar timescale: does the opening bar's own direction, when aligned with the prevailing multi-day trend, produce a stronger remainder-of-session continuation than when it opposes that trend?

## 2. Construction

Reuses `build_daily_panel()` from `mnq_opening_bar_direction_evidence_gathering.py` verbatim (the already-verified opening-bar-direction/remainder-of-session-return construction). Daily trend context = sign(yesterday's own RTH close minus a causal trailing 10-day SMA of daily RTH closes, shifted so today's own close never contaminates the comparison — both the prior close and the SMA are fully known before today's RTH open). TREND-ALIGNED = opening-bar direction matches yesterday's own trend sign; COUNTER-TREND = opposes it. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — the pre-registered ordering is NOT confirmed; if anything, the opposite

| Block | Group | n | mean signed remainder-of-session return | p |
|---|---|---|---|---|
| Dev | TREND-ALIGNED | 367 | +0.000856 | 0.0693 (ns) |
| Dev | COUNTER-TREND | 394 | +0.000977 | 0.0500 (ns, near-miss) |
| Val | TREND-ALIGNED | 415 | +0.000152 | 0.9160 (ns) |
| Val | COUNTER-TREND | 353 | +0.000567 | **0.0387** (SIG) |

In development, both groups lean continuation with similar magnitude, but it is the COUNTER-TREND subset — not TREND-ALIGNED as predicted — that lands closer to significance. In validation this reverses more decisively: COUNTER-TREND is individually significant while TREND-ALIGNED shows essentially no effect at all (p=0.916). Both blocks agree in ordering: COUNTER-TREND consistently shows the stronger (or only significant) effect, opposite the pre-registered "buy the dip in an uptrend" prediction in both cuts.

## 4. Classification

**NULL for the discrimination hypothesis** — the daily trend-alignment account is not merely unconfirmed, it is contradicted in the same direction across both blocks: opening bars that oppose the prevailing multi-day trend show a stronger continuation tendency than opening bars that align with it, the reverse of the classical prediction. Does not reopen or alter v22.256's own pooled MARGINAL classification, which stands unchanged.

## 5. Interpretation

A plausible, disclosed reasonable hypothesis, not tested further here: a counter-trend opening move may more often reflect a genuine overnight/premarket information shock strong enough to reverse the prevailing multi-day drift, which then continues to be priced in through the session — whereas a trend-aligned opening move may already be substantially anticipated (consistent with this program's own book-grounded competitive-liquidity-erosion account, v22.0, where the market's own most-expected outcome carries the smallest forward impact). This joins several other regime-discrimination attempts in this program's own record (e.g. v22.29 A/D-line divergence, v22.109 level fatigue) that found the *opposite* ordering from their own pre-registered prediction rather than a clean null — informative about the mechanism's own texture even though it does not sharpen the underlying candidate.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
