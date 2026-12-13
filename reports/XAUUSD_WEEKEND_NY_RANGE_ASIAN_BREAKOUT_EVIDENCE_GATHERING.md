# XAU/USD Weekend NY-Range/Asian-Breakout Fade — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.245)
**Status:** Track B (owner-directed 2026-09-08/09, "continue and never stop until we found things" standing instruction). Budget-free Discovery-phase screen, no variant budget consumed. **Statistical existence MARGINAL (the strongest, most sign-consistent Track B lead found this cycle) — but tradability REJECTED, decisively, net of the corpus's own real spread (§5-6).**

## 1. Motivation

A genuinely fresh extension of `XAUUSD_ARLB1`'s own already-validated mechanism (Asian-range/London-breakout fade, "Judas swing") to the single LARGEST inter-session liquidity gap of the entire trading week: the weekend (Friday's own NY-session close through Monday's own Asian/Tokyo-session open) — never tested. Distinct from every prior session-pair generalization already tested (NY-range→Asian breakout, v22.70, NULL; London-range→NY breakout, NULL — both used adjacent WEEKDAY sessions) and from the already-tested weekend gap-fill family (MNQ v22.43/46, a POINT-to-point gap, not a RANGE break) and Friday close-unwind (v22.71/111, the week's own cumulative trend, not a level break).

**Mechanism, named loser, both tested equally**, the same account already validated for `XAUUSD_ARLB1`: FADE (Monday's own thinner Asian session sweeps stops resting just beyond Friday's own NY range before larger participants take the other side once London/NY reopen properly) vs. CONTINUATION (a genuine information-driven weekend move that the market continues pricing in). Explicitly NOT assumed to replicate `XAUUSD_ARLB1`'s own fade direction merely because the underlying idea is structurally similar.

## 2. Construction

`scripts/xauusd_weekend_ny_range_asian_breakout_evidence_gathering.py`. Reuses the `find_breakouts`-style logic from `XAUUSD_ARLB1` verbatim, only the reference/breakout session pair changes — reference = the immediately preceding Friday's own `new_york`-labeled session high/low; breakout = the first `tokyo`-labeled bar (Monday's own Asian session) whose own close breaks that range. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result — a genuine same-sign near-miss at the 60-minute horizon in both blocks

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 15m | 95 | −0.000054 | 0.6560 (fade, ns) |
| Development | 30m | 95 | −0.000039 | 0.0560 (fade, near-miss) |
| Development | 60m | 95 | −0.000111 | 0.0620 (fade, near-miss) |
| Validation | 15m | 86 | +0.000016 | 0.4260 (continuation, ns) |
| Validation | 30m | 86 | +0.000016 | 0.4260 (continuation, ns) |
| Validation | 60m | 86 | −0.000070 | 0.0520 (fade, near-miss) |

At the 60-minute horizon (matching `XAUUSD_ARLB1`'s own registered horizon), **both blocks independently lean FADE and both are near-misses** (p=0.062, p=0.052) — the closest-matched pair of near-misses found anywhere in this Track B cycle. The shorter horizons are less consistent (validation's own 15m/30m lean the opposite way, weakly).

## 4. Year-by-year replication — a deliberate exception, justified by the closeness of both blocks

Per this program's own established precedent for checking a close near-miss before drawing conclusions (v19.21, v22.49/50, v22.121), a year-by-year check was run at the 60-minute horizon:

| Year | n | mean | p |
|---|---|---|---|
| 2020 | 35 | −0.000201 | 0.2953 (fade) |
| 2021 | 25 | −0.000053 | 0.8733 (fade) |
| 2022 | 34 | −0.000048 | 0.4220 (fade) |
| 2023 | 20 | −0.000114 | 0.1293 (fade) |
| 2024 | 25 | −0.000108 | **0.0027 (SIGNIFICANT, fade)** |
| 2025 | 41 | −0.000025 | 0.9053 (fade) |

**6 of 6 individual years lean fade — zero dissent, no sign instability anywhere** — the same full sign-consistency shape found on this program's own best-corroborated candidates. Only 2024 individually clears significance (a real power limitation given ~25-40 events/year, not a sign-instability problem).

## 5. Trade-level MAE/MFE and realistic-cost check — a decisive, sobering result

`scripts/xauusd_weekend_ny_range_asian_breakout_mae_mfe.py`. Real-price-unit MAE/MFE at the fade entry, 60-minute horizon, net of the corpus's own real bid/ask spread (identical convention to `XAUUSD_ARLB1`'s own v22.67-69 diligence).

| Block | n | MFE/MAE ratio | Win rate | Mean net (gross) | Mean entry spread | NET-OF-COST mean | p | NET-OF-COST win rate |
|---|---|---|---|---|---|---|---|---|
| Development | 95 | 1.292 | 55.8% | +0.1850 | 0.8135 | **−0.6286** | **0.0000 (SIGNIFICANT NEGATIVE)** | 26.3% |
| Validation | 86 | 1.146 | 61.6% | +0.1649 | 1.0578 | **−0.8929** | **0.0000 (SIGNIFICANT NEGATIVE)** | 26.7% |

**The gross trade-level shape is genuinely favorable** — MFE/MAE ratios above parity in both blocks (1.29, 1.15), win rates 56-62% — comparable to or better than `XAUUSD_ARLB1`'s own gross record at an early diligence stage. **But the realistic-cost picture is decisive and unfavorable**: the mean entry-bar spread (0.81-1.06 price units) is roughly 4-6× LARGER than the gross mean edge itself (0.165-0.185 price units), driving the net-of-cost mean SIGNIFICANTLY NEGATIVE in both blocks (p=0.0000, not merely non-significant) — a genuine, decisive rejection, not a power limitation.

**Mechanistic explanation, disclosed as a reasonable hypothesis**: the Monday Asian-session reopen (immediately following the weekly close) is a well-documented low-liquidity window with structurally wider spreads than an ordinary intraday session — the very thinness that plausibly enables the stop-sweep mechanism this candidate targets is the same thinness that inflates the cost of entering at exactly that moment. This is the same structurally endogenous-cost pattern already identified for the spread-spike-direction screen (v22.156) — the event's own definition is mechanically tied to an elevated-cost moment, so no execution-timing improvement can close this gap (already demonstrated not to work for a structurally similar case, v22.196-197).

## 6. Classification

**Statistical existence (Questions A/B): MARGINAL** — a genuine same-sign near-miss in both pooled blocks at the same horizon (p=0.062, p=0.052), corroborated by a clean 6/6-year replication with zero dissent, and a favorable gross trade-level MAE/MFE shape. This remains the most sign-consistent Track B lead found this cycle on the statistical-existence question alone.

**Tradability (Question C): REJECTED, decisively.** Net of the corpus's own real spread, both blocks are significantly NEGATIVE (p=0.0000) — the structurally wide Monday-reopen spread consumes several times the gross edge. This is not a power limitation and not expected to be resolved by more data, a different horizon, or better execution timing (the cost is endogenous to the mechanism's own entry window).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used).
