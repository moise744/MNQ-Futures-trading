# XAU/USD London Lunch-Lull Breakout — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.150)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU-OHLC ledger unaffected (1/60 used).

## 1. Motivation

A genuinely fresh, independently-motivated time-of-day construction for XAU/USD, continuing the search for a fourth independent directional edge per the owner's own explicit instruction ("yes, continue. Keep searching for the fourth independent directional edge"). Mirrors MNQ's own midday-lull breakout (v22.125-126, MARGINAL, failed cost-net) but built entirely fresh on XAU/USD, per Part I §2/§22's cross-asset-independence requirement — no result assumed to transfer.

**Mechanism, named loser (Part II §II.6):** the London lunch lull (12:00-13:00 London local time) is a thin, low-conviction window within an otherwise high-participation session. A breakout of its own range once London's own afternoon desks return could reflect either genuine, informed resolution (CONTINUATION) or a low-conviction move corrected once real liquidity returns (REVERSAL) — both tested equally.

## 2. A real, disclosed construction bug caught before any result was trusted

The first attempt filtered bars by the categorical `session == "london"` label before computing the afternoon breakout window, producing **zero breakout events**. Root cause: `session_label()`'s own documented convention assigns London/NY overlap hours to the LATER session (NY), silently excluding every bar from ~13:00 London local time onward — precisely the afternoon window this screen needs. Fixed by rewriting `find_breakouts()` to define both the lull window and the afternoon breakout window purely by **London local clock time** (via `to_session_time`) on the full corpus, restricted to a 06:00-20:00 London-local sanity window, never filtering by the `session` categorical tag. `scripts/xauusd_london_lunch_lull_breakout_evidence_gathering.py`.

## 3. Pooled result

| Block | Horizon | n | mean | p | Lean |
|---|---|---|---|---|---|
| Dev (2020-2022) | 5m | 1,213 | −0.000021 | 0.4547 | reversal (ns) |
| Dev | 10m | 1,213 | +0.000017 | 0.6440 | continuation (ns) |
| Dev | 15m | 1,213 | +0.000025 | 0.5647 | continuation (ns) |
| Dev | 30m | 1,213 | +0.000043 | 0.4680 | continuation (ns) |
| Validation (2023-2025) | 5m | 1,225 | −0.000063 | **0.0153** | **reversal (SIGNIFICANT)** |
| Validation | 10m | 1,225 | −0.000040 | 0.2453 | reversal (ns) |
| Validation | 15m | 1,225 | −0.000019 | 0.5413 | reversal (ns) |
| Validation | 30m | 1,225 | −0.000032 | 0.5520 | reversal (ns) |

At the 5-minute horizon specifically, dev and validation agree in sign (both reversal-leaning) with dev not significant and validation significant — the exact dev-insignificant/validation-significant same-sign asymmetry Part I §10 flags as suspicious, requiring an immediate year-by-year check before any conclusion is drawn.

## 4. Year-by-year replication (5-minute horizon)

`scripts/xauusd_london_lunch_lull_breakout_replication_by_year.py`.

| Year | n | mean | p | Lean |
|---|---|---|---|---|
| 2020 | 400 | −0.000060 | 0.2010 | reversal (ns) |
| 2021 | 404 | +0.000057 | 0.2900 | continuation (ns) |
| 2022 | 409 | −0.000059 | 0.2780 | reversal (ns) |
| 2023 | 421 | +0.000015 | 0.7910 | continuation (ns) |
| 2024 | 413 | −0.000130 | **0.0210** | **reversal (SIGNIFICANT)** |
| 2025 | 392 | −0.000075 | 0.0600 | reversal (ns, near-miss) |

Only 4 of 6 years lean reversal (2021 and 2023 lean the opposite way, continuation); only 1 of 6 years — 2024 — is individually significant. The pooled validation-block (2023-2025) significance traces substantially to 2024 alone: 2023 actually leans the opposite direction (continuation), and 2025 is a near-miss but does not itself clear significance. This is precisely the "pooled significance concentrates in one year" pattern this program has calibrated against (v19.30's own placebo diagnostic: roughly a 26.5% chance of at least one nominally-significant year purely by chance across six independent yearly tests at α=0.05) — not strong freestanding evidence of a genuine effect.

## 5. Classification

**NULL.** The pooled validation-block significance at 5m does not survive year-by-year scrutiny — it concentrates in a single year (2024) with an outright contradicting year (2023) within the same block, and the majority-lean (4/6 years reversal) is not itself distinguishable from chance concentration. No horizon beyond 5m shows any signal in either block. The London lunch-lull breakout shows no detectable, replicated directional tendency on XAU/USD.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
