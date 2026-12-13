# Follow-Up: Hypothesis O's Exact Signal, CLOSE vs. INTRABAR Entry — MBO-Conditioned Check

**Not a pre-registered hypothesis test; does not reopen closed Hypothesis O** (RESEARCH_RULES.md §0.22 — this characterizes execution timing on an already-falsified signal, not new evidence about the signal's own validity). Directly closes the loop the first intracandle evidence-gathering check (`INTRACANDLE_ENTRY_EVIDENCE_GATHERING.md`) left open: that check tested generic, unconditional intrabar momentum; this one tests the owner's specific claim — WSGTA's actual conditioned setup — at the exact moments Hypothesis O's own signal (fresh-crossing RSI(80/20), news-excluded) fired.

## Method

Reuses Hypothesis O's own signal-detection code UNCHANGED (same 2020-2023 window, same RSI/CUSUM construction) to get the identical fired-signal set, restricted to 2020 (the only year MBO data exists) and excluding any signal within 1 day of a contract-roll transition (avoids contaminating raw forward returns with a roll price jump). For each remaining signal, real MBO trade-tape data gives the entry bar's true intrabar sequence; CLOSE enters at the bar's close (O's own approach, raw prices), INTRABAR enters at the bar's temporal midpoint trade price. Same signal, same side, same forward horizons — only entry price/timing differs, so a **paired difference** (INTRABAR minus CLOSE, per signal) is the most powerful test of whether intrabar timing helps.

**Signals**: 73 in the full 2020-2023 O trial -> 15 in 2020 -> 14 after roll-transition exclusion -> **14 matched to a usable real MBO bar with a full horizon window**.

**Statistical note, caught before reporting**: Hypothesis O's own BLOCK_SIZE=30 was calibrated for its intraday markout series (many observations per day); this follow-up has only 1 signal per day across 14 distinct days, an entirely different autocorrelation structure. Using block_size=30 here would clamp to n itself and collapse every bootstrap resample onto the single fixed original array, mechanically producing p=0.000 regardless of the true effect — an artifact, not evidence. Recomputed with block_size=1 (ordinary IID bootstrap, justified by the one-per-day spread) plus an exact binomial sign test as a small-n-robust cross-check.

**Horizon-invariance note**: the paired difference (INTRABAR − CLOSE) is *algebraically independent of horizon* — both entries are compared against the same future price, so that term cancels and the difference reduces to `side × (close_entry_price − mid_price)`, a property of the entry bar alone. The four horizon rows below are therefore not four independent confirmations of the same finding — they are the same single within-bar quantity reported at each horizon for comparability with O's own table, not compounding evidence.

## Results (points, MNQ; paired difference = INTRABAR − CLOSE, same signal)

| Horizon | CLOSE mean | INTRABAR mean | Paired diff mean | Paired diff p (n=14, IID bootstrap) | Paired diff 95% CI | Sign test |
|---|---|---|---|---|---|---|
| 5m | +1.23 | +2.23 | +1.00 | 0.000 | [+0.46, +1.54] | 12/13 (sign p=0.003) |
| 15m | +5.48 | +6.48 | +1.00 | 0.000 | [+0.46, +1.54] | 12/13 (sign p=0.003) |
| 30m | +8.50 | +9.50 | +1.00 | 0.000 | [+0.46, +1.54] | 12/13 (sign p=0.003) |
| 60m | +5.71 | +6.71 | +1.00 | 0.000 | [+0.46, +1.54] | 12/13 (sign p=0.003) |

## Interpretation

One underlying finding (identical across all four horizon rows by construction, see the horizon-invariance note above): within the 14 entry bars this signal actually fired on in 2020, price moved further in the reversal-favorable direction between the bar's midpoint and its close in 12 of 13 cases (sign test p=0.003), for a mean within-bar advantage of +1.00pts to entering at the midpoint rather than the close. **This is a small-sample (n=14), single-year, Discovery-phase observation, not a validated result** — it does not reopen Hypothesis O (the underlying RSI-reversal signal itself still fails to clear the unconditional baseline at close-confirmed entry across the full 2020-2023 trial) and is far too thin a sample to pre-register as its own hypothesis without independent replication on a larger set. What it does show, honestly: unlike the first, generic intracandle check (`INTRACANDLE_ENTRY_EVIDENCE_GATHERING.md`, 25,918 bars, clear net-negative result from a 19% false-start rate), restricting to the specific bars where a real signal had just fired does not show the same clear negative pattern — the direction is suggestively favorable to earlier entry, but the sample is far too small (14 signals in one year) to call this evidence of a real, exploitable timing edge.

## Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. Sample size (14 matched signals) is small relative to Hypothesis O's own full 2020-2023 trial (37th of 45 declared trials, 8 remaining at the time) because it is restricted to the single year MBO data covers, minus roll-transition exclusions — this is a real, disclosed power limitation, not a hidden one. If a currently-undiscovered signal with a materially larger 2020 firing count is ever found, this same within-bar CLOSE-vs-INTRABAR comparison is a reusable, honest way to check its own execution timing before pre-registering an entry-timing variant.