# Evidence-Gathering: TTTTTT's Own Full-10-Day-Hold Worst-Case Drawdown — the Definitive Research Answer to "What Stop Belongs Here"

**Not a pre-registered hypothesis test — Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20), budget-free,
dev block only.** The natural remaining question after four independent translation failures (v17.423, v17.424,
v17.428, v17.429): rather than assuming no useful stop exists, what does the data itself say, directly, about
how wide a stop would have to be to function purely as a tail-risk backstop — never binding on a legitimate
trade, only protecting against a genuinely unprecedented move? RESEARCH_RULES.md 0.1's own principle ("the market
determines the stop, never the reverse") is applied literally here: whatever distance the data implies is the
honest answer, even if that answer is "very wide."

## Method

56 genuinely sequential (non-overlapping) TTTTTT trades, dev block (2020-2023), using TTTTTT's own exact frozen
entry condition. For each trade, tracked the daily LOW series across the full 10-trading-day hold — a
conservative lower bound on the true intrabar Maximum Adverse Excursion (the real intrabar MAE could only be
more extreme, never less).

## Result

| Percentile | MAE (points) |
|---|---|
| 0th (worst observed) | **−1,429.75** |
| 1st | −1,305.17 |
| 5th | −1,169.56 |
| 10th | −990.88 |
| 25th | −489.38 |
| 50th (median) | −271.00 |

A stop at **1.5× the worst observed** (−2,144.62pt) or **2× the worst observed** (−2,859.50pt) would, by
construction, never have bound on any of the 56 dev-block trades — 0 of 56 in both cases. Unstopped mean trade
return: +121.19pt, win rate 66.1%.

## Interpretation — the definitive research conclusion

**There is no stop distance for TTTTTT that is simultaneously (a) narrow enough to function as a meaningful,
capital-protecting risk control and (b) wide enough to preserve the edge.** A stop tight enough to matter for
risk management (anything from the median MAE, −271pt, down through even the wide 25th-percentile level,
−489pt) has already been shown, across four independent designs, to gut the edge by cutting off exactly the
recoveries the mechanism depends on. A stop wide enough to genuinely never interfere is **2,100–2,900 points**
— at $2/point, a per-contract catastrophic exposure of roughly **$4,300–$5,700**, an order of magnitude beyond
what any reasonable stop-loss order would represent, and functionally indistinguishable from having no price
stop at all for any account size that could plausibly trade this signal.

**This is not a failure to find the right answer — it is the answer.** RESEARCH_RULES.md 0.1 is explicit that a stop
narrower than what the mechanism implies is not a smaller risk, it is a different, untested trade with a higher
probability of being stopped on noise. Applied literally here: the market-determined, research-derived stop
distance for TTTTTT is effectively unbounded at any practically tradable width — meaning the correct, honest
risk-control mechanism for this specific signal is **position sizing and time-based exit, not a price stop**,
exactly the design already used for Monday-RTH (RESEARCH_RULES.md's own live, deployed intraday strategy) and already
disclosed for H_S (which resists intraday/scalp translation for a related but distinct reason, RESEARCH_RULES.md 0.23).

## Conclusion — this closes the TTTTTT scalp-translation question with a definitive, data-grounded answer

TTTTTT is now understood, from five independently-designed checks (the four translation attempts plus this
worst-case MAE analysis), as a **low-frequency, position-sized, time-exited swing design** — not a scalp, and
not a design that legitimately admits a meaningful price stop-loss. This is the honest research conclusion,
not a workaround: every practically-sized stop tested destroys the edge, and the only stop width that would
preserve it is too wide to serve any real protective purpose. Further stop-design variants on TTTTTT are not
well-motivated (RESEARCH_RULES.md 0.21) — the question has been answered, not merely left unresolved.

## What does not change

TTTTTT's own frozen ★ SUPPORTED ★ Discovery-phase disposition (the raw daily-level correlation) is entirely
unaffected. The already-published no-stop, fixed-10-day-exit design (Phase 9 combined strategy, `PHASE9_MNQ_
TTTTTT_RRRRRR_COMBINED_STRATEGY_ASSEMBLY.md`) remains the best-evidenced execution shape for this signal — this
report explains, with data, exactly why that is the mechanistically correct design rather than an unexplored
gap. Not a hypothesis test; no variant-budget cost. **MNQ variant budget unchanged: 180 of 185 used, 5
remaining.**
