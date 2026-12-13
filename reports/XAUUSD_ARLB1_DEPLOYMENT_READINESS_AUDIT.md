# XAUUSD_ARLB1 — Complete Deployment-Readiness Audit

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.103)
**Status:** Owner-directed deep-dive audit. `XAUUSD_ARLB1`'s own registered hypothesis is treated as FROZEN throughout — nothing below alters or re-optimizes the registered construction. Every claim labeled by kind per Part VI's five-category standard.
**Scripts:** `scripts/xauusd_arlb1_cost_sensitivity_sweep.py`, `scripts/xauusd_arlb1_daily_weekly_monthly_pnl.py`

## 1. Causality

**Confirmed genuinely causal (established fact, verified directly).** The entry condition (the first London-session bar whose own close moves beyond the Asian/Tokyo session's own already-completed high/low) requires no information beyond what is known at the moment the signal bar's own close occurs: the Asian range is fully finalized before the London session begins, and the breakout check compares only the current bar's own close against that already-known level. This was explicitly re-verified this session (prompted by the sibling `MNQ_SMBR1` finding, which failed this exact check) — no retrospective or look-ahead dependency exists.

## 2. Entry/exit timing

**Entry**: at the signal bar's own close (a next-tick/current-close approximation, Part II §II.4's own default for a candidate not depending on order-book queue position). **Exit**: 60-minute fixed time exit, with the 3× dev-p95 catastrophic stop (21.63 price units) as a backstop, adopted per Stage 2 (v22.97). The timing-concentration finding (v22.68) shows ~90% of entries occur specifically at the London open (local hour 08-09) — the mechanism is not evenly distributed through the day, a fact directly relevant to execution planning (a trader/system needs to be actively monitoring specifically at London open, not passively scanning all day).

## 3. Data integrity (newly verified this session)

Full corpus re-audited directly (2,705,760 1-minute bars, 2020-01-01 through 2025-12-31):
- **Zero duplicate timestamps, zero NaN values in OHLC/spread, zero non-positive spreads, zero non-positive OHLC values.**
- **313 gaps >5 minutes found — every single one is exactly 1,441 minutes**, matching the corpus's own single, already-documented weekly Friday-close/Sunday-reopen pattern. No other gaps of any kind (no holiday gaps, no missing-data gaps, nothing unexpected during the Asian or London windows specifically).
- **No Monday/weekend-reopen distortion in the event population**: event counts are near-perfectly balanced across weekdays (380–400 per day), and Monday's own mean/median entry-bar spread (0.412/0.379) is statistically indistinguishable from the overall population (0.377 median) — actually slightly below Tuesday's own (0.432 mean), the opposite of what a "thin Monday reopen" concern would predict.

**Conclusion: the corpus is clean, and the weekly gap does not contaminate this candidate's own construction or cost assumptions.**

## 4. Liquidity at the London open (newly verified this session)

Since ~90% of events fire at the London open, spread behavior specifically in that window matters disproportionately. Checked minute-by-minute from 07:55 to 10:00 London local time: **median spread is flat throughout (0.387–0.394), with no spike at or immediately after 08:00.** This Dukascopy feed shows no session-open spread-widening effect for XAU/USD — a genuinely reassuring finding, since many discretionary assumptions about session opens (equity/FX alike) predict temporary widening that this data does not show. The already-used real per-trade spread is therefore not systematically understating true costs at the specific time window this candidate depends on most.

## 5. Cost / spread-slippage sensitivity (newly run this session)

