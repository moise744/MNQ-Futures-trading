# FX Macro Nowcasting Program — UK Retail Footfall Pilot: Promising Full-Sample, Unstable Under a Split

**RESEARCH_RULES.md Part I. Discovery-phase exploratory screen — NOT a pre-registered hypothesis, NOT a formal test.**
Tests a genuinely different UK consumer-activity data type from the one already characterized (Revolut card-
spending value, Session 4, closed as a null against GBP/USD): ONS retail **footfall** — physical foot-traffic
counts, not spending value. Named as a complementary lead in Session 4's own "next steps," pursued now for the
first time.

## Data source and disclosed limitation

**ONS "UK retail footfall" dataset** (`ons.gov.uk/economy/economicoutputandproductivity/output/datasets/
ukretailfootfall`), sourced from BT Active Intelligence, part of the same official "real-time indicators"
weekly bulletin family as the Revolut series. Downloaded directly (27 August 2026 edition, a real xlsx, "UK
total" weekly footfall index, base 2023 average = 100) — 112 weekly observations, **starting only July 2024**.
Cached at `data/gbp_footfall/ons_footfall_2026-08-27.xlsx`. Publication lag ~4 days, matching the Revolut
series' own established cadence.

**Disclosed limitation, learned directly from the EUR/GBP relative-strength pilot's own earlier
underpowering**: this series is too short (roughly 2.2 years) for a genuine chronological dev/validation
split with adequate power in each block. This screen therefore starts as a single-block, full-history
Discovery-phase characterization, not a formal two-gate test.

## Construction

`scripts/gbpusd_footfall_evidence_gathering.py`. Week-over-week change in the UK-total footfall index,
correlated (`block_bootstrap_correlation`) against GBP/USD forward returns at 1/5/10-day horizons from each
observation's own publish date. Predicted sign: positive.

## Result — full sample looks genuinely promising

| Horizon | n | r | Sign | p |
|---|---|---|---|---|
| 1d | 109 | +0.1508 | correct | **0.0456** |
| 5d | 108 | +0.1799 | correct | **0.0184** |
| 10d | 107 | +0.1690 | correct | 0.0684 |

**Two of three horizons clear conventional significance on the full sample** — a genuinely different shape
from most Discovery-phase screens in this program, which typically showed correct-signed-but-insufficient
results.

## A self-imposed robustness check: a chronological half-split — the same instability pattern already seen throughout this program

Lacking enough history for a real dev/validation split, the 111 usable observations were split chronologically
in half (first: 2024-07 to 2025-07, n=55; second: 2025-08 to 2026-08, n=56) as a crude, honestly-labeled
stability check, run immediately after seeing the encouraging full-sample result specifically to test it, not
to search for a better number.

| Horizon | First half (2024-07..2025-07) | Second half (2025-08..2026-08) |
|---|---|---|
| 1d | r=+0.116, p=0.347 | r=+0.210, **p=0.0040** |
| 5d | r=+0.166, p=0.172 | r=+0.204, **p=0.0064** |
| 10d | r=+0.317, **p=0.0060** | r=-0.084, p=0.504 (**wrong-signed**) |

**No single horizon is significant in both halves.** The 10-day horizon, the strongest performer in the first
half, actually **reverses sign** in the second. The 1-day and 5-day horizons, weak in the first half, become
the significant ones in the second. **This is the identical instability shape already documented repeatedly
this session** (the EUR/USD relative-strength Hypothesis OO formal test, and the 5-country accumulation
signal's own joint-horizon test) — a result that looks strong pooled across the full sample but does not hold
the same shape when split into genuine sub-periods.

## Honest interpretation

**The full-sample result is real but should not be read as a validated finding** — the half-split, though
itself too short to be a rigorous validation block, is directly informative: it shows the same
horizon-instability pattern this program has now seen from multiple, structurally different candidates. This
is not proof the footfall signal is spurious — a genuine effect could still be present and simply
under-powered to characterize precisely with only ~55 observations per half — but it is a specific, disclosed
reason for caution consistent with everything else learned this session, not a new, cleaner exception to it.

## Next steps

- Not escalated, not chased with a different construction in this session (Part II §15).
- **The real prerequisite for a genuine answer is more time** — this series will keep accumulating weekly
  observations, and a proper dev/validation split becomes possible once enough history exists (plausibly
  another 1-2 years). This is a disclosed "not yet enough data," a genuinely different closing reason than
  the statistical rejections seen elsewhere in this program.
- If GBP/USD's own price data or the ONS footfall series' own history materially extend, revisiting this
  specific candidate is the natural next step — not a new construction, just more time passing.
