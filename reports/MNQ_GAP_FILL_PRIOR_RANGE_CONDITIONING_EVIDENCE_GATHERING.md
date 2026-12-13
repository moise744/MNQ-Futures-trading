# MNQ Gap-Fill, Prior-Day-Range Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.366+)
**Status:** Track B, a fresh cross-day range/gap combination on the already-tested gap-fill candidate (v22.26/43, MARGINAL). Budget-free Discovery-phase, no variant budget consumed. **MARGINAL — the EXPANDED-yesterday tercile shows the strongest single development effect found across this candidate's own conditioning family, but CONTRADICTS its own pre-registered account.**

## 1. Motivation

Conditions the overnight gap-fill candidate (v22.26/43, MARGINAL) on whether YESTERDAY's own RTH session range was COMPRESSED or EXPANDED relative to its own trailing average — genuinely distinct from every prior gap-fill conditioning variable already tried (overnight efficiency v22.187/200, NULL; gap magnitude v22.123, NULL; overnight illiquidity v22.296, NULL) — none of which used yesterday's own realized range LEVEL as the conditioning variable.

**COMPRESSED-yesterday account:** a narrow, quiet prior day suggests today's own gap formed on thin information flow, more likely to fill. **EXPANDED-yesterday account:** an active, wide-range prior day suggests genuine ongoing information, making today's own gap less likely to fill (continuation/gap-and-go). Both tested equally.

## 2. Construction

`scripts/mnq_gap_fill_prior_range_conditioning_evidence_gathering.py`. Reuses the overnight-gap construction from v22.26/43 verbatim. day_range = yesterday's own RTH high−low; range_ratio = day_range / a causal trailing-20-day average range, terciled.

## 3. Result

| Tercile | Dev 5m FILL | Dev 10m FILL | Validation 5m/10m/15m FILL |
|---|---|---|---|
| COMPRESSED | ns | ns | all ns |
| MID | ns | ns | all ns |
| EXPANDED | **SIG** (p=0.0280) | **SIG** (p=0.0140) | ns (5m wrong-signed, 10m/15m correctly signed) |

The EXPANDED-yesterday tercile shows a decisive development-block FILL/REVERSION effect — the strongest single cell found across every conditioning attempt on this candidate family — but this **contradicts the pre-registered EXPANDED-continuation account**, which predicted gap-and-go, not fill. Validation is mixed (5m wrong-signed, 10m/15m correctly signed) with no significance anywhere.

## 4. Classification

**MARGINAL** — a real, decisive development-block effect (the strongest yet found on this candidate) that does not survive validation and actively contradicts its own pre-registered discrimination hypothesis, rather than confirming it. Genuinely informative: whatever drives the EXPANDED-day gap's own stronger fill tendency in development, it is not the "genuine information continues" account this screen set out to test. Does not alter v22.26's own pooled MARGINAL classification for the underlying candidate, which stands unchanged.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
