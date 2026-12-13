# XAU/USD: Gold Futures Managed Money COT Positioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.169)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation and provenance

A genuinely fresh test of gold futures Managed Money (CFTC Disaggregated COT report, COMEX GOLD) net positioning as a predictor of spot XAU/USD's own forward return, under the *current* program's own two-gate methodology.

**Not a reopening**: the archived pre-v18 FX/gold macro-causal-model program tested gold Managed Money positioning under Hypotheses H26/H34 using 2010-2018-era CFTC data, under a *different* program's own methodology (that ledger is frozen at 65/65, Part III). This screen is genuinely new work under the current active program per Part II §II.13 ("starting research under a new program — or with genuinely extended data — is never a reopening"): the raw CFTC Disaggregated COT data was extended fresh through 2025 this session (`scripts/build_gold_cot_dataset_2019_2025.py`, downloading `fut_disagg_txt_2019.zip` through `fut_disagg_txt_2025.zip` from CFTC's own public archive and concatenating with the original frozen 2010-2018 file), the current program's own standard 2020-2022/2023-2025 two-gate split and block-bootstrap-free (plain Pearson, matching the already-established MNQ COT-panel convention) significance test are used, and the target is spot XAU/USD (Dukascopy corpus) directly, not a futures-only construction.

## 2. Construction

`scripts/xauusd_gold_managed_money_cot_evidence_gathering.py`. Reuses the exact publish-lag/panel-construction pattern already debugged on MNQ's own COT screens (`next_monday_strictly_after`, rolling 52-week z-score of net Managed Money position as % of open interest) verbatim, applied to XAU/USD's own NY-session daily close (`build_ny_session`, already-established convention) instead of MNQ RTH bars.

**Mechanism, named loser, both tested equally**: CONTINUATION (Managed Money as informed/trend-following capital — a rising net-long reflects genuine accumulation) vs. CONTRARIAN/SQUEEZE (Managed Money positioning as gold-market commentary's own most-cited "crowded trade" indicator — an extreme net-long leaves few new buyers, vulnerable to a squeeze-driven reversal). Staleness-gate expectation disclosed up front — this is arguably the single most widely-discussed positioning relationship in gold-market commentary.

## 3. Result

| Block | n | r | p | Lean |
|---|---|---|---|---|
| Development (2020-2022) | 156 | −0.0520 | 0.5193 | Contrarian/squeeze (ns) |
| Validation (2023-2025) | 155 | −0.0493 | 0.5425 | Contrarian/squeeze (ns) |

Both blocks lean the same direction (contrarian) with remarkably consistent magnitude (−0.052 vs. −0.049) — no sign flip — but neither approaches significance.

## 4. Classification

**NULL.** The sign consistency is disclosed honestly but does not meet the bar for MARGINAL (which requires at least one block to actually reach significance). Consistent with the staleness gate (Part II §II.7) for one of the most publicly-discussed gold-positioning relationships. Not escalated by adjusting the rolling window or lag after seeing the result.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
