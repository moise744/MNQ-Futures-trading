# MNQ Corwin-Schultz-Spread Daily Persistence — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.399)
**Track:** Track B, autonomous continuation (robustness check on the just-validated illiquidity-clustering finding)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

Directly follows v22.399's own finding that Roll's (1984) implied bid-ask spread clusters day-to-day (illiquidity persistence, a decisive two-gate pass with 6/6-year replication). Since the Corwin & Schultz (2012) high-low spread estimator is theoretically distinct from Roll's own — high-low range ratios over 2 consecutive periods, not serial return covariance — and was already shown to share only ~5% of its own variance with Roll's spread at intraday resolution (v22.294, r²=0.054), this screen asks whether the just-validated illiquidity-clustering phenomenon is a genuine, estimator-independent property of MNQ's own microstructure, or an artifact specific to Roll's own bid-ask-bounce construction.

## 2. Construction

Reuses `build_panel()` from `mnq_corwin_schultz_spread_volatility_evidence_gathering.py` verbatim (the already-verified causal, day-boundary-respecting CS-spread estimator). The per-bar `cs_spread` column is aggregated to one mean value per RTH trading day, causally normalized by a trailing 20-day rolling average (shifted one day), terciled within each block; forward target = the following trading day's own mean cs_spread. Identical aggregation/shift logic to `MNQ_ROLL_SPREAD_DAILY_PERSISTENCE_EVIDENCE_GATHERING.md`'s own construction, already verified against a synthetic boundary case that same round — not re-verified here as a genuinely identical code pattern.

## 3. Result — a second decisive two-gate pass, even cleaner than Roll's own

| Block | n LOW-illiquidity days | n HIGH-illiquidity days | LOW mean next-day cs_spread | HIGH mean next-day cs_spread | diff | p |
|---|---|---|---|---|---|---|
| Dev (2020–2022) | 252 | 252 | 0.00015 | 0.00024 | +0.000086 | **0.0000** |
| Val (2023–2025) | 257 | 257 | 0.00014 | 0.00019 | +0.000056 | **0.0000** |

**Year-by-year replication: all 6 years, every single one at p=0.0000, zero dissent** — cleaner than Roll's own version (which had 6/6 significant but at varying p-levels 0.001-0.003 in the weaker years).

## 4. Redundancy check against the Roll-spread daily persistence classifier — a genuine, disclosed finding

At daily-aggregate resolution (n=1,527, full 2020-2025 overlap): correlation r=0.8239, r²=0.6788 between the two estimators' own causal spread ratios. **This is a materially higher overlap than the same two estimators show at intraday bar resolution (r²=0.054, v22.294)** — daily averaging substantially smooths out estimator-specific microstructure noise, revealing that both are largely tracking a common, latent "how illiquid was today" factor once aggregated to the daily level, even though they diverge considerably bar-by-bar.

## 5. Classification

**PROMISING/EXPLORATORY for magnitude, decisively, on its own gross statistics** — a genuine, well-corroborated two-gate pass with 6/6-year replication and zero sign instability. **Honestly disclosed, not treated as a wholly independent sixth confirmation**: given the r²=0.68 daily-resolution overlap with Roll's own already-validated finding (v22.399), this is best read as robustness evidence that the illiquidity-clustering phenomenon is estimator-independent (it survives a structurally different construction methodology, ruling out an idiosyncrasy specific to Roll's own covariance-based measure) rather than as a second, largely-orthogonal magnitude classifier the way the overnight-vs-RTH-day range classifiers were.

## 6. Interpretation

MNQ's own daily illiquidity level clusters over time regardless of which classical spread estimator is used to measure it — a genuinely robust finding, not an artifact of one specific estimator's own construction. The two estimators' own sharp divergence at intraday resolution (r²=0.054) but convergence at daily resolution (r²=0.68) is itself informative: each estimator plausibly carries real, distinct intraday noise/signal at the 1-minute scale, but both converge on the same underlying daily-scale illiquidity state once that noise is averaged out.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
