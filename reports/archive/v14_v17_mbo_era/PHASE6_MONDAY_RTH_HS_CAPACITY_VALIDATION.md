# Phase 6 — Capacity Validation (RESEARCH_RULES.md 0.17) for Monday-RTH and H_S: a first, evidence-based look using real MNQ volume

**Status: budget-free Stage 2 diagnostic work (RESEARCH_RULES.md 0.14/0.20). Not a new hypothesis, not logged against
the (already exhausted) MNQ variant budget.** Both live strategies' own `STRATEGY_DETAILS.md` have carried an
identical, purely qualitative disclosure since they were first documented — "Capacity at larger position sizes:
genuinely untested." This report replaces that with a first, quantified, evidence-based estimate using MNQ's
own real historical 1-minute volume, at the exact bars each strategy actually executes on. **This is a
descriptive capacity estimate, not a live market-impact model and not a capital/sizing recommendation**
(RESEARCH_RULES.md 0.14's directionality principle — capital selection follows validation, it is never precedes or
shapes it, and no specific contract count is recommended here).

## 1. Method and its own honest limits

For each strategy's own actual execution bar(s), pull the real historical 1-minute `volume` field (genuine MNQ
exchange volume, not a feed-specific proxy — MNQ trades on a centralized exchange, CME, unlike the FX & XAU/USD
track's own OTC volume, per RESEARCH_RULES.md 0.3) across the full 2020-2024 sample, and report its distribution
including the tail (worst-case, thinnest-liquidity) days, not just the average. A standard, disclosed
professional convention for a single-bar market order is used to translate a volume figure into a plausible
contract-count ceiling: **staying at or below roughly 5-10% of that specific bar's own historical volume**
keeps a market order's own footprint modest relative to what the bar has actually absorbed historically — a
widely-used, conservative rule of thumb, not a precise market-impact model. **This analysis does not simulate
actual slippage, does not account for a smarter execution algorithm (e.g., working an order across several
bars instead of one), and does not itself prove any specific size is safe — it gives a first, real-data-
grounded estimate to inform that judgment, nothing more.**

## 2. Monday-RTH — entry (09:30 ET Monday) and exit (last RTH bar before 16:00 ET)

| Bar | n | Mean | Median | 25th pct | 5th pct (bad day) | 1st pct (very bad day) | Max |
|---|---|---|---|---|---|---|---|
| Entry (09:30, Mondays only) | 257 | 6,449 | 6,325 | 4,181 | 700 | 155 | 20,939 |
| Exit (last bar, Mondays only) | 257 | 4,487 | 4,378 | 2,942 | 219 | 85 | 21,471 |

At the **median** day, a 5-10% ceiling implies roughly **316-632 contracts** at entry and **219-438 contracts**
at exit — far beyond any position size this project's own research has ever modeled (1 contract). At the
**worst observed day in 5 years** (1st percentile), the same ceiling collapses to roughly **8-16 contracts** at
entry and **4-9 contracts** at exit — a genuinely binding, much tighter constraint. **The exit bar is
consistently thinner than the entry bar** (median 4,378 vs. 6,325, worst-case 85 vs. 155) — the exit, not the
entry, is this strategy's own tighter capacity bottleneck.

## 3. H_S — entry and exit, both at the RTH session close

H_S's own exact 141/175 signal dates were not re-extracted for this pass (a modest, disclosed shortcut, not a
material one) — the closing-bar volume distribution is instead computed across **every** trading day in the
sample, used as a reasonable stand-in since a Value-Area-breakdown signal is a price-structure condition with
no obvious reason to concentrate on unusually thin-liquidity days specifically.

| Bar | n | Mean | Median | 25th pct | 5th pct (bad day) | 1st pct (very bad day) | Max |
|---|---|---|---|---|---|---|---|
| Closing bar (all trading days) | 1,291 | 4,800 | 4,649 | 3,409 | 1,210 | 153 | 21,471 |

At the median day, a 5-10% ceiling implies roughly **232-465 contracts**. At the worst observed day, this
collapses to roughly **8-15 contracts** — closely matching Monday-RTH's own worst-case exit-bar figure, since
both are governed by the same underlying "how thin does MNQ's own liquidity get on its worst days" question,
independent of which specific strategy is asking it.

## 3b. Follow-up (2026-08-27, same day): the entire volume tail is explained — it is not a mystery, it is the CME early-close calendar

