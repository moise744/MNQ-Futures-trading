# MNQ Direct COT Positioning (Micro E-mini Nasdaq-100) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.177)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

Every prior COT screen this program has run (v20.4 Asset Manager/Leveraged Fund, v22.42 Dealer) used the full-size NQ E-mini contract as a disclosed proxy for MNQ's own institutional positioning. The CFTC has separately tracked a Micro E-mini Nasdaq-100 report (code 209747) since 2020-08-04 — `data/cot/mnq_cot_2020_2025.csv`, already downloaded and used extensively under the *archived* pre-v19 program (COT concentration, contrarian-flow, leveraged-funds-momentum, Hypotheses VVVV/WWWW), but never tested under the current program's own two-gate methodology. This screen is genuinely new work under the current active program (Part II §II.13) — a fresh Asset Manager/Leveraged Fund test using this session's own standard split, reusing only the already-debugged publish-lag/panel utility logic, not resuming any of the archived program's own closed hypotheses.

**Disclosed coverage limitation**: CFTC coverage begins 2020-08-04, ~30 weeks later than this program's own usual 2020-01-01 start — development is 2020-08-04 through 2022-12-31, narrower than the usual convention, disclosed rather than silently forced.

**Mechanism, named loser, both tested equally**: identical framing to v20.4's own NQ-proxy screen — CONTINUATION (Asset Managers as informed/fundamentally-driven flow) vs. CONTRARIAN/SQUEEZE (Leveraged Funds' own crowded positioning as a contrarian signal).

## 2. Construction

`scripts/mnq_direct_cot_positioning_direction_evidence_gathering.py`. Reuses the publish-lag/panel pattern verbatim, applied directly to MNQ's own COT report instead of NQ's.

## 3. Result

| Group | Block | n | r | p |
|---|---|---|---|---|
| Asset Manager | Development | 99 | −0.0963 | 0.343 |
| Asset Manager | Validation | 155 | −0.0782 | 0.333 |
| Leveraged Fund | Development | 99 | +0.0576 | 0.571 |
| Leveraged Fund | Validation | 155 | +0.0171 | 0.833 |

Both categories are sign-consistent across blocks (Asset Manager leans contrarian in both; Leveraged Fund leans continuation in both) — no sign flip — but neither category clears significance in either block.

## 4. Classification

**NULL, both categories.** Consistent with v20.4's own already-NULL result using the NQ proxy — the direct MNQ-specific data does not surface a signal the proxy missed. Closes out MNQ's own direct COT report as a source distinct from the NQ full-size proxy.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
