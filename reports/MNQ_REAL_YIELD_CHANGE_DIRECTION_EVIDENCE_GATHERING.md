# MNQ — Real Yield (DFII10) Day-Over-Day Change → Forward Direction

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.87)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_real_yield_change_direction_evidence_gathering.py`

## 1. Motivation

A genuinely fresh, fundamentally-grounded conditioning variable never tested as a direct MNQ predictor in this program: the day-over-day change in the 10-year TIPS-implied real yield (FRED DFII10) — already-owned data, distinct from every options/volatility-surface series already tested (GEX, DIX, VIX9D, VIX-futures positioning) and from the credit-spread series used only for the archived FX/gold program.

## 2. Mechanism (named loser, Part II §II.6)

The widely-discussed "real yields vs. growth stocks" discount-rate account: a rising real yield mechanically raises the discount rate applied to long-duration growth companies' own future cash flows (the Nasdaq-100/MNQ is long-duration-growth-heavy relative to the broad market), pressuring valuations; falling real yields ease that pressure — widely cited as a driver of 2022's own equity selloff specifically. A contrarian/already-priced-in account (yield changes are efficiently incorporated before MNQ can react) is tested with equal seriousness — per the staleness gate (Part II §II.7), this is exactly the kind of widely-discussed relationship likely already arbitraged into prices.

## 3. Construction

Daily frequency. DFII10's own day-over-day change (1-business-day-lagged to avoid same-day lookahead) as the predictor; MNQ's own forward 1/3/5-trading-day RTH close-to-close return, signed onto the yield change's own direction (negative result = confirms the discount-rate account). Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results

| Block | Horizon | n | mean | p |
|---|---|---|---|---|
| Dev | 1d | 710 | −0.001361 | **0.0067** |
| Dev | 3d | 710 | −0.001415 | 0.0840 |
| Dev | 5d | 710 | −0.001442 | 0.2067 |
| Val | 1d | 708 | −0.000524 | 0.2000 |
| Val | 3d | 707 | −0.001057 | 0.1347 |
| Val | 5d | 706 | −0.001100 | 0.2107 |

## 5. Interpretation

**A genuine, sign-consistent near-miss.** All 6 cells (3 horizons × 2 blocks) lean the same direction — confirming the discount-rate account — with no sign flip anywhere, a materially cleaner directional consistency than most conditioning attempts in this program. Development's own 1-day horizon clears significance (p=0.0067); validation's own cells stay correctly signed at every horizon but do not individually clear significance, with the 3d/5d point estimates comparable in magnitude to development's own (though the 1-day cell is weaker in validation).

**Classified MARGINAL** — a real, directionally-consistent relationship that does not clear the two-gate standard at every horizon, but is notably cleaner (zero sign flips across 6 cells) than the typical "real dev effect, validation fades or flips" pattern this program has repeatedly documented. Not escalated to year-by-year replication this session (reserved for gate-passing candidates per established practice).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