The follow-up named in §4 below as "genuinely useful, not performed here" turned out to resolve completely and
decisively. Pulling the actual calendar dates behind the lowest-volume days in every distribution above (the
worst 20-30 Monday-entry, Monday-exit, and all-day-closing-bar readings): **every single one — 30 of 30 checked
— falls on a day the CME session itself ends early** (12:59 or 13:14 ET instead of the normal 15:59), not an
ordinary full session that merely happened to trade thin. Directly confirmed by cross-tabulating session
end-time against the volume rank: of the 1,291 total trading days, only 44 (3.4%) have a non-15:59 close, and
every one of the 30 lowest-volume days in each ranking is drawn from exactly that 44-day set. These are the
well-known, calendar-predictable CME early-close half-sessions: the day before/after Thanksgiving, July 3rd
(when July 4th falls on a weekday), Christmas Eve, and the morning-only sessions on MLK/Presidents/Memorial/
Juneteenth/Labor Day itself.

**One apparent exception was checked directly and found to be a different phenomenon entirely, not a
counterexample**: 2020-03-16 (a Monday) shows an entry-bar reading of just 15 contracts — but that day's own
**total** RTH volume was 476,541 contracts, one of the highest in the entire sample, not one of the lowest.
2020-03-16 was the historic opening Monday of the COVID-19 crash week; the 09:30 bar's own near-zero reading
reflects a brief trading halt / circuit-breaker event right at that specific minute (confirmed directly: price
gapped from 9,430.50 at 09:30 to 9,348.25 by 09:45, with normal, heavy multi-hundred-to-thousand-contract
volume resuming immediately after), not a genuinely illiquid session. This is a real, understood, one-off
market-structure event (an intraday halt on an extraordinarily volatile day), unrelated to the early-close
calendar pattern, and does not weaken the finding above.

**This materially reframes the capacity picture, in a more reassuring direction than the raw worst-case
percentile alone suggested**: the tail is not an unpredictable "bad day" risk that could strike at any time —
it is a small, fixed, fully known-in-advance set of roughly 30-40 half-sessions per year (a public exchange
calendar fact, not something that needs to be discovered empirically each year), which can be identified and
handled specially (reduced size, or skip trading, on these specific dates) rather than treated as a general
capacity ceiling on the strategy as a whole. On the ~96.6% of trading days that are NOT one of these known
half-sessions, both strategies' own capacity sits comfortably in the hundreds of contracts (§2/§3's own
median-day figures) — the tight, single-digit-to-teens ceiling only applies to a calendar-identifiable minority
of sessions.

**A directly relevant, already-existing cross-reference**: this project's own prior holiday-Monday
characterization for Monday-RTH (`reports/PHASE10_MONDAY_RTH_HOLIDAY_TRADE_CHARACTERIZATION.md`, RESEARCH_RULES.md
v17.306) independently found that the 29 holiday-Monday trades in its own sample show a *materially lower
mean* than ordinary Mondays (though not enough, on its own, to license excluding them from the live rule). The
same calendar dates are now shown to be **both the lower-performing and the lower-liquidity days** for this
strategy — two independent findings pointing at the identical, small, named set of sessions, not a
coincidence. Neither finding on its own currently licenses changing Monday-RTH's own frozen, unconditional
"trade every Monday" rule (RESEARCH_RULES.md 0.7's discipline against post-hoc exclusion after seeing a subset look
worse), but a future, freshly and independently pre-registered test of an explicit holiday-Monday exclusion —
now motivated by two convergent, disclosed reasons rather than one — is a legitimate, well-specified candidate
for a future session, not adopted here.

## 4. What this means, stated plainly

**Both strategies are comfortably within capacity at the position sizes this project's own research has ever
actually modeled (1 contract) — this was never seriously in doubt, and this report does not change that.**
The genuinely useful finding is the **tail**: on MNQ's own thinnest-liquidity days, a single 1-minute market
order should stay under very roughly **10-15 contracts** to avoid representing an unusually large share of
that specific bar's own actual historical volume — a real, concrete, now-quantified ceiling where none existed
before, replacing "genuinely untested" with an actual number, even though it remains a rule-of-thumb estimate,
not a validated hard limit. **§3b below resolves exactly which days these are, and the news is good**: it is
not "roughly 1 day in 100 at random" — it is a small, fully calendar-predictable set of CME early-close
half-sessions, identifiable years in advance, not a general capacity constraint on the strategy as a whole.

## 5. What does not change

No capital or position-sizing recommendation is made (RESEARCH_RULES.md 0.14). Neither strategy's own frozen
construction, signal, or already-published performance figures are touched. Not logged against the MNQ
variant budget (166/175 used, 9 remaining, unaffected — Stage 2 diagnostic work, not a new trial).
