# MNQ Expanding Wedge (Megaphone) Breakout — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.179)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (3/60 used).

## 1. Motivation

The natural complementary test to the just-closed converging-triangle screen (v22.178, NULL): the classical expanding-wedge/"megaphone" pattern — successive swing highs increasing while successive swing lows decrease simultaneously (a broadening range, the mirror-opposite geometric configuration). Not a rescue of the triangle null (Part I §12) — a distinct, independently-motivated geometric configuration that was always a natural complementary question the moment the triangle infrastructure was built (mirroring the established practice of testing genuinely complementary constructions back to back, e.g. v22.6/v22.7).

**Mechanism, named loser, both tested equally**: EXHAUSTION/REVERSAL (an expanding range reflects increasingly erratic, high-emotion two-sided participation with no genuine consensus forming, a classic precursor to capitulation and reversal) vs. ACCELERATION/CONTINUATION (a genuinely expanding range reflects a real, strengthening trend with legitimately growing conviction on each new extreme).

## 2. Construction

`scripts/mnq_expanding_wedge_breakout_evidence_gathering.py`. Reuses the identical fractal-confirmed K=3 swing-point detection and breakout machinery from v22.178 verbatim — only the condition is inverted to expansion (last two confirmed swing highs strictly increasing AND last two confirmed swing lows strictly decreasing simultaneously).

## 3. Result

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Development (2020-2022) | 15,645 | −0.000078 (p=0.0113) | −0.000158 (p=0.0013) | −0.000168 (p=0.0113) |
| Validation (2023-2025) | 14,070 | −0.000043 (p=0.0553) | −0.000027 (p=0.482) | −0.000018 (p=0.683) |

Development is decisively significant at **all three horizons**, exhaustion/reversal-leaning. Validation stays correctly signed at all three horizons — no sign flip anywhere across 6 cells — with the 5-minute horizon landing at a genuine near-miss (p=0.0553), though 10m/15m fade further.

## 4. Classification

**MARGINAL.** A real, sign-consistent development effect that fades in validation without ever flipping sign — one of the cleaner MARGINAL results this program has produced (matching the quality bar of v19.1), but does not clear the two-gate standard since no validation horizon individually reaches p<0.05. Not escalated to a year-by-year replication check this session (reserved for gate-passing candidates per established practice), though this candidate's own 5m near-miss and full sign consistency make it a reasonable one to revisit if a genuinely new confirming angle emerges.

## 5. Addendum: deliberate year-by-year replication exception (v22.181)

Given the full sign consistency across all 6 pooled dev/validation cells and validation's own 5-minute near-miss, a year-by-year check was run immediately, per the established precedent (v19.21, v22.49/50) for deliberately checking a candidate this close before drawing further conclusions.

`scripts/mnq_expanding_wedge_replication_by_year.py`, 5-minute horizon:

| Year | n | mean_signed | p | Lean |
|---|---|---|---|---|
| 2020 | 5,486 | −0.000117 | 0.0627 | Reversal |
| 2021 | 4,980 | −0.000007 | 0.9507 | Reversal |
| 2022 | 5,179 | −0.000105 | **0.0187** | Reversal (SIG) |
| 2023 | 4,891 | −0.000041 | 0.2420 | Reversal |
| 2024 | 4,762 | −0.000016 | 0.5240 | Reversal |
| 2025 | 4,417 | −0.000074 | 0.1467 | Reversal |

**6 of 6 individual years lean reversal — no dissenting year anywhere**, though only 2022 individually clears significance (a genuine power limitation at ~5,000 events/year, not a sign-instability problem). This is a materially stronger replication shape than most MARGINAL candidates in this program's own record, matching the quality bar of the overnight-VWAP-deviation candidate (v22.49/50) and the early stages of `MNQ_CAA1`'s own replication record.

**Classification remains MARGINAL** — the two-gate standard is still not cleared (no pooled validation horizon individually reaches p<0.05), but this candidate's own overall evidentiary shape (full 6/6-year sign consistency, zero cell-level or year-level sign flips anywhere across 12 total tests) makes it one of the more encouraging non-two-gate-passing MNQ candidates currently on record, worth prioritizing for a future robustness/parameter-perturbation check should this line of work continue.

## 6. Addendum: parameter-robustness check (v22.182)

`scripts/mnq_expanding_wedge_robustness_check.py`. Swept the fractal swing-confirmation window K ∈ {2, 3 (original), 5} — 18 cells (3 K × 2 blocks × 3 horizons) total.

