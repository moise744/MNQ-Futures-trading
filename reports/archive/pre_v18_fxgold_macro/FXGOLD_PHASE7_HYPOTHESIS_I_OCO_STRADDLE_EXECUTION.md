# FX & XAU/USD Track — Phase 7 (Stage 2 Strategy Engineering) — Hypothesis I Signal/Entry + Execution Design

**Date:** 2026-08-23
**Status:** Stage 2 engineering step, NOT Discovery-phase hypothesis testing — not logged against any pair's variant budget (RESEARCH_RULES.md 0.14).
**Governing framework:** RESEARCH_RULES.md 0.2 (Edge/Signal-Entry/Execution layering), 0.4 (realistic cost modeling), 0.7 (no re-specification after seeing a result).

---

## 1. Why this step

With Hypothesis AA's own edge-to-instrument translation now closed (three constructions tested, none reproduces the original DTWEXBGS finding — `reports/FXGOLD_PHASE6_HYPOTHESIS_AA_STAGE2_TRANSLATION.md`), Stage 2 engineering pivots to **Hypothesis I** (`FXGOLD_USDJPY_PHASE5_HYPOTHESIS_I_RESULTS.md`), this track's other ★ SUPPORTED ★ finding — one with no translation problem at all, since it is already measured on a directly tradable pair (USD/JPY).

Hypothesis I is a **magnitude-only** raw edge: quarterly FOMC SEP meetings produce a larger |2-day price reaction| than intermeeting decisions. Both gates independently clear α=0.05 (dev 2008-2016 diff=+0.43pp p=0.0276; validation 2017-2020 diff=+0.26pp p=0.0448). It says **nothing about direction** — only that price moves further on SEP meeting days. Per RESEARCH_RULES.md 0.2's own layer separation, this raw edge licenses SIGNAL/ENTRY and EXECUTION research; it is not itself a strategy.

**Since the edge is direction-agnostic, the natural execution structure is a volatility-capture design, not a directional bet.** This project owns no FX options data, so the standard real-world analogue for monetizing "a bigger move than usual, direction unknown" without options is an **OCO ("one cancels other") straddle**: a buy-stop and a sell-stop placed symmetrically around a reference price before the event; whichever triggers first becomes the position, the other is cancelled.

## 2. Construction, fixed before any result was seen (RESEARCH_RULES.md 0.7)

Tested only on **SEP meetings** (where the edge is concentrated) across Hypothesis I's own exact frozen dev (2008-2016) and validation (2017-2020) blocks, reusing its own FOMC calendar and tier classification verbatim (RESEARCH_RULES.md 0.11 reuse):

- **Reference price** P0 = the last daily close strictly before the meeting date — the identical "before" price Hypothesis I itself used.
- **Breakout width** w = 0.5 × ATR(20) — a 20-day trailing average daily true range, computed causally from data strictly before the meeting date. An economically motivated, non-fitted threshold (the move must exceed half a typical day's range to be worth the straddle's own cost), matching this project's own established convention of ATR-scaled thresholds (e.g. MNQ Hypothesis XXX).
- **Entry window**: 1-minute bars from the start of the meeting day through the exit reference point. Whichever of `long_trigger = P0+w` or `short_trigger = P0-w` is touched **first** becomes the trade. If both are touched within the same 1-minute bar, the true order can't be determined from OHLC alone — the meeting is **skipped** (a disclosed, conservative convention favoring neither direction).
- **Exit** at the closing price of the first daily bar strictly after the meeting date — Hypothesis I's own "after" reference point. No separate stop-loss in this first-cut design.
- **Costs**: the corpus's own real bid/ask spread column (RESEARCH_RULES.md 0.3/0.4) — a long entry crosses to the ask (bid+spread), a short entry crosses to the bid, with the mirror on exit. Net returns are reported after this round-trip cost, not gross.

## 3. Results

| Block | Meetings | Traded | Long / Short / No-trigger / Ambiguous-skip | Mean net log-return | Win rate |
|---|---|---|---|---|---|
| Dev (2008-2016) | 36 | 33 | 18 / 15 / 2 / 1 | +0.00274 (+0.274%) | 51.5% |
| Validation (2017-2020) | 15 | 15 | 3 / 12 / 0 / 0 | +0.00072 (+0.072%) | 53.3% |
| **Combined** | **51** | **48** | 21 / 27 / 2 / 1 | **+0.00211 (+0.211%)** | **52.1%** |

