# Phase 5 — Hypothesis BBB Pre-Registration: RTH-Decomposed First-Trading-Day-of-Month Effect

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_bbb_month_start_rth.py` is run.

## 1. Novelty check and motivation — a methodological re-examination, not a re-test

Hypothesis OO (this session) tested turn-of-month using a **4-day daily-close window** (last day of month
through first 3 days of next) and found NOT SUPPORTED (p=0.3864). Separately, the Monday-RTH thread (PP→QQ→RR→UU)
discovered that Monday's own total daily return was **masking** a real RTH-session-specific effect — the
pooled, non-decomposed Monday return only reached p=0.026, while the properly-decomposed RTH component alone
reached p=0.0072–0.0084. **This hypothesis asks whether the same masking happened to OO**: does the **first
trading day of the month specifically**, decomposed into its RTH component alone (not the full 4-day window,
not the whole day's return), show a real effect that OO's own coarser construction missed? Confirmed via
full-text search this exact construction has not been tried. This is a legitimate methodological re-application
of a technique now validated on Monday, not a repeated test of OO's own already-closed claim (0.19 — a
conceptual/construction change, logged as its own trial).

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6)

Same underlying story as OO's own (contribution-flow-driven institutional buying concentrated at month starts),
refined by the Monday-effect precedent: if such flows are executed by institutional desks during RTH hours
specifically (when these flows actually get transacted), the effect should be concentrated there, not spread
across the full multi-day window or contaminated by pre-market/overnight noise the way OO's own daily-close
construction would not distinguish.

## 3. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 through 2024-12-31 (dev+validation combined,
  matching this session's own precedent for single-shot trials). 2025 holdout untouched.
- **Selection**: the first trading day of each calendar month (per the corrected trading-date sequence).
- **`rth_component`** = RTH close − RTH open (09:30–16:00 ET), identical construction to UU/XX/AAA.

## 4. Statistical test

- `block_bootstrap_mean` on `rth_component`, block_size=1, n_bootstrap=5000, seed=0.
- **Materiality floor**: 2.0 MNQ points. **Alpha**: 0.05, one-sided positive (matching OO's own predicted
  direction).
- **Decision rule, fixed**: SUPPORTED iff `p < 0.05` AND mean `> 2.0`. Otherwise NOT SUPPORTED.
- **Expected n**: ~59–60 (one per month over ~5 years) — a real power constraint, disclosed up front, smaller
  than Monday's own ~254 but larger than OO's own per-event count was not (OO used the same ~1 event/month
  cadence; this is not a new power problem, same ceiling as OO had).

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Identical to OO/Monday — calendar-cadence/institutional-flow mechanism, session-level timeframe. No new data.

## 6. Variant budget

MNQ trial 79 of the 85-trial budget (7 remaining before this trial; 6 after). Logged via `log_trial()`
regardless of outcome.
