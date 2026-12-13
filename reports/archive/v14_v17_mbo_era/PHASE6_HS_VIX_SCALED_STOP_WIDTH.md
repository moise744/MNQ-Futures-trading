# MNQ — Phase 6 — Stage 2 Engineering: VIX-Scaled Stop Width for H_S

**Date:** 2026-08-23
**Status:** Stage 2 engineering exploration (RESEARCH_RULES.md 0.14) — not a new Stage 1 hypothesis, not logged
against the MNQ variant budget. Third and (per §4 below) final trial in this specific engineering thread
before consolidating and closing it.

---

## 1. Motivation

Genuinely different from `hs_vix_scaled_sizing_engineering.py` (which held H_S's own stop distance completely
fixed and only rescaled position size). This trial changes the **stop level itself** — a mechanistic change to
H_S's own risk control, not a P&L rescaling: some trades that would have been stopped under the fixed
2.0×ATR(14) design are not stopped here, and vice versa, since `fwd_min_low_5d` is re-checked against a new
stop level for every trade.

**Why this is worth a third trial, not merely repeating the sizing idea**: H_S's own ATR stop is based on
MNQ's own *trailing, backward-looking* realized volatility (True Range). Hypothesis BBBBB found VIX carries
genuine information *beyond* what MNQ's own trailing range captures, especially in more recent periods (the
year-breakdown diagnostic, `PHASE10_HYPOTHESIS_BBBBB_YEAR_BREAKDOWN.md`, found MNQ's own trailing-range signal
decaying to non-significance by 2023 while VIX stayed stable through 2024). If VIX adds genuinely *forward*-
looking volatility information ATR cannot see, adjusting the stop distance directly — not just position size —
is the more mechanistically direct place that extra information should matter, since stop distance determines
whether a trade survives its own 5-day hold at all.

## 2. Construction

- **Base stop distance**: H_S's own frozen 2.0×ATR(14), unchanged.
- **VIX stop multiplier**: `clip(predicted_range / target_range, 0.25, 4.0)` — the identical frozen VIX
  regression reused from both prior sizing trials (no retuning), but applied in the **opposite direction**
  from the sizing trials' own multiplier (there: `target/predicted`, shrinking size when volatility is
  elevated; here: `predicted/target`, *widening* the stop when volatility is elevated, narrowing it when calm).
- **`new_stop_distance = base_stop_distance × stop_multiplier`** — stop-hit determination and P&L are
  recomputed from scratch against this new level for every trade, not rescaled.
- **Position sizing held at a constant 1x throughout** — isolating stop width as the single variable under
  test.
- **Verified against the already-published baseline before trusting the result**: the self-test confirms that
  at a stop multiplier of exactly 1.0 for every trade, this script's own trade-reconstruction reproduces
  H_S's own already-published dev-block trade count exactly (n=141, 2020-2023).

## 3. Result

**175 H_S trades, 2020-2024.** Stop multiplier: mean 0.946 (on average a mild net *tightening*), range
[0.723, 2.273] — a much wider range than either sizing trial's own multiplier, since a single VIX print here
can double or more than double the stop distance in an elevated-volatility week.

| Metric | Original (fixed 2.0×ATR) | VIX-adjusted stop |
|---|---|---|
| Mean net pts/trade | +65.83 | +64.67 |
| Sharpe (per-trade) | 0.1605 | 0.1621 (marginally higher) |
| Total net P&L | +11,520.20pt | +11,317.27pt |
| Max drawdown | −6,376.55pt | **−5,579.45pt** (~12.5% smaller) |
| Win rate | 58.9% | 57.1% |
| Stopped-out rate | 14.3% | 18.3% |

**Paired significance tests** (identical methodology to both prior trials):

| Test | Point estimate | 95% CI | p-value |
|---|---|---|---|
| Mean P&L improvement | −1.16 pts/trade | [−16.95, +12.90] | 0.895 (not significant) |
| Sharpe-ratio difference | +0.0009 | [−0.042, +0.041] | 0.944 (not significant) |

## 4. Interpretation — three attempts, three non-significant results; the thread is now closed

**A third consistent pattern in this session's own Stage 2 engineering work: a small, direction-inconsistent
point estimate, and no result anywhere close to statistical significance.** The max-drawdown reduction here
(~12.5%) is real on this single historical path — but, as already disclosed for the sizing trials, a single
equity curve's own drawdown is a descriptive fact about one specific historical sample, not a bootstrappable
distribution the paired significance tests can independently confirm generalizes.

**Consolidated conclusion across all three VIX-engineering trials this session** (Monday-RTH sizing, H_S
sizing, H_S stop width):

| Trial | Sharpe: original → VIX-conditioned | Significant? |
|---|---|---|
| Monday-RTH sizing | 0.0641 → 0.0663 | No (p=0.848) |
| H_S sizing | 0.1605 → 0.1572 | No (p=0.790) |
| H_S stop width | 0.1605 → 0.1621 | No (p=0.944) |

**No consistent direction, and no result anywhere near significance.** Combined with the already-validated
raw finding (VIX genuinely predicts MNQ's forward volatility, Hypotheses XXXX/AAAAA/BBBBB), the honest
reading is: **the raw volatility forecast is real, but this session's three specific, reasonable attempts to
translate it into an engineering improvement for an *existing* directional strategy have not found one.**
Per RESEARCH_RULES.md 0.21 (deprioritization, not proof of impossibility — repeated failure across independently-
reasonable attempts rationally lowers priority for further attempts along the *same* line, without claiming
the underlying idea is definitively closed), this specific engineering thread (VIX-conditioned risk-parameter
adjustment on an already-existing signal) is closed for now, pending a genuinely new idea — not because the
mechanism is disproven, but because three independently-reasonable, properly-tested variants all came back
null, and a fourth variant along the same theme would risk exactly the kind of undisciplined parameter-hunting
this project's own standards exist to prevent.

**Neither strategy's own frozen design is changed** by any of the three trials this session
(`STRATEGY_DETAILS.md` for both H_S and Monday-RTH carry honest pointer sections, not design changes).