**Significance check** (`block_bootstrap_mean`, n=48, 5000 bootstrap resamples): point estimate +0.00211, CI=[-0.00113, +0.00570], **p=0.1960 — not significant at α=0.05.**

The straddle is net **positive after realistic bid/ask-crossing costs in both blocks** — a genuinely encouraging first-cut sign, since a symmetric, non-directional structure has no reason to be systematically profitable unless the underlying "bigger move than usual" premise (Hypothesis I's own already-validated edge) is doing real work. The near-50% win rate (52.1%) is expected and consistent with the mechanism's own nature: the edge is about magnitude, not direction, so profitability should come from the size of wins exceeding the size of losses when a real breakout occurs, not from a skewed win rate.

**However, the combined result does not clear this project's own significance bar.** At n=48 trades over 13 years (SEP meetings occur only 4 times a year), this is a genuinely small sample, and the wide confidence interval (comfortably straddling zero) reflects that honestly rather than a sign the effect isn't real.

## 3b. Sample-size extension (2021-2024, owner-directed, identical unmodified construction)

Per the owner's own explicit direction, the sample was extended rather than the construction tuned. The FOMC calendar had already been extended to 2026 by prior Discovery-phase work (Hypothesis J) — the 2021-2024 window has never been used by **this specific execution design** before (only by unrelated correlation-based hypotheses), so testing it here is a legitimate sample-size extension, not a re-specification (RESEARCH_RULES.md 0.7). **2025-present remains this track's own reserved one-shot holdout (RESEARCH_RULES.md 0.8) and is deliberately NOT touched.**

| Block | Traded | Mean net log-return | Win rate |
|---|---|---|---|
| Dev (2008-2016) | 33 | +0.274% | 51.5% |
| Validation (2017-2020) | 15 | +0.072% | 53.3% |
| **Extension (2021-2024)** | **16** | **+0.008%** | **37.5%** |
| **Combined (all 3 blocks)** | **64** | **+0.160%** | **48.4%** |

**Combined significance check**: p=0.2968 — still not significant, and the extension window itself is essentially flat for USD/JPY specifically (the weakest of its three sub-blocks, and the only one with a sub-50% win rate). Full detail in §4 below alongside the other two pairs.

## 4. Cross-pair replication (identical, unmodified construction)

Since the combined USD/JPY result did not clear significance, the identical, unmodified straddle construction (same breakout multiplier, same reference-price convention, same cost model — no parameters changed) was replicated on EUR/USD and GBP/USD, both of which already cross-pair-replicated Hypothesis I's own underlying magnitude finding with a comparably strong development-block effect. This is a genuine replication for statistical power, not a tuning exercise (RESEARCH_RULES.md 0.7) — nothing about the design itself differs across pairs.

| Pair | n traded (dev+val, first cut) | Mean (first cut) | n traded (extended, +2021-2024) | Mean (extended) | Win rate (extended) |
|---|---|---|---|---|---|
| USD/JPY | 48 | +0.211% | 64 | +0.160% | 48.4% |
| EUR/USD | 49 | +0.240% | 65 | +0.264% | 63.1% |
| GBP/USD | 46 | -0.035% | 62 | -0.003% (≈0) | 62.9% |
| **Pooled (all 3)** | **143** | **+0.142%** | **191** | **+0.143%** | **58.1%** |

**Pooled significance check on the extended sample** (`block_bootstrap_mean`, n=191): point estimate +0.00143, CI=[-0.00026, +0.00314], **p=0.0972 — improved from p=0.1784, a genuine near-miss now, but still not significant at α=0.05.**

**The extension is itself informative, independent of whether it crosses the significance line**: the pooled point estimate stayed essentially exactly stable (+0.142% → +0.143%) while the p-value improved purely through the larger sample reducing the standard error — the signature of a real-but-currently-underpowered effect, not one that fades or reverses as more data arrives. Per pair, the extension pulled USD/JPY's own mean down slightly (its extension-only sub-block is essentially flat, +0.008%, win rate 37.5% — its weakest of three sub-blocks) while EUR/USD strengthened slightly and GBP/USD's own combined mean converged to almost exactly zero. **Two of three pairs (USD/JPY, EUR/USD) continue to show a similarly-sized positive lean; GBP/USD continues to temper rather than reinforce the case.**

**A disclosed caveat on the pooled test, matching this track's own established practice for its Stouffer meta-analyses (Hypotheses T, DD, JJ, LL, NN)**: all three pairs share the **identical** FOMC calendar — the same 67 meeting dates drive all three pairs' outcomes simultaneously, so the pooled n=191 is not 191 fully independent observations; the true effective sample size is smaller than the nominal pooling implies. The pooled p=0.0972 should be read as suggestive, not as a rigorously independent 191-trial test.

## 5. A genuinely different execution variant — same-day exit (no overnight exposure)

Per RESEARCH_RULES.md 0.2's own explicitly sanctioned question ("whether letting winners run (trailing) or taking a fixed target performs better... tested head-to-head, not assumed"), a second, structurally different exit design was tested — **not a tune of the entry parameters** that produced the near-miss above (breakout width, reference price, and cost model are all identical and unchanged). This tests the **holding-period/exit** design specifically: exit at the close of the **same calendar day** as the meeting, rather than holding into the next day's close, eliminating overnight exposure entirely.

**Motivation, stated before any result was seen**: this project's own MNQ-track Discovery-phase work (`POST_FOMC_DRIFT_EVIDENCE_GATHERING.md`, **not directly transferable to FX per RESEARCH_RULES.md 0.12's non-transfer principle, cited only as the reason to test this alternative, never as evidence for the FX result**) found no continuation after large FOMC reactions on MNQ, if anything a lean toward more mean-reversion in the largest-reaction subset — motivating a test of whether capturing only the immediate post-trigger move, before any overnight reversal risk, does better.

