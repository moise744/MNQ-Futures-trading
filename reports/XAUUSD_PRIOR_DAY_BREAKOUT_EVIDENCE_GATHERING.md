# XAU/USD — Prior-Day Level Breakout: Continuation or Fade?

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.53)
**Status:** Discovery-phase screen, this track's own eighth screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used).
**Scripts:** `scripts/xauusd_prior_day_breakout_evidence_gathering.py`, `scripts/xauusd_prior_day_breakout_replication_by_year.py`

## 1. Motivation

The complementary construction to v22.53's own liquidity-sweep-failure-reclaim screen (an intrabar wick that fails and reclaims): this tests a genuine breakout — the first *close* beyond the prior NY-session day's own high/low — asking whether that continues rather than fades. Mirrors MNQ's own Phase A screen 5 (prior-day breakout, v19.5, NULL at low power) structurally, built fresh for XAU/USD.

## 2. Mechanism and named loser (Part II §II.6)

A genuine close beyond a widely-watched level may reflect a real shift in supply/demand balance — late-arriving breakout participants extend the move as resting orders get consumed. Alternatively, a break driven by a single session's own limited liquidity could just as easily be a temporary imbalance that reverts. Both tested with equal seriousness.

## 3. Construction

"Prior day" = the immediately preceding NY-session trading day. Break = the first bar per day whose own close is beyond the prior day's own high/low. Forward return signed onto break direction. Standard dev 2020-2022 / validation 2023-2025 split.

## 4. Results (initial two-block test)

| Block | n | 5m | 10m | 15m |
|---|---|---|---|---|
| Dev | 802 (426 up/376 down) | −0.000012 (0.71) | +0.000028 (0.59) | +0.000095 (0.10) |
| Val | 815 (463 up/352 down) | +0.000067 (**0.039**) | +0.000111 (**0.015**) | +0.000088 (0.18) |

**Development shows no real effect** (mixed sign, nothing significant). **Validation clears significance at 5m and 10m** — but this is precisely the dev-insignificant/validation-significant asymmetry Part I §10 flags as suspicious (the same shape that turned out to be single-year-driven in this program's own MNQ day-of-week Monday screen, v19.12, and the FX program's own EUR/USD Hypothesis OO). Per that section's own standing requirement, this was **not** reported as encouraging without a year-by-year check — that check was run immediately, before drawing any conclusion.

## 5. Year-by-year replication (mandatory, per Part I §10)

| Year | 5m ret (p) | 10m ret (p) |
|---|---|---|
| 2020 | −0.000006 (0.98) | −0.000005 (0.96) |
| 2021 | +0.000012 (0.98) | +0.000085 (0.27) |
| 2022 | −0.000040 (0.40) | +0.000003 (0.98) |
| **2023** | **+0.000139 (0.0000)** | **+0.000189 (0.015)** |
| 2024 | +0.000001 (0.67) | −0.000007 (0.46) |
| 2025 | +0.000060 (0.62) | +0.000151 (0.086) |

**4 of 6 years continuation-signed, only 1 (2023) individually significant at either horizon.** The pooled validation-block significance traces almost entirely to 2023 alone — 2020 leans the opposite way at both horizons, and 2024 flips to reversal at 10m. This is exactly the "pooled significance traces to one unusual year" pattern this program has repeatedly documented and explicitly calibrated against (the v19.30 placebo diagnostic found this shape is close to what pure multiple-testing chance alone produces when checking six yearly subsamples).

## 6. Interpretation

**Classified NULL.** Neither block shows a genuine, replicated effect: development never had one to begin with, and validation's apparent significance does not survive being checked year by year — it is substantially a 2023-specific artifact, not a durable relationship. This is a clean demonstration of the program's own split-sample discipline working exactly as designed: a naive reading of the validation block alone would have been genuinely misleading, and the mandatory replication check caught it before any encouraging conclusion was drawn.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).
