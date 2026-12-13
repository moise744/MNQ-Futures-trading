# MNQ Discovery-Phase Evidence-Gathering: FINRA Daily Short-Sale-Volume Ratio (NDX-100 Aggregate), 2022 Pilot — Primary Construction WRONG-SIGNED, Not Escalated; a Disclosed, Unregistered Secondary Observation, Not Chased

**Budget-free Discovery-phase work (RESEARCH_RULES.md 0.15/0.20). No hypothesis pre-registered or tested. Not logged
against the MNQ variant budget.**

## New primary source

FINRA's own Consolidated NMS Daily Short Sale Volume Files
(`https://cdn.finra.org/equity/regsho/daily/CNMSshvol{YYYYMMDD}.txt`) — free, no key, no registration, a
predictable per-date URL, pipe-delimited, coverage from 2018-08-01 onward. Verified accessible and well-formed
via a direct single-day fetch before building anything (confirmed columns: `Date|Symbol|ShortVolume|
ShortExemptVolume|TotalVolume|Market`). Full-text search of `reports/` and `scripts/` confirms no prior
hypothesis on either track has used this data source.

## Mechanism

Short sellers are, on average, informed traders (Diether, Lee & Werner 2009, "Short-Sale Strategies and Return
Predictability," *Review of Financial Studies* — a real, peer-reviewed, independently-citable academic source).
An elevated aggregate short-sale-volume ratio across large NDX-100 constituents was predicted to reflect
genuine bearish informed positioning, predicting LOWER subsequent MNQ returns — the mirror-opposite predictor
type and sign from the already-SUPPORTED Hypothesis TTTTTT (SEC Form 4 insider buying, predicting HIGHER
subsequent returns), reusing TTTTTT's own identical NDX-100 constituent list (`build_ndx_insider_flow_dataset.
NDX_TICKERS`, RESEARCH_RULES.md 0.11) and its own 20-day rolling-window, 10-trading-day-forward-return convention, for
direct comparability.

## Scope

`scripts/finra_short_volume_ratio_evidence_gathering.py`. A 2022-only pilot (chosen given this project's own
repeated finding that 2022 is a genuine MNQ regime outlier, and to bound download cost before any full
multi-year commitment) — 251 of 260 business days successfully downloaded and aggregated.

## Result

| Construction | n | r | p | Signed correctly? |
|---|---|---|---|---|
| **20-day rolling sum (pre-specified primary construction, matching TTTTTT's own convention)** | 232 | +0.0397 | 0.5472 | **No — WRONG-signed, decisive null** |
| Raw (unsmoothed) daily ratio (secondary, only examined after the primary construction failed) | 232 | −0.1214 | 0.0650 | Yes — a genuine near-miss |

**The construction I actually intended to test — the 20-day rolling sum, chosen in advance to mirror TTTTTT's
own already-validated methodology — is a clean, decisively wrong-signed null even on this single year.** Not
escalated to a full 2020-2024 download or a formal hypothesis.

**The raw, unsmoothed daily ratio's own near-miss is disclosed honestly, not chased.** It was discovered only
*after* the pre-specified primary construction had already failed, which is exactly the situation RESEARCH_RULES.md
0.7's discipline against post-hoc re-specification exists to guard against — treating this as confirmatory
evidence, or building a formal hypothesis around it in the same round, would be indistinguishable from
threshold/construction-shopping. It is recorded here as a legitimate, distinct future candidate only: a
freshly, independently pre-registered hypothesis stating the RAW (unsmoothed) daily ratio as its own primary
construction from the start, tested on the full 2020-2023 dev block with a genuinely blind 2024 validation
block, would be a well-motivated future MNQ trial — not spent here, and not assumed to replicate.

## Disposition

Not escalated to a formal MNQ Phase 5 trial this round. The FINRA short-sale-volume data source itself remains
a legitimate, verified, freely-accessible asset for any future candidate. MNQ variant budget unaffected:
195 of 205 used, 10 remaining.
