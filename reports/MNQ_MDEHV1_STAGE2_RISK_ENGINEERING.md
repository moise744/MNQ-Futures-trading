# MNQ_MDEHV1 Stage 2 Risk Engineering — Catastrophic Stop, Position Sizing, Monthly Consistency

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.320+)
**Status:** Stage 2 risk-engineering work on `MNQ_MDEHV1` (multi-day extreme-move reversal, HIGH-volume-conditioned, 3-day hold; formally registered as MNQ-OHLC Trial #3, v22.165, PROMISING/EXPLORATORY). This is the "previously shelved multi-day extreme-move reversal risk-engineering problem" the owner named as the next research decision once the alternative-sampling track closed (v22.320). The registered entry/exit/direction/threshold are entirely FROZEN and unmodified throughout — no new hypothesis tested, no additional variant budget consumed (MNQ-OHLC ledger, 3/60 used).

## 1. The standing gap this work closes

Every prior touch of this candidate (v22.129, v22.131, v22.132, v22.153–154) flagged the same unresolved problem without ever resolving it at the FINAL, registered construction: a single-trade adverse-excursion distribution large enough (at the original 5-day hold: 1,340–2,734 points) that no ordinary stop cleanly worked, and no fresh MAE/catastrophic-stop/position-sizing work had been done specifically on the current 3-day-hold, HIGH-volume-conditioned population that `MNQ_MDEHV1` actually registers.

## 2. Baseline — the frozen construction, gross and net of the disclosed 1.5pt cost

| Block | n | net mean | p | win rate | worst | MAE p50/p75/p90/p95/max |
|---|---|---|---|---|---|---|
| Dev | 48 | +165.5pt | 0.0000 SIG | 64.6% | −656.2pt | 217.9 / 377.6 / 538.5 / 587.4 / **1108.2** pt |
| Validation | 52 | +97.9pt | 0.2107 ns | 59.6% | −774.8pt | 241.2 / 451.3 / 697.5 / 753.1 / **839.0** pt |

(Matches the already-established v22.133/134 figures exactly — same event population.)

## 3. Catastrophic-stop sweep, frozen from dev-block p95 MAE (587.4pt), applied unchanged to validation

| Multiple | Stop (pt) | Dev stopped | Dev net mean | Val stopped | Val net mean |
|---|---|---|---|---|---|
| 1.0x (= p95 itself) | 587.4 | 3/48 | +146.5pt | 8/52 | **+55.8pt (−43% vs baseline)** |
| 1.25x | 734.3 | 1/48 | +163.8pt | 4/52 | +90.2pt (−8%) |
| 1.5x | 881.2 | 1/48 | +160.7pt (worst **−882.7pt**, worse than baseline's −656.2pt) | 0/52 | +97.9pt (unaffected) |
| 1.75x | 1028.0 | 1/48 | +157.7pt | 0/52 | +97.9pt (unaffected) |
| 2.0x | 1174.9 | 0/48 | +165.5pt (unaffected) | 0/52 | +97.9pt (unaffected) |
| 3.0x / 4.0x | 1762.3 / 2349.8 | 0/48 | unaffected | 0/52 | unaffected |

**No catastrophic-stop multiple provides meaningful protection without cost, and none is genuinely "free" the way `MNQ_CAA1`'s own 3x-dev-p95 design was (v22.33, which never fired in development and fired on only 0.29% of validation events with a net-positive outcome).** Here: (a) multiples of 2x and above are literal no-ops on both blocks (dev max = 1108.2pt sits below even 2x p95 = 1174.9pt) — they provide zero incremental protection over having no stop at all; (b) multiples tight enough to actually fire (1.0x–1.75x) degrade expectancy, most severely at 1.0x (validation net mean cut by 43%); (c) at 1.5x, the ONE dev trade that gets capped is locked into a WORSE final loss (−882.7pt net) than that same trade's own uncapped baseline outcome (the pooled dev worst was only −656.2pt) — a concrete instance of the same "stop cuts off a trade that would have recovered" phenomenon already disclosed for both `MNQ_CAA1` (v22.15/16) and `XAUUSD_ARLB1` (v22.97), now shown directly on this candidate's own data.

**Root cause, disclosed**: unlike `MNQ_CAA1`, whose validation-block real outlier (787.5pt) was 7.9x its own dev-p95 sizing basis — creating a clean gap for a wide catastrophic stop to sit in — `MNQ_MDEHV1`'s own MAE distribution has no such gap: its own max (1108.2pt dev / 839.0pt validation) sits only 1.4–1.9x its own p95 (587.4pt). The distribution's own tail is smoothly heavy rather than having a distinct "ordinary vs. genuinely catastrophic" break, so there is no multiple at which a stop both (a) reliably avoids firing on ordinary trades and (b) meaningfully caps the true worst case.

## 4. Position sizing (1% risk convention, $2/point, 1 contract)

Since no catastrophic stop genuinely caps the tail, sizing must be based on the **empirical uncapped worst-case loss**: pooled 2020–2025 MAE max = 1,108.2pt = $2,216.50/contract → **implied account ≈ $221,650 at 1% risk** — a materially larger capital requirement than either `MNQ_CAA1` (≈$55,200, catastrophic-stop-capped) or `XAUUSD_ARLB1` (≈$22,010–$55,200-equivalent range across its own tested sizing bases). This single figure is the concrete, quantified reason `MNQ_MDEHV1`'s own tail risk remains "not fixable by stop engineering" — it is intrinsic to the mechanism (multi-day capitulation/blow-off moves that occasionally keep extending before eventually reversing), not an artifact of an untried stop design.

## 5. Monthly and yearly consistency — the candidate's own genuine strength

Pooled 2020–2025, at the (largely-inoperative) 3x-dev-p95 catastrophic-stop convention, net of the disclosed cost, 1 contract:

- **100 trades, 36 active months, 24 positive (66.7%) / 12 negative (33.3%), 0 flat.**
- Total net P&L: $26,064.00 (mean $260.64/trade) — broadly consistent with the earlier calendarization at v22.138 (~$25,210), the small difference attributable to the (here, essentially inert) catastrophic-stop wrapper and minor computational rounding, not a different event population.
- Worst single month: −$1,985.50 (2025-11). Best: +$4,645.00 (2025-04).
- **Yearly net P&L, all 6 years positive**: 2020 +$2,796.5, 2021 +$9,796.5, 2022 +$3,291.5, 2023 +$242.0 (essentially flat, matching the already-disclosed replication finding that 2023 was the one near-zero year), 2024 +$3,956.5, 2025 +$5,981.0. **6/6 years net-positive.**

This monthly/yearly consistency record (66.7% of months positive, 6/6 years positive) is genuinely better than either `MNQ_CAA1`'s own record (61.1% of months positive, v22.36) or `XAUUSD_ARLB1`'s own record (61.1% of months positive, v22.103/116) — the candidate's own low trade frequency (100 trades/6yr vs. 459–1,934 for the other two) means fewer, larger, more decisively-signed outcomes per period rather than many small ones.

## 6. Conclusion

**The risk-engineering work is now complete and decisively negative on the stop-design question, decisively positive on the monthly-consistency question.** No stop design tested anywhere in this candidate's own history (percentile-based, structural/confirmed-entry, or catastrophic-only at any multiple) improves or even neutrally preserves its own risk-adjusted outcome — the pure time-exit (no stop) remains the best method found, exactly the same practical conclusion already reached for `MNQ_CAA1` and, for a different underlying reason, for the "no rescue via entry-timing" lesson already learned on this exact candidate (v22.131). The binding constraint on this candidate's own deployment readiness is therefore **capital intensity** (a genuinely large, stop-uncappable per-trade tail risk implying ≈$221,650 at 1% risk for a single contract) and **Gate-2 statistical power** (validation individually underpowered at n=52, already disclosed at formal registration, v22.165) — not mechanism failure, not cost-net viability, and not monthly-consistency, which is in fact this candidate's own strongest quality relative to the other two registered candidates.

No deployment recommendation is made — per Part II §II.9, that remains the owner's own Stage 3 call. `MNQ_MDEHV1`'s own classification (PROMISING/EXPLORATORY, NOT SUPPORTED) is unaffected by this Stage 2 work. Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Stage 2 work on an already-registered Stage 1 trial.