| K | Block | 5m | 10m | 15m |
|---|---|---|---|---|
| 2 | Dev | −0.000069 (p=0.0167, SIG) | −0.000104 (p=0.0367, SIG) | −0.000106 (p=0.109) |
| 2 | Val | −0.000044 (p=0.0447, SIG) | −0.000033 (p=0.324) | −0.000033 (p=0.434) |
| 3 | Dev | −0.000078 (p=0.0113, SIG) | −0.000158 (p=0.0013, SIG) | −0.000168 (p=0.0113, SIG) |
| 3 | Val | −0.000043 (p=0.0553) | −0.000027 (p=0.482) | −0.000018 (p=0.683) |
| 5 | Dev | −0.000043 (p=0.155) | −0.000070 (p=0.215) | −0.000072 (p=0.372) |
| 5 | Val | −0.000019 (p=0.384) | −0.000001 (p=0.995) | −0.000002 (p=0.988) |

**All 18 cells lean reversal — zero sign flips anywhere across the entire tested parameter range**, a clean pass of the threshold-artifact-risk check (Part I §11). Notably, K=2's own validation 5-minute cell **independently clears significance** (p=0.0447) — a second parameter value now providing an actual two-gate-adjacent data point, not just directional corroboration. K=5 is weaker overall (a more conservative, later-confirming swing definition reduces event count/power) but remains fully sign-consistent. The original K=3 choice sits within a stable, reasonably strong region of the grid, not an isolated peak.

**Classification remains MARGINAL** — no single K value clears the full two-gate standard at every horizon simultaneously, but the combined evidentiary picture (18/18 parameter-grid cells + 12/12 year/pooled cells, all sign-consistent, one validation cell at K=2 independently significant) makes this the program's own most thoroughly-corroborated non-two-gate-passing MNQ candidate discovered this hunt. A reasonable candidate for continued diligence (realistic-cost check, MAE/MFE trade-level analysis) should this line of work continue.

## 7. Addendum: trade-level MAE/MFE and realistic-cost check (v22.183) — a sobering, tempering result

`scripts/mnq_expanding_wedge_mae_mfe_evidence_gathering.py`. Fade-direction (against the breakout, the exhaustion/reversal account this candidate's own evidence consistently favors), K=3 frozen construction, 15-minute hold, real MNQ point values, net of the disclosed 1.5-point round-turn cost.

| Block | n | mean MFE | mean MAE | MFE/MAE | win rate | gross mean | net-of-cost mean | gross p | net p |
|---|---|---|---|---|---|---|---|---|---|
| Development | 15,645 | 25.60pt | 23.03pt | 1.111 | 50.7% | +2.24pt (SIG) | +0.74pt | 0.0113 | 0.431 (ns) |
| Validation | 14,070 | 27.34pt | 26.92pt | **1.016** | 49.6% | +0.33pt (ns) | **−1.17pt** | 0.683 | 0.240 (ns) |

**This meaningfully tempers, though does not retract, the prior diligence's own encouraging read.** The MFE/MAE ratio is only modestly favorable in development (1.111) and essentially at exact parity in validation (1.016) — a materially weaker excursion profile than this program's own two formally-registered candidates (`MNQ_CAA1` ≈1.09–1.14, `MNQ_SMBR1` ≈1.46–1.55). Net of the disclosed 1.5-point cost, development's own mean collapses from a significant +2.24pt to a non-significant +0.74pt, and validation's own mean turns outright **negative** (−1.17pt). The log-return-based statistical signal that drove the pooled/yearly/parameter-robustness diligence (v22.179/181/182) is real, but it does not clearly translate into a favorable, cost-surviving point-value trade at this specific horizon and direction.

**Revised interpretation**: this candidate's own sign-consistency across every dimension tested (pooled, yearly, parameter grid) remains a genuine, unusual property — but the underlying effect size is thin enough that its own economic materiality (Part I §6) is now in real doubt, not merely undetermined. **Classification remains MARGINAL** (unchanged) — the statistical-existence question and the economic-materiality question are answered separately per Part I §6's own seven-question sequence, and this candidate now has a much weaker case on the materiality side than its own statistical-existence diligence alone would suggest. Not pursued further as a near-term formal-registration candidate; noted for the record as a cautionary example of why trade-level MAE/MFE analysis must accompany, not follow, an otherwise-encouraging statistical read.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
