# MNQ — NQ E-mini COT Positioning → Forward Weekly Direction — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Data layer:** `OHLC+options`-adjacent (Part I §3) — CFTC Commitment of Traders positioning, a public futures-market-structure data source, already owned.
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget.
**Script:** `scripts/mnq_cot_nq_eminis_positioning_direction_evidence_gathering.py`

## 1. Motivation and prior context

**Reasonable hypothesis / prior context only, not evidence (Part VI):** the archived program's own `nq_assetmgr_cot_direction_evidence_gathering.py` (pre-v18, frozen MNQ ledger 195/205) ran a dev-block-only (2020–2023) pass on Asset Manager net positioning in the full-size NQ contract and found a directional lean (predicted sign: contrarian — elevated AM net-long followed by a below-average forward move), deliberately holding back 2024+ for a possible later validation that was never formally pursued (no COT-positioning hypothesis appears among that ledger's completed trials). That candidate belongs to the frozen v1–v17 ledger and is not resumed here. This screen is a genuinely new Discovery-phase test under the current active program, reusing only the already-debugged publish-lag/panel-construction utility logic verbatim (Part II §II.8), and using this session's own standard 2020–2022/2023–2025 two-gate split computed openly from the start — not the old script's own artificially withheld block.

**Mechanism / named loser (Part II §II.6), both tested, neither assumed:** Asset Managers (comparatively informed, fundamentally-driven institutional flow) — continuation story: rising net-long reflects genuine accumulation. Leveraged Funds (CTAs, momentum-driven) — contrarian story: crowded positioning is itself a contrarian signal (few new buyers left, vulnerable to a squeeze-driven reversal).

NQ (full-size E-mini Nasdaq-100, CFTC code 209742) is used as a disclosed proxy for MNQ's own institutional positioning (both track the identical underlying index; only the multiplier differs) — not MNQ's own literal COT report.

## 2. Construction

Weekly net positioning (long − short) as a fraction of open interest, rolling 52-week z-score, causally lagged to the next Monday strictly after a 3-day CFTC publish lag (`next_monday_strictly_after`, self-tested, reused verbatim). Forward return: log(exit close / entry open) over the following week (5 trading days). Pearson correlation, matching the archived script's own convention.

## 3. Results

| Group | Block | n | r | Direction | p |
|---|---|---|---|---|---|
| Asset Manager | Dev (2020–2022) | 156 | -0.1382 | contrarian | 0.0854 |
| Asset Manager | Val (2023–2025) | 155 | +0.0382 | continuation | 0.6374 |
| Leveraged Fund | Dev (2020–2022) | 156 | +0.0914 | continuation | 0.2563 |
| Leveraged Fund | Val (2023–2025) | 155 | -0.0002 | contrarian | 0.9982 |

## 4. Interpretation

Neither group reaches significance in either block, and both flip sign between dev and validation — the Asset Manager dev-block near-miss (p=0.0854, contrarian, matching the archived program's own directional hint) does not survive to validation, which flips to continuation and is far from significant. Leveraged Fund shows no pattern at all, with the validation-block correlation essentially zero.

**Classification: NULL**, both groups. Consistent with this session's broader pattern: a weak, dev-only near-miss that does not clear both gates. Not escalated — no post-hoc narrowing or threshold adjustment attempted.

## 5. Note

This closes out the most immediately available options/positioning-adjacent data source not yet tested this cycle. Remaining largely-untested owned series: VIX9D (term-structure angle), DIX (direct dark-pool buying-pressure signal, distinct in construction/mechanism from GEX), and VIX futures leveraged-fund positioning (`data/cftc_cot/vix_futures_leveraged_weekly.csv`) — candidates for a future session, not pursued further here absent a materially different, independently-motivated construction.
