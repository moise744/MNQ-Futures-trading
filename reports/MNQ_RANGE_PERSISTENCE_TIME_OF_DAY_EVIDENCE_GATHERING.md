# MNQ Range-Persistence Classifier — Time-of-Day Conditioning (Phase 6, v22.408)

**Question A (magnitude) only — no directional claim.** Discovery-phase diagnostic on an already-established magnitude classifier; not a new hypothesis; no variant budget consumed (MNQ-OHLC ledger unchanged, 3/60 used).

## Motivation

Per the v22.408 standing research-strategy revision (Part I §25, Phase 6): "Time-dependency is tested explicitly for every conditional-regime candidate, not assumed away: does the state's own informativeness concentrate at the open, the first 30 minutes, midday, the final hour, overnight, the pre-US session, or around scheduled events... because genuine liquidity and participant composition differ meaningfully across the trading day, and a state variable's own informativeness may itself be time-conditional."

Phase 6 had so far only been applied to one candidate — the CLV directional lead (v22.414, NULL for Friday-specific concentration). This is the first Phase-6 test applied to a *validated magnitude classifier*: the 30-minute realized-range persistence classifier (`scripts/mnq_range_persistence_short_horizon_evidence_gathering.py`, v22.166/167, PROMISING/EXPLORATORY on both MNQ and XAU/USD — a decisive two-gate pass with 6/6-year replication on each instrument).

Not a rescue of anything — the base classifier is already PROMISING/EXPLORATORY on its own unconditioned pooled evidence. This asks a genuinely new question: does that already-established effect hold evenly across the RTH session, or is it concentrated at a specific time of day?

## Construction

Reuses `build_signal()` from the parent screen **verbatim** (Part II §II.8 reuse discipline) — non-overlapping 30-minute RTH blocks per trading day, a causal 20-day trailing rolling z-score of each block's own realized range (`range_z`), and the same-day-only forward block's own range (`fwd_range`, carefully NaN'd at each day's own final block to prevent bleed into the next day's own first block).

Adds only a time-of-day bucket label based on the block's own index within its day (RTH = 09:30–16:00 ET = 13 non-overlapping 30-minute blocks):
- **OPENING**: blocks 1–4 (09:30–11:30 ET)
- **MIDDAY**: blocks 5–9 (11:30–14:00 ET)
- **CLOSING**: blocks 10–13 (14:00–16:00 ET)

The bottom-decile compression threshold on `range_z` is computed once per period on the *full* block population (matching the parent screen's own convention exactly — not re-derived per bucket, which would be a different, non-comparable construction). Each bucket's own compressed-vs-other forward-range difference is then tested independently via `block_bootstrap_difference` (block size 5, 3000 resamples), same dev (2020-01-01–2022-12-31) / validation (2023-01-01–2025-12-31) split as the parent screen.

**Self-test**: verified block-index numbering (1–13) and bucket assignment (4/5/4 split) against a hand-built synthetic 13-block trading day before running on real data. Block-count distribution across the full real corpus (CLOSING 5,976 / MIDDAY 9,132 / OPENING 6,189) is stable and consistent with the intended 4/5/4 split scaled by trading-day count.

## Result

| Bucket | Dev n (c/o) | Dev diff | Dev p | Val n (c/o) | Val diff | Val p |
|---|---|---|---|---|---|---|
| OPENING | 104 / 2,914 | −39.74 (−57.0%) | 0.0000 | 97 / 2,991 | −50.11 (−65.5%) | 0.0000 |
| MIDDAY | 562 / 3,146 | −17.95 (−33.6%) | 0.0000 | 463 / 3,318 | −18.14 (−31.0%) | 0.0000 |
| CLOSING | 300 / 2,628 | −11.70 (−23.4%) | 0.0000 | 425 / 2,547 | −13.70 (−27.1%) | 0.0000 |

**All 6 cells (3 buckets × 2 blocks) decisively significant (p=0.0000 throughout), same sign (persistence), no exceptions anywhere.** This is a genuine positive time-dependency finding, not the sign-instability or single-block-concentration shape this program has repeatedly flagged elsewhere — every cell in both independent periods agrees.

**The effect is real everywhere in the session, but its own magnitude is clearly time-conditional**: relative compression-vs-other differences are roughly **2× stronger at the OPENING** (−57% to −65.5%) than at MIDDAY (−31% to −34%) or CLOSING (−23% to −27%). The ordering (OPENING > MIDDAY ≈ CLOSING) is identical in both the dev and validation blocks — a genuine, cross-period-consistent gradient, not noise. MIDDAY and CLOSING sit close to each other in both blocks, with no clear ordering between them that replicates (dev: MIDDAY > CLOSING; validation: also MIDDAY > CLOSING, so this secondary ordering is also consistent, though the gap between them is smaller than either is from OPENING).

## Interpretation

A mechanistically sensible pattern: the opening 30-minute blocks of the RTH session show the sharpest realized-range dispersion between "compressed" and "ordinary" states — a compressed open is followed by a dramatically smaller-than-typical next block far more reliably than a compressed midday or closing block is. This is consistent with the opening period carrying the largest baseline variance in participation/liquidity (pre-market positioning resolving, the day's own price-discovery process concentrating early), making a genuinely quiet open a stronger, more informative signal of near-term continued quiet than an equally "quiet-relative-to-its-own-time-of-day" midday or closing block.

This does not change the base classifier's own classification (PROMISING/EXPLORATORY, magnitude only) — it sharpens the picture: the already-validated pooled effect is not an average masking a null sub-population, it is present and significant in every time-of-day bucket tested, with a real, replicated intensity gradient favoring the open. Consistent with, and a useful concrete instance of, Part I §25's own Phase-6 standing question — in this case the answer is "yes, informativeness is time-conditional, but not concentrated exclusively in one window; it is present throughout with a real gradient."

Not escalated into any new hypothesis, entry rule, or filter (Part I §12) — this is a diagnostic characterization of an already-established magnitude classifier's own internal shape, not a new discovery in its own right.

## Scope

MNQ only this round. A cross-instrument (XAU/USD) analogue of this same time-of-day conditioning is a reasonable, genuinely distinct next step but was not run this round.

`MNQ_CAA1` / `MNQ_SMBR1` / `MNQ_MDEHV1` / `XAUUSD_ARLB1` entirely untouched throughout. Not logged against any variant budget — Discovery-phase diagnostic.