A sweep of spread-cost multiples (1×= the corpus's own real historical spread already used, up to 4×) to characterize exactly how much execution-cost headroom exists:

| Block | Breakeven spread multiple | 1× (already reported) | 2× | 3× |
|---|---|---|---|---|
| Dev | **1.49×** | net +0.2015, p=0.128 | net −0.2067, p=0.049 (SIG, wrong-signed) | net −0.6149, p=0.000 (SIG, wrong-signed) |
| Val | **2.36×** | net +0.5782, p=0.000 (SIG) | net +0.1523, p=0.483 | net −0.2736, p=0.112 |

**A genuinely important, asymmetric disclosure**: development's own margin is thin — a broker whose real spread runs only ~1.5× the historical Dukascopy-reported spread would already erase development's own edge (and push it to a significantly NEGATIVE, wrong-signed outcome beyond that). Validation is more robust, tolerating spread degradation up to 2.36× before breaking even. **This means the strategy's own net profitability is genuinely spread-sensitive, more so in development than validation** — a live broker's own real spread, commission, and slippage should be checked against this table before any capital is committed; if a live account's own effective round-turn cost exceeds roughly 1.5–2× Dukascopy's own historical median spread (≈0.38, so roughly 0.57–0.76 price units), the edge is not reliably expected to survive in both regimes.

## 6. Lot-size / broker-contract conversion

Already resolved in the formal registration addendum (§8.3, v22.101): a disclosed default of the mini lot (10oz, $10/point) is adopted, with a full conversion table (standard 100oz/mini 10oz/micro 1oz) so any broker's own actual specification can be applied directly by scaling linearly.

## 7. Realistic intraday expectancy, drawdown, frequency, and capacity (full historical simulation, newly run this session)

A complete trade-by-trade simulation under the exact adopted Stage 2 rules (fade entry, 60-minute time exit, 21.63-point catastrophic stop backstop, net of the REAL per-trade spread), 1 mini lot (10oz), full 2020-2025 history:

| Metric | Value |
|---|---|
| Total trades | 1,934 (996 long, 938 short — balanced) |
| Stopped out by the catastrophic stop | 9 (0.47%) — matches the design intent (fires almost never) |
| Total net P&L (6 years, 1 mini lot) | $7,240.85 |
| Mean net P&L/trade | $3.74 |
| Win rate | 54.8% |
| **Annualized P&L** | **≈$1,206.81/year** |
| **Annualized ROI on the ≈$22,010 implied account** | **≈5.48%/year** |
| Months net-positive | 44/72 (61.1%) |
| Max drawdown (monthly granularity) | −$653.21 |
| Max drawdown (weekly granularity) | −$722.86 |
| Max drawdown (daily granularity) | −$804.90 |
| Days with ≥1 signal | 1,547 / 1,879 (82.3% of all calendar days) |
| Mean signals per active day | 1.25 |
| Max signals in a single day | 2 (no runaway stacking) |

**A genuinely useful comparison point**: `XAUUSD_ARLB1`'s own annualized ROI (≈5.48%/year on its own implied account) is meaningfully HIGHER than `MNQ_CAA1`'s own headline figure (≈2.15%/year) — the specific complaint ("not good as we want") that originally motivated this entire diversification search. This does not itself make the candidate SUPPORTED or change its classification, but it is a directly relevant, honest data point for the owner's own eventual capital-allocation decision (Part II §II.9, Stage 3 — capital-vehicle selection remains explicitly the owner's own call, not shaped by this observation).

**Capacity**: at 1.25 signals/active day and a maximum of 2/day, this is a moderately frequent but not overwhelming signal rate — well within what a single trader or a simple automated system could realistically monitor and act on, given the concentration at the London open specifically (§2).

## 8. What this audit does not resolve

- **DSR remains not computable** with only one trial on the XAU/USD-OHLC ledger — addressed as its own separate task (see the companion second-trial work).
- **This is a backtested simulation, not a live or paper-traded result** — no live-data parity check or forward-monitoring period has occurred (the same standing gap already disclosed in the Stage 3 document).
- **The spread-sensitivity finding is a genuine, disclosed vulnerability**, not resolved by this audit — it is reported honestly so a real decision can be made once actual broker terms are known, not smoothed over.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — audit/diagnostic work on an already-registered Stage 1 trial, not a new hypothesis test.
