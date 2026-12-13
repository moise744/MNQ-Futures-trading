# Monday-RTH Minimal Strategy — Frozen Design (written before any trade-by-trade result is computed)

**Status**: frozen. Per RESEARCH_RULES.md 0.20, every rule below is fixed before `scripts/monday_rth_strategy_backtest.py`
is run. This is Discovery-phase strategy-ASSEMBLY work (RESEARCH_RULES.md 0.2's signal/entry and execution layers), not
a new pre-registered hypothesis test with a statistical decision rule — no p-value threshold gates a
SUPPORTED/NOT SUPPORTED outcome here. Its purpose is narrower and more concrete: **can the already-found raw
Monday-RTH effect be expressed as one coherent, mechanically executable trading rule at all**, described
descriptively (trade log, monthly P&L, drawdown), per the owner's own explicit request.

## Design principle

Every rule below is derived from one of exactly two sources: (a) the mechanism already established by the
Discovery-phase research (`MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`), or (b) an already-existing,
already-used project convention (the ATR stop, reused verbatim, not re-tuned). **No rule below was chosen by
looking at what this specific strategy's own backtest produces** — the design was fully fixed before any
trade-by-trade computation ran.

## 1. Signal — what creates a Monday event

Every trading day whose corrected trading-date (per `build_fully_corrected_profile`'s own established
construction — Sunday's Globex-reopen sliver folded forward, exactly as used throughout the PP/QQ/RR/UU thread)
falls on a Monday. No additional filter — every Monday in the sample is a signal day. Source: the effect itself
was found and characterized as a Monday-level phenomenon; restricting to a subset of Mondays by some additional
condition has never been tested and would be a new, unmotivated parameter.

## 2. Entry

**Long MNQ, at the opening price of the first 1-minute bar with NY time ≥ 09:30 ET**, on every signal day.
Unconditional — no confirmation filter, no delay, no discretionary judgment. Per RESEARCH_RULES.md 0.2's own entry
checklist, "no additional entry filter is necessary; immediate/mechanical entry on the raw signal" is stated as
a fully valid outcome, and it is the simplest, most direct expression of what the underlying research actually
measured (the RTH-open-to-RTH-close move).

## 3. Direction

Long. Matches the sign of every result in the discovery chain (PP, QQ, RR's session component, UU's RTH
component) without exception.

## 4. Stop-loss

**2.0 × Wilder's 14-day ATR (daily bars), computed causally as of the prior trading day's close** (i.e. using
only information available before Monday's open — no lookahead). This is **not a new parameter chosen for this
strategy** — it is this project's own already-established ATR stop convention, reused verbatim from H_S's own
Phase 8 strategy-engineering work (`scripts/phase8_hypothesis_s_atr_stop_comparison.py`: `ATR_PERIOD = 14`,
`ATR_MULTIPLE = 2.0`), applied fresh to a different mechanism without adjustment. Stop level =
`entry_price − 2×ATR(14)`. Checked intrabar: if any 1-minute RTH bar's **low** touches or breaches the stop
level after entry, the trade exits at the stop price. This is a best-case fill assumption (no additional
slippage modeled) — a limitation stated per RESEARCH_RULES.md 0.4, not resolved here.

**Why not a stop derived from the pattern's own outcome dispersion instead** (e.g., one standard deviation of
the RTH component, ≈139pt on the dev sample): that would size risk management using the dependent variable's
own historical distribution — a mild circularity this design deliberately avoids. A market-structure-derived
(ATR) stop is the more defensible, standard choice, and reusing an existing project convention avoids
introducing a fresh, untested number.

## 5. Profit-taking / exit rule

**No separate profit target.** If the stop is not hit, the trade exits at the closing price of the last 1-minute
bar with NY time < 16:00 ET (RTH close) — directly matching the original discovery's own construction (the
effect was found and characterized as an open-to-close move). Adding a profit target not itself motivated by the
discovery would be exactly the kind of untested, performance-chasing parameter RESEARCH_RULES.md 0.2 and the owner's own
instruction both warn against.

## 6. Maximum holding time

Same trading session only. Entry no earlier than 09:30 ET; exit (stop or scheduled) no later than the RTH close.
**Zero overnight exposure by construction** — this is what makes the design intraday-only-compliant in the first
place, per RESEARCH_RULES.md 0.23.

## 7. Invalidation condition

The stop-loss itself is the invalidation condition: a 2×ATR adverse move against the position is treated as
evidence the day's thesis (RTH continuation from the Monday reopen) is not playing out, and the trade is closed.
No separate discretionary invalidation rule is added.

## 8. Cost model

This project's own established LOW/MEDIUM/HIGH round-trip cost convention (0.5/1.0/2.0 MNQ points at
$2.00/point — `PHASE7_HYPOTHESIS_S_COST_VIABILITY.md`, `PHASE7_MONDAY_RTH_EFFECT_COST_VIABILITY.md`), applied to
every trade. All three tiers reported; MEDIUM (1.0pt RT) used as the primary net figure where a single number is
needed, matching this project's own prior convention for a single representative tier.

## 9. Sample

Every Monday from 2020-01-01 through 2024-12-31 — the development block (2020–2023) and validation block (2024)
combined, i.e. every slice of MNQ data already examined by this thread. **The 2025 one-shot holdout is
explicitly excluded**, per the owner's own instruction and RESEARCH_RULES.md 0.8's standing discipline.

## 10. What this exercise is and is not

**Is**: a descriptive, mechanically-computable trade log and its summary statistics (P&L per trade, win rate,
drawdown, monthly distribution), answering the concrete question "does a simple, honestly-derived rule set
produce a coherent strategy, or does the raw effect fall apart once real rules (stop, session boundaries, cost)
are applied to it."

**Is not**: a statistical confirmation of the underlying Monday-RTH effect (that question remains exactly as
open as `MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md` describes it — this exercise reuses already-examined
data and adds no new independent evidence), a claim of deployment viability, or a PSR/DSR/CPCV-validated result.
The final decision this exercise produces is limited to: (A) viable candidate for formal validation, (B)
promising but needs redesign, or (C) reject — not "validated" or "ready to deploy."
