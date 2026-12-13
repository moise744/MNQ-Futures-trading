# XAU/USD Conviction Bar (Large Range + Close-Near-Extreme, Jointly) — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.266)
**Status:** Track B, refocused on genuinely fresh OHLC-native price-structure mechanisms per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **Statistical existence PROMISING/EXPLORATORY (the cleanest new directional lead found in this OHLC-refocused search) — but tradability REJECTED, decisively, net of the corpus's own real spread (§5-6).**

## 1. Motivation

The "conviction bar" construction just tested on MNQ (v22.259, MARGINAL: a real development-block effect that faded to zero in validation) applied fresh to XAU/USD — built and parameterized independently, no assumption of transfer (Part I §2/22). A bar with an unusually LARGE range (top-decile, causal) that ALSO closes very near its own extreme (within 15% of its own high or low) — a bar showing no immediate rejection at all.

**Mechanism, named loser, both tested equally**: CONTINUATION (a large-range bar closing at its own extreme reflects one-sided pressure that met no resistance whatsoever within the bar itself) vs. REVERSAL (an unusually large, un-rejected move is itself evidence of an overextension/climax that reverses once the immediate order-flow burst is absorbed).

## 2. Construction

`scripts/xauusd_conviction_bar_evidence_gathering.py`. NY-session-only, pure OHLC. Bar range causally z-scored (as a ratio) against a trailing 20-day distribution; top-decile range AND close within 15% of the bar's own high (bullish) or low (bearish) jointly define the event; forward return signed onto the bar's own direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Pooled result — a genuine, partial two-gate pass

| Block | Horizon | n | REVERSAL mean | p |
|---|---|---|---|---|
| Development | 5m | 24,340 | +0.000032 | **0.0000 (SIG)** |
| Development | 10m | 24,340 | +0.000038 | **0.0007 (SIG)** |
| Development | 15m | 24,340 | +0.000052 | **0.0007 (SIG)** |
| Validation | 5m | 25,070 | +0.000018 | **0.0107 (SIG)** |
| Validation | 10m | 25,070 | +0.000016 | 0.0880 (ns, same sign) |
| Validation | 15m | 25,070 | +0.000012 | 0.2833 (ns, same sign) |

Development is decisively significant for REVERSAL at all three horizons. Validation clears significance at the shortest horizon (5m) with the identical sign, and while 10m/15m do not individually clear significance, they stay correctly (reversal-)signed rather than flipping — a materially cleaner shape than the MNQ version of this construction (v22.259), where validation faded to essentially exactly zero at every horizon.

## 4. Year-by-year replication — a decisive strengthening: 6 of 6 years, zero sign dissent

`scripts/xauusd_conviction_bar_replication_by_year.py`, 5-minute horizon (the one horizon clearing significance in both pooled blocks):

| Year | n | mean | p |
|---|---|---|---|
| 2020 | 8,077 | +0.000058 | **0.0000 (SIG)** |
| 2021 | 8,107 | +0.000011 | 0.3700 (ns) |
| 2022 | 8,150 | +0.000028 | **0.0313 (SIG)** |
| 2023 | 8,300 | +0.000016 | 0.1527 (ns) |
| 2024 | 8,547 | +0.000015 | 0.2060 (ns) |
| 2025 | 8,276 | +0.000022 | 0.1067 (ns) |

**All 6 individual years lean REVERSAL — zero sign dissent anywhere** — on very large, well-powered per-year samples (n≈8,000-8,500/year). Only 2 of 6 years individually clear significance, a genuine power characteristic (not instability) given the effect's own small per-bar magnitude, not a sign-consistency problem.

## 5. Realistic-cost check — decisively rejected, the same endogenous-cost pattern already seen twice in this program

`scripts/xauusd_conviction_bar_cost_check.py`, net of the corpus's own real bid/ask spread (matching `XAUUSD_ARLB1`'s own established cost-realism convention), 5-minute horizon, REVERSAL direction:

| Block | n | Gross mean (price units) | Gross p | Mean entry spread | Net-of-cost mean | Net-of-cost p | Net-of-cost win rate |
|---|---|---|---|---|---|---|---|
| Development | 24,340 | +0.05476 | 0.0000 (SIG) | 0.40449 | **−0.34973** | **0.0000 (SIGNIFICANT NEGATIVE)** | 42.9% |
| Validation | 25,070 | +0.04833 | 0.0147 (SIG) | 0.45273 | **−0.40440** | **0.0000 (SIGNIFICANT NEGATIVE)** | 42.9% |

The gross effect is real and statistically decisive in both blocks — but the mean entry-bar spread (0.40-0.45 price units) is roughly 8-9× LARGER than the gross edge (0.048-0.055), driving the net-of-cost mean significantly NEGATIVE in both blocks (p=0.0000, not merely non-significant). **This is the same structurally endogenous-cost pattern already identified for the spread-spike-direction screen (v22.156) and the weekend Judas-swing candidate (v22.246-247)**: a bar large enough to qualify as a "conviction bar" (top-decile range) very plausibly occurs during exactly the kind of fast-moving, volatile conditions where the real spread widens too — the event's own definition is mechanically tied to an elevated-cost moment, so no execution-timing improvement is expected to close this gap (already demonstrated not to work for structurally similar cases, v22.196-197).

## 6. Classification

**Statistical existence (Questions A/B): PROMISING/EXPLORATORY** — a genuine, partial two-gate pass (development significant at all 3 horizons; validation significant at 5m, same sign throughout) corroborated by full 6/6-year sign consistency with no dissent, a materially stronger and cleaner evidentiary record than the MNQ version of the identical construction (v22.259, MARGINAL — validation there faded to exactly zero).

**Tradability (Question C): REJECTED, decisively.** Net of the corpus's own real spread, both blocks are significantly NEGATIVE (p=0.0000) — an endogenous-cost problem, not a power limitation, and not expected to be resolved by more data or better execution timing.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
