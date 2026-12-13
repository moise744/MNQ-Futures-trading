# MNQ — NR7 ("Narrowest Range of 7") Breakout

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.83)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_nr7_breakout_evidence_gathering.py`

## 1. Motivation

A genuinely fresh, classical, named technical setup never explicitly tested in this program: NR7 ("Narrowest Range of 7," Toby Crabel's own systematic-trading literature) — a day whose own RTH range is the narrowest of the trailing 7 trading days. Distinct from the already-tested generic rolling-percentile range-compression screens (MNQ v19.4, XAU/USD v20.15), which used a rolling percentile threshold rather than this specific, well-known, exact "narrowest-of-7" definition.

## 2. Mechanism (named loser, Part II §II.6)

**Crabel's own continuation account**: an NR7 day reflects a period of unusually tight consensus/low volatility, and the following day's own directional break of the NR7 day's own range reflects a genuine resolution of that compressed uncertainty. **Reversal account**: the breakout overextends on the NR7 day's own now-resolved but still-thin liquidity. Per the staleness gate (Part II §II.7): this is a decades-old, heavily-publicized setup — a strong prior expectation of a null or non-replicating result applies, disclosed here before any result was seen.

## 3. Construction

RTH-only, pure OHLC, daily bars (Crabel's own original formulation is daily-bar-based). NR7 day = RTH range is the minimum of the trailing 7 trading days. The following day's own first bar closing beyond the NR7 day's own high/low defines a breakout event. Forward return signed onto breakout direction, tested at 5/10/15/30/60-minute horizons. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Horizon | n | mean signed ret | p |
|---|---|---|---|---|
| Dev | 5m | 149 | −0.000103 | 0.5087 |
| Dev | 10m | 149 | +0.000033 | 0.5833 |
| Dev | 15m | 149 | −0.000067 | 0.8840 |
| Dev | 30m | 149 | −0.000050 | 0.6047 |
| Dev | 60m | 149 | −0.000664 | 0.0500 |
| Val | 5m | 147 | −0.000104 | 0.9167 |
| Val | 10m | 147 | −0.000088 | 0.4827 |
| Val | 15m | 147 | −0.000113 | 0.9893 |
| Val | 30m | 147 | −0.000255 | 0.5007 |
| Val | 60m | 147 | −0.000307 | 0.5000 |

## 5. Interpretation

**A clean null.** No cell in either block reaches significance (the closest, development's own 60m, lands exactly at the p=0.05 boundary but does not replicate in validation, p=0.5000). Both blocks lean weakly toward fade/reversal at most horizons, with no meaningful, consistent effect size. Consistent with the staleness-gate expectation for one of the most widely-known named setups in classical technical-analysis/systematic-trading literature.

**Classified NULL.**

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
