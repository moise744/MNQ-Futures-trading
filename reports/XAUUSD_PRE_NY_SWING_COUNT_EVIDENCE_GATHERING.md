# XAU/USD Pre-NY Swing-Point Density — Evidence Gathering (Corrected)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.375)
**Track:** Track B, cross-instrument replication (of MNQ's own v22.372 overnight swing-density classifier)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (XAU/USD-OHLC ledger, 1/60 used, unaffected). `MNQ_CAA1` entirely untouched; `XAUUSD_ARLB1` reclassified ARTIFACT under a separate, related finding (v22.373) — see §5.

## 1. Motivation

Cross-instrument test of the overnight-session swing-point-density magnitude classifier just validated on MNQ (v22.372, decisive two-gate pass, 5/6-year replication): does the pre-New-York-session (Tokyo + London combined, mirroring the already-validated pre-NY-range construction, v22.186) swing-point density predict NY-session realized volatility, and separately, does it discriminate continuation/reversal of the pre-NY session's own net direction into NY? Built and parameterized independently, no assumption the MNQ result transfers (Part I §2/§22).

## 2. A construction bug caught mid-analysis, disclosed in full

The FIRST run of this screen used the same same-UTC-date `tokyo`+`london` grouping already used throughout this XAU/USD track (matching v22.186's own established pattern). That first run produced a suspiciously decisive, uniformly significant Question B (direction) result — every single tercile in both blocks significant at p=0.0000 — which prompted a direct investigation. That investigation led directly to discovering a genuine, confirmed lookahead bug affecting the SAME same-UTC-date `tokyo`+`london` grouping pattern used across this track, documented in full at `reports/XAUUSD_ARLB1_CRITICAL_LOOKAHEAD_BUG_DISCOVERY.md` (v22.373): a given UTC calendar date's own residual `"tokyo"`-labeled fragment (UTC ~22:00–23:59) occurs chronologically AFTER that SAME date's own `"new_york"` session has already closed, so using it as part of "pre-NY" for that date leaks future information.

This script was corrected to combine `tokyo(D-1)` (the genuinely preceding night's own residual fragment) with `london(D)` (already correctly same-date), matching the standing construction rule established in v22.373/v22.374. **All results below use the corrected construction.** The original, buggy Question B result (uniformly significant across every cell) is not reported as a finding — it was an artifact.

## 3. Two questions, both tested with equal seriousness (Part I §6)

- **Question A (magnitude)**: does CHOPPY pre-NY trading (many swing points) predict a LARGER or SMALLER NY realized-volatility session?
- **Question B (direction)**: does swing density discriminate whether NY continues or reverses the pre-NY session's own net (open-to-close) direction?

## 4. Result — Question A (magnitude): a genuine, clean two-gate pass

| Block | n LOW-density | n HIGH-density | LOW mean NY RV | HIGH mean NY RV | diff | p |
|---|---|---|---|---|---|---|
| Dev | 326 | 294 | 0.000182 | 0.000417 | +0.000235 | **0.0000** |
| Val | 320 | 312 | 0.000167 | 0.000394 | +0.000227 | **0.0000** |

**Year-by-year replication (2019–2026 YTD, 8 years)**:

| Year | n LOW | n HIGH | diff | p |
|---|---|---|---|---|
| 2019 | 107 | 105 | +0.000195 | **0.0000** |
| 2020 | 113 | 97 | +0.000273 | **0.0000** |
| 2021 | 105 | 104 | +0.000173 | **0.0000** |
| 2022 | 105 | 101 | +0.000223 | **0.0000** |
| 2023 | 110 | 101 | +0.000143 | **0.0000** |
| 2024 | 109 | 100 | +0.000184 | **0.0000** |
| 2025 | 112 | 98 | +0.000270 | **0.0000** |
| 2026 (YTD) | 65 | 59 | +0.000187 | 0.054 (ns, near-miss, correctly signed) |

**7 of 8 individual years significant, every one at p=0.0000; the 8th (2026, a partial YTD year) is a near-miss and correctly signed — no dissenting year anywhere.** This decisively confirms the underlying mechanism generalizes to XAU/USD, matching MNQ's own equally clean replication shape (v22.372, 5/6 years significant, sixth correctly signed).

## 5. Result — Question B (direction): NULL, correctly

| Block | Tercile | n | mean(signed NY ret onto pre-NY dir) | p |
|---|---|---|---|---|
| Dev | LOW-density | 162 | +0.000594 | 0.155 |
| Dev | HIGH-density | 294 | −0.000012 | 0.931 |
| Val | LOW-density | 154 | +0.000840 | 0.214 |
| Val | HIGH-density | 312 | +0.000229 | 0.653 |

No cell approaches significance. This matches MNQ's own already-established pattern (v22.372's own Question B, also NULL) that a real, well-replicated magnitude classifier does not automatically imply a directional one. It also directly confirms that the ORIGINAL (buggy, uncorrected) Question B result — which had shown decisive significance in every single cell — was entirely an artifact of the lookahead contamination, not a real effect: correcting the construction makes it disappear completely, exactly as happened with `XAUUSD_ARLB1`'s own directional test (v22.373).

## 6. Classification

**PROMISING/EXPLORATORY for the magnitude claim (Question A), decisively** — a clean cross-instrument replication of MNQ's own overnight swing-density classifier, with 7/8-year individual significance and no dissenting year. Explicitly Question A ONLY, no directional claim.

**NULL for the direction claim (Question B)** — and this NULL result is itself methodologically significant: it confirms (independently of the ARLB1 diagnostic) that the lookahead bug identified in v22.373 was the actual source of an otherwise-decisive-looking directional signal, not a coincidental parallel finding.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout. `MNQ_CAA1` entirely untouched.
