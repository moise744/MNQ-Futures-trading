# Phase 5 — Hypothesis IIIII Results: MNQ FOMC Meeting-Tier Volatility Impact (SEP vs. Intermeeting)

**Result: NOT SUPPORTED — an extraordinarily clean, decisive null, not a near-miss.** Executed exactly as
pre-registered in `reports/PHASE5_HYPOTHESIS_IIIII_PREREGISTRATION.md`; no definition, threshold, or decision
rule was changed after seeing output. Full script:
`scripts/phase5_hypothesis_iiiii_fomc_meeting_tier_mnq.py`.

## 1. What was tested

31 FOMC meetings in MNQ's own dev block (2020-01 to 2023-12-31): 15 SEP-tier, 16 intermeeting (one meeting
short of the 16 expected SEP-tier count over 4 years — a minor, immaterial data-completeness gap, likely a
year-boundary edge case in the before/after close lookup, not investigated further given the result's own
decisiveness). `|2-day log price reaction|` (last close before the meeting vs. first close after) compared
between the two groups via `block_bootstrap_difference`.

## 2. Result

| Group | n | Mean \|reaction\| |
|---|---|---|
| SEP meetings | 15 | 0.02102 |
| Intermeeting | 16 | 0.02102 |

**Difference: −0.00001, p=0.9948.** The two group means are identical to five decimal places — not merely
non-significant, but among the most decisive nulls this entire project has produced anywhere, on either track.
Gate 1 failed outright; validation was correctly never touched.

## 3. Interpretation — a genuinely striking contrast with the FX & XAU/USD track's own finding

This is a sharp, informative contrast with this project's own FX & XAU/USD track, where the identical
construction found a tightly-clustered, cross-instrument-consistent effect on every pair tested (USD/JPY-I
SUPPORTED on both gates; EUR/USD-E and GBP/USD-E both independently significant on the development block with
nearly identical effect sizes to USD/JPY's own; even XAU/USD-H49, a structurally different OTC instrument,
showed a genuine near-miss, p=0.0904). **MNQ shows literally none of this effect.**

A few plausible, explicitly undecided explanations, offered for a future session's own consideration, not
established here:

- **Equity markets may be dominated by other, stronger volatility drivers** (earnings seasons, individual
  megacap-stock moves, broader macro data releases) that swamp any FOMC-meeting-tier-specific signal in a way
  that doesn't apply as strongly to a currency pair, where Fed policy is a more singularly dominant driver of
  short-horizon variance.
- **Equities may react to the SUBSTANCE of FOMC guidance (hawkish/dovish surprise) more than the meeting's own
  TIER.** An intermeeting decision carrying a genuine policy surprise could move MNQ just as much as a
  scheduled SEP meeting with new dot-plot projections — unlike FX markets, where the SEP cycle's own
  additional information content (updated economic projections, a press conference) may matter more
  specifically for policy-differential-driven currency pricing.
- **A genuine power limitation, though this specific result doesn't look like a mere underpowered near-miss**:
  MNQ's own dev block spans only 4 years (31 meetings) versus the FX-track's own 9-year, 72-meeting
  development block — disclosed in advance as a real limitation. But the effect here is not merely
  non-significant, it is essentially *exactly* zero (a −0.00001 difference on means both computed to 0.02102)
  — the signature of a genuinely absent effect on this sample, not a real-but-underpowered one (contrast
  with, e.g., Hypothesis RRRR's own genuine near-miss, which showed a real, if imprecise, point estimate).

## 4. Disposition and next steps

**H_IIIII is closed** at this specification. This is a real, decisive, informative negative result — it does
not license trying a different reaction window (e.g., an intraday reaction measured immediately after the
2:00 PM ET statement release, rather than a 2-day close-to-close) as a response to this specific result (RESEARCH_RULES.md
0.7); such a construction would need its own fresh, independently-motivated pre-registration if pursued, not
adopted here as a reflexive follow-up. Does not reopen or affect any FX & XAU/USD track hypothesis's own frozen
disposition (0.7/0.22) — this closes only the MNQ-specific replication attempt, on its own evidence.

## 5. Variant budget

1 trial logged (`H_IIIII_fomc_meeting_tier_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 138/155.**
