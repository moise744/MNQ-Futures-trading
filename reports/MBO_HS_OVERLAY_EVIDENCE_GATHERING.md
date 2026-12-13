# MBO Microstructure Track — H_S Overlay Experiment, Part 1: Trade-Tape Order Flow

**Status: Q1 BLOCKED (construction mismatch, too few qualifying events). Q2 REJECTED for the "next-session flow is legible in the helpful direction" account — actively contradicted, not merely unsupported.** The genuinely informative result: next-session order flow points toward H_S's own eventual multi-day outcome only 2 of 16 times (12.5%), significantly *below* the 50% chance rate (binomial p=0.0042, combined). A scalper reading the very next session's own aggressor flow would be predicting *against* the eventual outcome more often than not. H_S's own entry signal, ATR stop, trailing-stop, and time-exit mechanics are entirely unmodified — this is overlay research only.

Scripts: `scripts/mbo_hs_overlay_evidence_gathering.py`. Outputs: `reports/_mbo_cache/hs_overlay_signals.csv`, `hs_profile_2020/2026.parquet`, `hs_eff_2020/2026.parquet`.

## 1. What this tests

Owner directive (2026-09-24): does MBO information distinguish H_S value-area-breakdown days that are more likely genuine continuation from ones more likely temporary weakness/reversion — and, directly, can MBO order flow reveal H_S's own eventual outcome early enough to convert the 5-day hold into an intraday or scalp trade? H_S's own signal and execution mechanics (`engine/live_hs_hybrid.py`) are reused verbatim throughout; nothing here feeds back into them.

**Q1 (discrimination)**: does the breakdown day's own RTH aggressor-signed flow, classified as CONFIRMED (net selling AND price fell) vs. ABSORBED (net selling but price held/rose), predict the eventual multi-day outcome?

**Q2 (intraday/scalp legibility, the direct answer to "can we scalp this")**: does the very next RTH session's own net order flow — full session, and first-2-hours-only — already point in the eventual trade's own winning direction?

## 2. Construction

**Signal population**: H_S's own raw, MIN_GAP=5-spaced signals, both years MBO covers. 2020 uses the existing OHLCV-1m corpus directly (reproduces the already-published n=13 raw-signal count exactly — a real consistency check, not assumed). 2026 has no OHLCV coverage, so daily bars (and therefore VAL) were rebuilt from the MBO trade tape itself (full continuous Globex session, not RTH-restricted — confirmed empirically that H_S's own daily profile uses the full ~23-hour session, not RTH-only) — 129 files, ~145,000 minute bars, yielding **4 raw signals** in Jan–May 2026 (2026-04-28, 05-12, 05-19, 05-27; the last has insufficient forward data for a 5-day hold and drops out). **Total tradeable population: n=16** (13 from 2020, 3 from 2026) — every raw signal replayed through H_S's own unmodified entry/stop/trail/time-exit logic, unit size, to get the real ground-truth outcome for each.

**Order-flow features**, RTH-only (09:30–16:00 ET, the tradable/liquid window): `trig_signed_flow`/`trig_rth_return` on the breakdown day itself; `next1_signed_flow` (full next RTH session) and `next1_first2h_signed_flow` (09:30–11:30 only) on the immediately following session.

## 3. Full per-signal table

| period | entry_date | outcome_pts | trig_flow | trig_rth_ret | next1_flow | next1_first2h_flow | next1 right way? | first2h right way? |
|---|---|---|---|---|---|---|---|---|
| 2020 | 07-23 | +435.5 | +9957 | −270.5 | −2450 | −4828 | ✗ | ✗ |
| 2020 | 08-11 | +512.0 | +5434 | −158.5 | −8181 | −4800 | ✗ | ✗ |
| 2020 | 08-19 | +706.8 | +1210 | −73.8 | −10593 | −5514 | ✗ | ✗ |
| 2020 | 09-03 | −533.7 | +16517 | −450.8 | −1209 | +2020 | ✓ | ✗ |
| 2020 | 09-10 | −158.3 | +8061 | −361.3 | +1319 | +372 | ✗ | ✗ |
| 2020 | 09-17 | −142.3 | −4884 | +116.5 | +13960 | +9747 | ✗ | ✗ |
| 2020 | 10-02 | +470.0 | +6569 | −72.8 | −11332 | −5588 | ✗ | ✗ |
| 2020 | 10-14 | −267.8 | +6676 | −133.8 | +149 | +1552 | ✗ | ✗ |
| 2020 | 10-21 | −365.5 | +2733 | −17.3 | +4556 | +7096 | ✗ | ✗ |
| 2020 | 10-28 | +246.1 | +12383 | −263.5 | −6133 | −4680 | ✗ | ✗ |
| 2020 | 11-09 | +279.3 | +4002 | −365.8 | +7166 | +2402 | ✓ | ✓ |
| 2020 | 11-18 | +337.0 | +2604 | −67.0 | −6027 | −3409 | ✗ | ✗ |
| 2020 | 12-09 | +301.5 | +12561 | −276.0 | −4868 | −5934 | ✗ | ✗ |
| 2026 | 04-28 | +1029.0 | +3473 | +8.3 | −9207 | −8360 | ✗ | ✗ |
| 2026 | 05-12 | +65.4 | +5216 | −38.8 | −7533 | +782 | ✗ | ✓ |
| 2026 | 05-19 | +1201.5 | −6843 | +73.5 | −7395 | −8125 | ✗ | ✗ |