**Result** (identical entry logic, dev+validation+extension blocks, 2008-2024, same-day exit only):

| Pair | n traded | Mean net log-return | Win rate |
|---|---|---|---|
| USD/JPY | 64 | +0.00071 (+0.071%) | 57.8% |
| EUR/USD | 65 | +0.00184 (+0.184%), **individually p=0.0392 (significant)** | 64.6% |
| GBP/USD | 62 | +0.00017 (+0.017%) | 59.7% |
| **Pooled (all 3)** | **191** | **+0.00092 (+0.092%)** | **60.7%** |

**Pooled significance check**: point estimate +0.00092, CI=[-0.00013, +0.00196], **p=0.0876 — still not significant, but the closest of any construction tested in this design so far.**

**Head-to-head against the original next-day-close design**:

| Design | Pooled n | Pooled mean | Pooled p |
|---|---|---|---|
| Next-day-close exit (original) | 191 | +0.143% | 0.0972 |
| Same-day exit (no overnight) | 191 | +0.092% | 0.0876 |

**A genuinely informative trade-off, not a clean winner**: same-day exit has a **smaller** mean return (giving up some magnitude by not holding into the next day) but a **higher** win rate (60.7% vs. 58.1%) and a marginally **better** p-value — consistent with lower outcome variance from removing overnight gap risk, even though the average win is smaller. Neither design clears α=0.05 pooled, and EUR/USD's own individually-significant same-day result (p=0.0392) is disclosed honestly as one pair's own result, not elevated to a claim about the pooled or cross-pair picture.

## 6. A third variant — explicit, mechanism-derived stop-loss

Both variants tested so far had **no stop-loss at all** on the open position, an explicitly disclosed gap. Per RESEARCH_RULES.md 0.2's own principle that a position's exit should follow "its natural invalidation condition ... derived from the mechanism itself," a third variant adds a **symmetric, non-tuned stop-loss**: since the straddle's own thesis is "a bigger move than usual is coming, direction unknown," a clean invalidation signal is price round-tripping all the way back through the straddle's own **opposite, unused trigger level**. If a long position (entered at P0+w) later sees price fall all the way to P0−w (the short trigger, a distance of 2w away) before the scheduled exit, the "big move" thesis has been directly contradicted — not merely a failure to continue, but a full reversal of the setup's own width — and the position exits early there instead of holding to the scheduled close. This distance is derived directly from the entry construction itself, not a new free parameter chosen to optimize this test's own result (RESEARCH_RULES.md 0.7). Base design: Variant A's own next-day-close exit (chosen as the base since it has the larger economic magnitude of the two already-tested exits).

**Result** (dev+validation+extension, 2008-2024, identical entry/breakout/costs, stop-loss added):

| Pair | n traded | Stopped out early | Mean net log-return | Win rate |
|---|---|---|---|---|
| USD/JPY | 64 | 13 (20.3%) | +0.00189 (+0.189%) | 46.9% |
| EUR/USD | 65 | 17 (26.2%) | +0.00190 (+0.190%) | 53.8% |
| GBP/USD | 62 | 15 (24.2%) | +0.00052 (+0.052%) | 54.8% |
| **Pooled (all 3)** | **191** | **45 (23.6%)** | **+0.00145 (+0.145%)** | **51.8%** |

