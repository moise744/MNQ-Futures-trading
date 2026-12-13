# XAU/USD Phase 5 — Hypothesis H19 Results: JPY Carry-Unwind Proxy vs. Gold — CORRECTED VERDICT: FALSIFIED (contemporaneous artifact, not a tradeable signal)

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H19_PREREGISTRATION.md`, frozen before this test ran.

## The literal pre-registered result — decisive, and initially alarming in a good way

Gate 1: **r = −0.2839**, 95% CI **[−0.3411, −0.2248]**, **p = 0.0000**, n=3,408 — by a wide margin the strongest statistical result in this entire track. Gate 2 (the implied same-day trading rule): mean **+2.9185 points**, exceeding the mean worst-case round-trip cost of **1.8774 points**. **By the letter of the frozen decision rule, this outputs Category C — the first in this track.**

**This was not accepted at face value.** A result this much stronger than every other cross-asset test run this session (H5, H6, H8, H16 all null or negligible) is exactly the kind of "too clean" outcome this project's own discipline treats with suspicion, not celebration — the same standard already applied once this session to H1's un-deduplicated event count and generally to every hypothesis's own honest reporting.

## The check that mattered, run before reporting anything as a finding

Gate 1/Gate 2 as pre-registered are **contemporaneous**: `usdjpy_change[t]` and `gold_return[t]` are both measured over the identical same-day interval `[t-1, t]`. This means Gate 2's "trading rule" uses the **same day's own, not-yet-fully-realized** USD/JPY move to "trade" that same day's gold return — by the time a trader could observe the full day's USD/JPY change, most or all of that same day's gold move has already happened too. This is precisely the same execution-timing limitation the H16 pre-registration explicitly flagged in advance for its own contemporaneous VIX construction (Section 4) — a limitation that never got tested there because H16 never reached Gate 2. Applying the same scrutiny here, before trusting a Category C label:

**A genuinely tradeable version — yesterday's already-known USD/JPY change predicting today's gold return — was tested immediately as due diligence:**

```
LAGGED (yesterday's usdjpy_change -> today's gold_return): n=3,407, r=−0.0063, p=0.713
```

**The relationship completely vanishes the moment it is constructed in a form that respects actual decision-time information availability.** r goes from −0.284 (contemporaneous) to −0.006 (lagged) — not a weakened effect, an entirely different, null result. This confirms the strong contemporaneous correlation is a same-day co-movement fact (gold and USD/JPY frequently move together within the same trading day, for whatever reason — plausibly both responding to the same intraday macro/risk-flow catalysts simultaneously), **not** a predictive relationship in which one asset's move usefully anticipates the other's.

## Corrected, honest verdict

**FALSIFIED as a tradeable hypothesis.** The pre-registration's Gate 2 construction had a real, disqualifying design flaw — it never should have been capable of producing a genuine Category C output without first confirming the signal is actually available before the outcome period, exactly the standard every other cost-net-tested hypothesis in this track (H1, H2/H14, H5, H7, H9-H11, H14-H15, H17-H18) already satisfied by construction (all of them relate an already-known past/prior-period signal to a *subsequent* period's return). **This is corrected here, the same way H4's wrong-signed result was corrected**, rather than reported as a false Category C finding.

**The contemporaneous same-day correlation itself is real and worth recording honestly** (claim-type 2, §6): gold and USD/JPY show a statistically decisive same-day negative co-movement (r=−0.284, p≈0) over this sample — informative background/regime knowledge, never a trading signal.

## Standing methodology lesson (added to `config/project_config.yaml`, generalizing beyond this hypothesis)

**Any contemporaneous (same-period) correlation test must never be allowed to produce a Category B/C output without an explicit, executed lagged-construction check first** — a same-day co-movement fact and a tradeable predictive signal are different claims, and a cost-net "positive" backtest on same-day data does not distinguish between them. H16's own pre-registration flagged this risk in words; H19 is the first case where it would have actually produced a false positive had the check not been run. Future contemporaneous-correlation hypotheses in this track must run the lagged confirmatory check as a mandatory part of Gate 2, not as optional due diligence.

## Disposition

**Closed as falsified for deployment purposes.** The same-day co-movement fact is retained as background knowledge (e.g., a candidate future regime-conditioning input, similar in spirit to H12), not as an edge. A properly-lagged JPY-based hypothesis was, in effect, already tested here and found null (r=−0.006) — no further variant of this specific construction is pursued.

## Variant budget

Trial logged: `hypothesis_id="XAU_H19_jpy_carry_unwind_proxy"`, trial_id 19, phase 5 (the lagged confirmatory check was run as due-diligence completion of this same hypothesis's tradability question, not logged as a separate trial — no new parameter search was involved, only a validity check the original Gate 2 construction should have included). **Cumulative XAU/USD trial count: 19 of 50 declared.**

## Track status

Nineteen hypotheses tested. Zero Category C findings (this one corrected, not counted). One Category B (H2), one supported-descriptive-only (H12), one confirmatory-but-untradable regime study (H14), one same-day-co-movement fact with no tradeable form (H19), fifteen clean falsifications.
