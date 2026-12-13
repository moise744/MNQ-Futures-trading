# Phase 5 — Hypothesis UU Pre-Registration: Is the Monday-Session Effect RTH-Specific or Pre-Market?

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20/0.19, this is a new,
distinct hypothesis — it further decomposes Hypothesis RR's own "Monday-session component" (Sunday-reopen →
Monday's own extended close, which RR found SUPPORTED on the dev block, p=0.0084), asking a question RR itself
did not answer: **does the effect live specifically within Monday's RTH hours (09:30–16:00 ET), or in the
pre-market portion (Sunday 18:00 ET reopen → Monday 09:30 ET open)?**

## 1. Why this is genuinely new, not a re-slice of already-examined data (0.19)

RR's own "session component" spans the ENTIRE period from the Sunday-evening Globex reopen through Monday's own
extended-session close (~17:00 ET) — it was never itself split into pre-market vs. RTH sub-periods. This
specific split has not been computed or examined at any point this session. It matters strategically, not just
statistically: RESEARCH_RULES.md 0.23 requires the MNQ track's *final deployed* strategy to be intraday-only, entering
and exiting during RTH with no overnight exposure. If the Monday effect is concentrated in the pre-market
portion, it is **not** compatible with an intraday-only design without holding a Sunday-evening position into
Monday's open — effectively re-introducing the overnight exposure RR's own "not gap-driven" finding seemed to
rule out at a coarser resolution. If it is concentrated in RTH hours specifically, it is directly compatible
with 0.23's requirement.

## 2. Construction, fixed in advance

- **Data**: identical to PP/QQ/RR — 2020–2023 development block (primary/pre-registered test) and the 2024
  validation block (descriptive re-slice, explicitly not a fresh confirmatory test, since 2024 was already used
  once by QQ and once by RR — same disclosure standard as RR §2).
- **Trading-day construction**: identical corrected sequence, reused directly.
- For each Monday trading day `d`:
  - `monday_open` = opening price of the first bar of trading day `d` (Sunday-evening reopen).
  - `rth_open` = opening price of the first bar with NY time ≥ 09:30.
  - `rth_close` = closing price of the last bar with NY time < 16:00.
  - `monday_close` = closing price of the last bar of trading day `d` (RR's own `monday_close`).
  - `premarket_component` = `rth_open − monday_open`.
  - `rth_component` = `rth_close − rth_open`.
  - `postmarket_component` = `monday_close − rth_close`.
  - Identity check: `premarket_component + rth_component + postmarket_component` must equal RR's own
    `session_component` for every day — verified before trusting any result, per this session's standing
    practice.

## 3. Statistical test

- `block_bootstrap_mean` independently on `premarket_component` and `rth_component` (the two components with a
  plausible, stated mechanism; `postmarket_component` reported descriptively only — the ~16:00-17:00 window is
  short and was never separately motivated), block_size=1, n_bootstrap=5000, seed=0, on the 2020–2023 dev block.
- **Materiality floor**: 2.0 MNQ points each.
- **Alpha**: 0.05, one-sided positive (matching RR's own observed direction for the pooled session component).
- **Decision rule, fixed**: each component independently classified SUPPORTED iff `p < 0.05` AND `mean > 2.0`.
  This hypothesis is about *which* sub-component (if either) carries the effect, not a single combined decision.
- **2024 consistency check**: identical decomposition on 2024's Mondays, reported descriptively only.

## 4. Variant budget

MNQ trial 72 of the 75-trial budget (4 remaining before this trial; 3 after). Logged via `log_trial()`
regardless of outcome. Given the budget is nearly exhausted, this is deliberately the LAST planned trial on the
Monday-effect thread this session regardless of outcome — a further sub-decomposition would begin to seriously
erode the thread's own remaining degrees of freedom (0.19).
