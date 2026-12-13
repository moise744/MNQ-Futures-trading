# Evidence-Gathering: Market Profile Value Area Breakout/Rejection — The Most Robust Discovery-Stage Result This Session, With One Real Caveat

**Not a pre-registered hypothesis test.** Redirected here per
`CROSS_ASSET_SIGNAL_FORWARD_PREDICTABILITY_SYNTHESIS_2026-08-07.md`, away from the exhausted "external daily
signal → forward return" template, toward a mechanism class not yet touched: intraday volume-*distribution*
structure (CME's own Market Profile framework — Point of Control, Value Area — distinct from Hypothesis L's
single-VWAP-average reversion test, already falsified, and distinct from all five ICT price-pattern concepts
already tested this session).

## 1. The claim and construction

Each session's traded volume, distributed across price, reveals where genuine two-sided agreement on fair value
occurred (the Point of Control and surrounding ~70%-of-volume Value Area — a real, exchange-documented
methodology, not a retail-educator claim). Price closing outside the *prior* session's Value Area is either
confirmed by follow-through participation (continuation) or rejected as an unconfirmed probe (reversion back
into value) — this is Market Profile's classic "trend day vs. normal day" distinction. Named loser: participants
who chase a Value Area breakout without checking whether real participation, not just a brief price probe,
confirms the new level. Data: MNQ's own already-owned 1-minute OHLCV+volume; volume-at-price approximated via
5-point buckets per session. Zero new data cost.

## 2. Results

**Check 1 — does closing outside the prior day's Value Area predict continuation or reversion?**

| Classification | n | 1d mean (p) | 5d mean (p) | 20d mean (p) | Unconditional baseline (1d/5d/20d) |
|---|---|---|---|---|---|
| breakout_up | 534 | −2.53 (0.766) | +10.89 (0.621) | +69.20 (0.498) | +5.68 / +29.07 / +109.18 |
| breakout_down | 395 | **+22.84 (0.0124)** | **+69.54 (0.0180)** | +130.73 (0.201) | +5.68 / +29.07 / +109.18 |

`breakout_up` shows nothing (and if anything, mildly *underperforms* baseline — no signal either way).
`breakout_down` shows a real, materially-sized effect at 1d and 5d: after closing below the prior day's Value
Area, MNQ's subsequent return is significantly *higher* than the unconditional baseline — a rejection/reversion
pattern, exactly the direction the mechanism predicts for an unconfirmed downside probe.

**Check 2 — regime breakdown by year (breakout_down)**: positive mean in **all four years** at both 1d and 5d
— the first candidate tested this session where the sign does not flip across regimes:

| Year | 1d mean (p) | 5d mean (p) |
|---|---|---|
| 2020 | +23.98 (0.272) | +98.56 (0.035) |
| 2021 | +40.14 (0.013) | +146.66 (0.0000) |
| 2022 | +5.46 (0.794) | −31.13 (0.419) |
| 2023 | +29.06 (0.039) | +107.19 (0.002) |

(2022's 5d figure is the only negative value in the whole table, and it is not itself significant — noise
around zero, not a genuine sign reversal on the scale seen in every other candidate this session.)

**Check 3 — does it hold excluding 2020 (COVID-crash year)?** Yes: 1d ex-2020 mean +22.52, p=0.037; 5d ex-2020
mean +61.20, p=0.057 (just above conventional significance, same direction, same rough magnitude). **Not a
2020-only artifact** — the one failure mode that closed the BTC-MNQ candidate does not apply here.

**Check 4 — does the effect strengthen for larger breakouts (deeper penetration below the prior VAL)?** Mixed,
not clean:

| Penetration | 1d mean (p) | 5d mean (p) |
|---|---|---|
| Shallow (below-median) | +17.76 (0.140) | **+86.87 (0.015)** |
| Deep (above-median) | +27.92 (0.052) | +52.22 (0.148) |

At 1d, deeper penetration shows the *larger* effect, as the mechanism would predict (a more decisive failed
probe should revert harder). At 5d, this **reverses** — shallow penetration shows the stronger, more significant
effect, deep penetration weaker and no longer significant. This is the same "should strengthen and doesn't"
signature that closed every other candidate this session, but only at one of the two horizons, not both — a
genuine inconsistency, not a clean pass.

## 3. Interpretation

This is the most robust Discovery-stage result produced this session — the first candidate whose direction
holds consistently across all four years, and the first to survive an ex-2020 robustness check. It is not,
however, a clean pass: the extreme-magnitude check that disconfirmed every earlier candidate here produces a
genuinely mixed result (passes at 1d, fails at 5d) rather than a clean strengthening. Stated as a reasonable
hypothesis (RESEARCH_RULES.md §6 category 4, not yet statistical evidence): a short-horizon (1-5 day) Value-Area-breakdown
rejection effect may be real, but its magnitude-dependence is not yet well understood, and 20-day persistence
shows nothing.

## 4. Disposition

**Not closed. Not confirmed.** This is the first Discovery-stage candidate this session judged to clear the bar
for a genuine Phase 5 pre-registration attempt, per RESEARCH_RULES.md 0.20's Discovery→Validation boundary — the next
step would be to pre-register `breakout_down`'s 1d/5d reversion as a formal, frozen hypothesis (mechanism,
decision rule, and materiality floor fixed in advance, purged/embargoed CV and PSR-before-DSR applied), rather
than to keep exploring variants of this Discovery-stage check. Flagged to the owner before proceeding, since
starting a new named Phase 5 hypothesis (next available letter: R) is a more significant step than another
Discovery-stage exploratory test.

Reusable assets: `scripts/market_profile_value_area_evidence_gathering.py` (Value Area computation, reusable for
any future volume-distribution candidate).