## 4. Q1 — BLOCKED, disclosed construction mismatch

`breakdown_confirmed` (net selling AND price fell, both within RTH) = **0 of 16**. `breakdown_absorbed` = 2 of 16. Too few for any test in either bucket.

**Why, disclosed plainly rather than left unexplained**: H_S's own signal is evaluated on the FULL continuous session's close (~23:59 ET), not the RTH close — confirmed directly (§2, `load_continuous_front_month` returns ~1380 bars/day). The order-flow features here were deliberately measured over RTH only, since that is the realistically tradable/liquid window for a retail participant — but that means the window measured (RTH) and the window that actually determines the breakdown condition (full session, which can extend well past 16:00 ET) are not the same window. Most of these 16 days show *net aggressive buying* during RTH (`trig_signed_flow` positive) even though the day ultimately closed below the prior VAL — the price action that actually produces the breakdown plausibly concentrates outside RTH hours. This is a genuine, disclosed limitation of this specific construction, not a hidden bug: Q1 as posed cannot be answered from RTH-only flow features. A future, correctly-scoped version would need full-session (not RTH-only) order-flow features to match H_S's own actual decision window — flagged as a candidate for a follow-up, not attempted here to avoid a same-session post-hoc rescue.

## 5. Q2 — the direct answer to "can this be scalped using next-session order flow"

Next-session flow sign matches the eventual outcome's own sign:

| population | n | matches | rate | binomial p (two-sided, H0: 0.5) |
|---|---|---|---|---|
| combined (full session) | 16 | 2 | 0.125 | **0.0042** |
| combined (first 2 hours only) | 16 | 2 | 0.125 | **0.0042** |
| 2020 only | 13 | 2 | 0.154 | 0.0225 |
| 2026 only | 3 | 0 | 0.000 | 0.25 (n too small alone) |

This is not "uninformative" — it is **significantly below chance**, in both periods available (2026's own 0/3, while not independently significant at that sample size, points the same direction as 2020's own 2/13, not against it). If a scalper had mechanically gone long/short the very next session in the direction of that session's own net aggressive flow, expecting it to anticipate H_S's own eventual direction, they would have been wrong roughly 7 times out of 8.

**Reasonable, disclosed interpretation, not tested further here (Part I §12 — no post-hoc rescue)**: this is consistent with an overreaction/whipsaw account — the session immediately following a value-area breakdown may see continued panic selling or momentum-chasing in the *initial* direction of the break, which is precisely the move H_S's own multi-day reversion mechanism eventually overturns. If real, this would mean the next session's own flow is not merely noise but *anti*-informative relative to H_S's own edge — an interesting, mechanistically coherent account for why three independent prior attempts at compressing H_S into a single tradable session (`reports/MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md`, and this session's own v22.418 four-hold-day null) all failed: the mechanism doesn't just need the extra days, the *early* session actively runs the wrong way before the real reversion sets in. This reading is offered as a reasonable hypothesis only (Part VI), not evidence — testing it properly (e.g. a frozen, pre-registered "fade next-session flow" rule) is explicitly future work, not built from this same data.

## 6. Classification

**Q1: BLOCKED** (RESEARCH_RULES.md §23) — cannot be reliably tested given the RTH/full-session window mismatch in this construction.

**Q2, "next-session flow is legible in the helpful direction": REJECTED** — evidence actively contradicts the mechanism (significantly below-chance match rate), not merely a failure to confirm it. The implied opposite ("next-session flow runs against the eventual outcome") is disclosed as a reasonable hypothesis for future, independently pre-registered work — not itself tested or claimed here.

**Direct answer to the standing question**: this specific angle — reading the next session's own order flow to shorten H_S's hold into an intraday/scalp trade — does not work, and the evidence suggests actively doing the opposite of what next-session flow "says" would have been closer to right, historically, on this small sample. This adds a genuine mechanistic layer to the already-established finding that H_S does not decompose into any single tradable session.

## 7. Limitations, disclosed

- n=16 total signals across both available periods — small by any standard; the Q2 binomial result, while conventionally significant, rests on a small, non-i.i.d.-across-regime sample (13 from one calendar year, 3 from a partial one). Not escalated beyond REJECTED-for-the-tested-account; not treated as proof of a tradable fade.
- 2026 contributes only 3 signals — not independently powered on its own, though directionally consistent with 2020.
- Q1's construction mismatch (RTH vs. full-session window) means the "confirmed vs. absorbed" discrimination question remains genuinely untested, not answered negatively — a different, correctly-scoped construction would be needed to actually test it.
- No trade-level cost/MAE-MFE work performed here — moot given Q1 is blocked and Q2's own finding argues against, not for, an intraday conversion via this specific mechanism.