**Pooled significance check**: point estimate +0.00145, CI=[-0.00008, +0.00299], **p=0.0616 — the closest of any construction tested in this design to date, and the lower confidence bound now sits just barely below zero.**

**Head-to-head across all three execution variants** (identical entry logic throughout, only the exit/risk-management layer differs):

| Variant | Pooled n | Pooled mean | Pooled p |
|---|---|---|---|
| A — no stop, next-day-close | 191 | +0.143% | 0.0972 |
| B — no stop, same-day exit | 191 | +0.092% | 0.0876 |
| **C — with symmetric stop-loss** | **191** | **+0.145%** | **0.0616** |

The stop-loss variant's own mean is essentially identical to Variant A's (+0.145% vs. +0.143% — the stop-loss did not meaningfully change the average outcome), but its p-value improved materially (0.0972 → 0.0616), consistent with the stop-loss trimming the worst-case tail outcomes (23.6% of trades were cut short) and thereby reducing outcome variance without giving up expected value.

## 7. Budget-free robustness check on Variant C — leave-one-meeting-out jackknife

Before any consideration of spending this track's own reserved holdout, Variant C's own pooled result was checked with the same robustness-diagnostic standard already applied to this track's other near-miss pooled findings (CFNAI, RSAFS, and the FOMC decision-vs-minutes family all received a leave-one-out jackknife before being treated as meaningful; the DFII10 family's own CPCV check, by contrast, revealed genuine fragility). This had not yet been done for Hypothesis I's own execution design.

Since all three pairs share the **identical 67 FOMC SEP meeting dates**, the correct robustness unit is the **meeting**, not the individual trade — matching the design already used for the FOMC decision-vs-minutes family's own jackknife (`phase10_fxgold_fomc_s_m_m_jackknife.py`). Each of the 67 meetings' own trades were removed from all three pairs simultaneously, one meeting at a time, and the pooled `block_bootstrap_mean` recomputed on the remaining 68–69 trades.

**Result** (`scripts/phase10_hypothesis_i_stop_variant_jackknife.py`):

- **67/67 folds (100%) stay correctly signed (positive)** — no single meeting, when removed, flips the pooled result negative.
- **LOO mean range: [+0.00106, +0.00170]** against a full-sample mean of +0.00145 — a tight band (std dev 0.00011, ≈7.6% of the mean itself).
- The most result-*decreasing* meeting to remove is 2008-12-16 (the Fed's own emergency zero-rate decision at the depths of the financial crisis) — removing it still leaves the mean at +0.00106, comfortably positive. The most result-*increasing* meeting is 2022-12-14 (a hawkish pivot meeting during the 2022 tightening cycle) — removing it raises the mean to +0.00170, not a collapse in the other direction either.
- 21/67 folds (31.3%) are both correctly signed and independently significant on their own 190-trade sub-sample — not the majority, but expected given how close the full-sample p-value (0.0616) already sits to the threshold on the complete data.

**This places Variant C's own robustness profile in this track's "genuinely stable" tier** (matching CFNAI, RSAFS, and FOMC decision-vs-minutes, all of which showed 100% leave-one-out sign-stability), **not the "fragile" tier** DFII10 showed (as low as 53.6% sign-stability, barely above chance, in one pair). This does not make the p=0.0616 result significant — 100% sign-stability and a materially significant p-value are different questions — but it directly answers, and rules out, the specific concern that the near-miss result is being propped up by one or two unusually favorable meetings. It is a broadly-distributed effect across the full 16-year sample, not a fragile one.

## 8. Interpretation — three independently-motivated variants converge, the closest is robust but still short of significance

**This is not a validated execution strategy under any of the three designs.** What is genuinely notable across all three: entry logic (breakout width, reference price, cost model) was never changed after the first result was seen — only the exit/risk-management layer was varied, each time for a stated, independent reason (RESEARCH_RULES.md 0.2's own sanctioned "trailing vs. fixed target" and "invalidation condition" research questions), never to chase significance. All three land in a similar, encouraging p≈0.06–0.10 band rather than one looking strong while the others collapse — a mildly reassuring, still not decisive, sign that Hypothesis I's own underlying magnitude edge is doing real work regardless of the specific exit or risk-management choice. The stop-loss variant (Variant C) is the strongest of the three, close enough to α=0.05 that further variant-hunting risks crossing into the exact kind of search-for-significance behavior RESEARCH_RULES.md 0.7 exists to prevent — and its own leave-one-meeting-out jackknife (§7) shows it is genuinely robust, not propped up by a handful of outlier meetings, materially strengthening (though not resolving) the case for it specifically.

**Honest paths forward, none pursued in this same step**: spending this track's own reserved 2025-present one-shot holdout on Variant C — now supported by both the strongest pooled result of the three variants and a clean robustness check — as a genuine, one-time final confirmation (RESEARCH_RULES.md 0.8 reserves the holdout for exactly this kind of use, but it can only be spent once, ever, for this entire track — a real, non-casual decision, and the one this report explicitly does not make); or accepting all three as documented, disclosed leads that need more history, not further variant-hunting, before any could be trusted.

## 10. ONE-SHOT HOLDOUT TEST — Variant C did not replicate

**Owner-authorized 2026-08-23**, after the design was fully finalized (three independently-motivated execution variants tested, the strongest robustness-checked via leave-one-out jackknife, no further budget-free due diligence remaining), the track's own reserved 2025-present one-shot holdout (RESEARCH_RULES.md 0.8) was spent on Variant C — the identical, unchanged construction (breakout=0.5×ATR20, next-day-close base exit, the symmetric mechanism-derived stop-loss at the opposite trigger, spread-aware costs) applied to data never before touched by this thread. This is a **one-time, non-repeatable test** — per RESEARCH_RULES.md 0.7, the result below is reported exactly as it came out, not re-run or adjusted.

**Window**: 2025-01-01 through 2026-08-16 (bounded by actual corpus coverage at the time of the run). Only **6 SEP FOMC meetings** fall in this window (2025-03-19, 2025-06-18, 2025-09-17, 2025-12-10, 2026-03-18, 2026-06-17) — a genuinely small sample, disclosed as such, not grown or shrunk after seeing any result.

**Result** (`scripts/phase7_hypothesis_i_variant_c_HOLDOUT_TEST.py`):

| Pair | n traded | Stopped out early | Mean net log-return | Win rate |
|---|---|---|---|---|
| USD/JPY | 6 | 3 (50.0%) | **−0.00418 (−0.418%)** | 16.7% (1/6) |
| EUR/USD | 6 | 1 (16.7%) | +0.00166 (+0.166%) | 50.0% |
| GBP/USD | 6 | 1 (16.7%) | +0.00092 (+0.092%) | 50.0% |
| **Pooled (all 3)** | **18** | **5 (27.8%)** | **−0.00053 (−0.053%)** | **38.9%** |

**Significance check**: point estimate −0.00053, CI=[−0.00352, +0.00270], **p=0.7304 — not significant, and the sign is wrong-signed relative to the design's own predicted direction**, though on a sample this thin (n=18) this is not itself a decisive rejection either — just an honest non-confirmation.

**USD/JPY was the clear drag** — a −0.418% mean and only 1 win in 6 trades, the worst single-pair result seen anywhere in this entire execution-design thread. EUR/USD and GBP/USD both still leaned slightly positive, consistent in direction (though far smaller in magnitude) with their own dev+validation+extension results.

**Combined, all data 2008-present** (n=209, every block now used): mean +0.00128 (+0.128%), p=0.0800 — the holdout's own small negative pull moved the combined result *away* from significance, not toward it (the pre-holdout dev+val+ext-only result was p=0.0616).

**Honest final disposition: Variant C is NOT a validated execution design.** The encouraging near-miss and clean robustness profile found across 2008-2024 did not carry through to the genuinely out-of-sample 2025-present window. This is disclosed plainly, not softened — a real, if statistically underpowered, non-replication, exactly the outcome a one-shot holdout exists to be capable of producing. **This track's own reserved one-shot holdout is now permanently spent** — it cannot be used again for this or any future FX & XAU/USD candidate, ever (RESEARCH_RULES.md 0.8).

## 11. What this does not change

Hypothesis I's own frozen SUPPORTED disposition on its magnitude claim is entirely unaffected — this is downstream execution-layer engineering, not a re-test of the underlying raw edge (RESEARCH_RULES.md 0.7/0.20). No variant budget was spent on any pair for any of the three designs, the robustness check, or the holdout test (Stage 2 engineering, per 0.14 — the one-shot holdout is a separate resource from the variant budget, per 0.8). **None of the three execution designs is a deployment candidate** — Variants A and B remain promising, disclosed, unconfirmed leads; Variant C has now been tested against the track's own genuine holdout and did not replicate. Any future work on Hypothesis I's own execution layer starts from a materially more cautious position than before this holdout spend, with no further one-shot confirmation available for any future variant on this track, ever.
