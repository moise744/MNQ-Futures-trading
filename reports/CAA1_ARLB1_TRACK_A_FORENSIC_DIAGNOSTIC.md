# MNQ_CAA1 and XAUUSD_ARLB1 — Track A Forensic Diagnostic

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.233)
**Status:** Owner-directed (2026-09-08), Track A of a two-track directive: "diagnose the existing candidates without modifying them." **Both candidates' registered specifications are completely frozen and unchanged in this report.** Every event population analyzed below is reconstructed using the exact, unmodified causal functions in `engine/live_signals.py` (`find_absorption_tests_causal`, `mnq_caa1_causal_vol_threshold`, `mnq_caa1_causal_orange_threshold`, `find_breakouts`, `build_labeled`, `xauusd_arlb1_causal_asian_threshold`) — no threshold, stop, horizon, or filter value was changed anywhere in producing this report, and no new filter or rule is proposed or adopted here. A sanity check against each candidate's own already-published simulation confirms exact agreement (MNQ: n=459, $5,636.00; XAU: n=861, $5,089.80). Every claim below is labeled by kind per Part VI's own five-category standard.

**Scope note on XAU/USD's own "unfiltered" comparison population**: to give an apples-to-apples comparison against the filtered population, the unfiltered table below spans the SAME 2020–2026 YTD window as the filtered one (n=2,119) — this is NOT the same population as the previously-published "XAUUSD_ARLB1 base" figures in the economic viability analysis (v22.232), which covered 2020–2025 only (n=1,934). Both are legitimate, non-overlapping-in-purpose views; they are not interchangeable and are not conflated below.

---

## Q1 — Why is expectancy so small despite statistical robustness?

**Statistical evidence + reasonable hypothesis.** Both candidates' own gross, pre-cost edge per trade is genuinely tiny relative to the instrument's own typical price scale: MNQ_CAA1's own gross edge is 4.44 points on an index trading in the 15,000–25,000 range (roughly 2 basis points); XAUUSD_ARLB1's own gross edge is 1.03 points on gold trading in the $1,500–4,000 range (also roughly 2–5 basis points depending on the period). This is fully consistent with the theoretical account this program has already built up from Bouchaud et al.'s own "asymmetric dynamical liquidity" framework (RESEARCH_RULES.md v22.0's own synthesis): a naive, publicly-detectable directional pattern is exactly the kind of signal competitive, adaptive liquidity provision exists to price down toward the cost floor. Statistical robustness (a real, replicated, two-gate-passing, CPCV-clean signal) and economic materiality (a large edge relative to costs) are genuinely different properties — this program has repeatedly found the former without the latter (e.g. v22.57's own hourly-mark reversal: exceptionally well-replicated statistically, REJECTED on realistic costs). `MNQ_CAA1` and `XAUUSD_ARLB1` are the two candidates that cleared BOTH bars, but only barely on the economic side — a small gross edge was always the expected shape for a survivor of this program's own cost-filtering process, not an anomaly.

## Q2/Q3 — What distinguishes the top 5% of trades, and are they structural or plausibly luck?

**Statistical evidence**, from `mnq_caa1_forensic_trade_features.csv` / `xauusd_arlb1_forensic_trade_features.csv`.

**MNQ_CAA1** (filtered; n_top=22, n_rest=437): top trades show a dramatically MORE FAVORABLE excursion shape, not a luckier survival of a bad one — mean MAE is far SMALLER for top trades (3.4pt) than for the rest (26.9pt), while mean MFE is far LARGER (137.4pt vs 30.3pt). The MFE/MAE ratio for top trades is 26.4 vs 4.7 for the rest. Time-to-MFE is longer for top trades (12.4min vs 8.1min) — the big winners take longer within the 15-minute window to fully develop, consistent with a genuine, unfolding continuation rather than an instantaneous spike.

**XAUUSD_ARLB1** (filtered; n_top=43, n_rest=818): the distinguishing feature is different — top trades occur on breakouts that travel much FARTHER beyond the Asian range before the fade entry (32.4pt vs 10.2pt) and show much larger MFE (22.9pt vs 3.7pt), while MAE is comparable to the rest (2.5pt vs 3.4pt, not the dramatic gap seen for MNQ). Time-to-MFE is far longer (50.0min vs 30.4min out of the 60-minute window) — big winners are genuine, slow-building, most-of-the-hour reversals, not quick snaps.

**Interpretation (reasonable hypothesis, not a new statistical test)**: for both candidates, the evidence leans toward "structurally consistent with the mechanism working exceptionally well" rather than "an unrelated random shock riding along a lucky entry" — the top trades show the SAME favorable-excursion signature as the median trade, just larger and taking longer to fully resolve, not a qualitatively different (e.g., large-MAE-survived) shape. This is disclosed as the honest reading of the excursion data, not a formal test of "luck vs. structure," which this data cannot fully settle on its own.

**A disclosed tension worth flagging, explicitly NOT acted on**: for `XAUUSD_ARLB1`, top winners (even within the already-NARROW-filtered population) skew toward the wider end of that population's own Asian-range distribution (mean 4.47pt vs the rest's own 1.99pt) — a genuine, mildly counter-intuitive nuance in a variable this program has already tested and closed as a filter (v22.208-209). Per the owner's own explicit instruction, this is recorded as a diagnostic observation only — it is NOT retested, NOT incorporated into `XAUUSD_ARLB1`, and would require its own fresh, independently pre-registered hypothesis if pursued later.

## Q4 — Is profit concentration stable across periods, or driven by particular years/regimes?

**Statistical evidence.** The concentration is a persistent, EVERY-YEAR structural property of both mechanisms, not a one-off artifact of a single anomalous year:

| | MNQ_CAA1 filtered | XAUUSD_ARLB1 filtered (2020-2026) |
|---|---|---|
| Years where top-5%-of-that-year's-own-trades exceed 100% of that year's own total | 4 of 6 | 5 of 7 |

In nearly every individual year, that year's own top handful of trades account for MORE than its own full-year total — meaning the remaining ~95% of that year's own trades were collectively flat-to-negative within the SAME year, not just in aggregate. This is a right-skewed, "long-volatility"-shaped payoff structure that repeats every year, not a fluke concentrated in one period.

**A separate, genuinely important finding for `XAUUSD_ARLB1` specifically**: 81% of its own unfiltered top-5% trades (85 of 105) fall in 2025-2026 — the two most recent years. Whether this reflects a genuinely strengthening edge (e.g. a structurally more trending/volatile gold regime), pure variance in a small tail-driven sample, or something else cannot be determined from this data alone — disclosed honestly as an open question, not resolved here, and explicitly not a reason to weight recent data more heavily in any existing test (which would itself be a form of post-hoc data selection this program's own discipline forbids).

## Q5 — How does expectancy vary across volatility, range, trend, time-of-day, and weekday? (diagnostic only — no filter proposed)

**Statistical evidence, explicitly descriptive.** Selected results, unfiltered population, both candidates:

**MNQ_CAA1**: mean $/trade by activity-clustering-ratio tercile — low 8.51, mid 5.38, high 3.73 (a real, monotonic gradient: calmer activity conditions produce better outcomes, echoing but not re-testing the already-closed v22.19 clustering-ratio conditioning attempt). By distance-to-level (how close within tolerance the test came) — low 1.79, mid 7.23, high 8.60 (tests that approach but don't graze the exact level perform better than ones that touch it almost exactly). By weekday — a real spread (Tuesday 8.52 best, Wednesday 2.90 worst) without an extreme outlier. By hour — RTH open (9am ET) dominates event count (727 of 1,362) at a modest 3.69 mean; a handful of other hours show higher means on far smaller samples (13:00 ET, n=47, mean 24.29; 16:00 ET, n=5, mean 152.00 — too few observations to be meaningful on their own).

**XAUUSD_ARLB1**: mean $/trade by Asian-range-size tercile — low 5.46, mid 4.03, high 10.49 (the HIGH tercile shows the best raw mean — a genuine tension with the already-established, significance-tested finding that the NARROW tercile carries the more RELIABLE effect, v22.208; the divergence is consistent with §Q4's own concentration finding — a raw mean is far more outlier-sensitive than a block-bootstrap significance test on signed returns, and this is disclosed as exactly that kind of divergence, not a contradiction of the already-closed filter result). By breakout distance — a strikingly clean, monotonic gradient: low 0.11, mid 4.39, high 15.48 — breakouts that travel farther before the fade entry are systematically more profitable. By weekday — Tuesday best (11.89), Friday worst (3.94). By London-local hour — hour 8 (the London open, 1,801 of 2,119 events) mean 6.76; other hours show small, low-sample, inconsistent means (hour 12, n=50, mean −4.83).

**None of these breakdowns is proposed as a new filter or incorporated into either candidate.** They are recorded here as descriptive context, per the owner's own explicit instruction that any potentially useful new condition discovered this way must be treated as a separate, freshly pre-registered hypothesis, never silently folded into `MNQ_CAA1` or `XAUUSD_ARLB1`.

## Q6/Q7 — Cost consumption and required execution quality (statistical evidence, consolidating and extending v22.232)

| | MNQ_CAA1 filtered | XAUUSD_ARLB1 filtered |
|---|---|---|
| Gross edge/trade | 4.44pt ($8.87) | 1.03pt ($10.28) |
| Cost/trade | 1.5pt ($3.00, disclosed assumption) | 0.44pt ($4.37, real historical spread) |
| Net edge/trade | — ($12.28 mean, see note) | 0.59pt ($5.91) |
| Cost as % of gross | 19.6% | 42.5% |
| Breakeven cost (mean net = 0) | 7.64pt | n/a (see Q8) |

*(MNQ's own per-trade mean net of $12.28 reflects the full stop/cost-inclusive simulation, not simply gross-minus-1.5pt, since the catastrophic stop and cost interact; the gross-vs-net comparison above isolates the pure cost effect.)*

**Required execution quality, stated concretely**: `MNQ_CAA1` can tolerate round-turn costs up to roughly 5x its own current 1.5-point disclosed assumption before the mean trade breaks even — meaningful headroom. `XAUUSD_ARLB1` has no comparable headroom once its own real spread is already paid — see Q8.

## Q8 — Why is XAUUSD_ARLB1 so sensitive to slippage, and is the fragility inherent?

**Statistical evidence — yes, the fragility is inherent to the mechanism's own economics, not an execution-engineering shortfall.** Decomposing the filtered population's own average trade: gross edge $10.28/trade; the corpus's own REAL historical spread already consumes $4.37 of that (42.5%); the resulting net edge is $5.91/trade — only 1.35x the size of the spread that was already crossed to earn it. **Any additional execution cost of similar or greater magnitude than the spread itself (already shown at v22.105/v22.232 to be as little as $0.75/trade) necessarily dominates the remaining edge**, because the edge and the transaction cost required to capture it are the same order of magnitude. This is a structural property of the mechanism (a small, real price-level dislocation captured against a real, non-trivial spread), not a fixable parameter or an underestimated cost assumption — no re-tuning of stops, horizons, or thresholds could change this ratio without altering the registered hypothesis itself, which this report does not do.

## Q9 — Is the 1%-risk sizing convention itself making the ROI look unattractive? (diagnostic only — primary convention held unchanged)

**Statistical evidence.** The primary convention (1% of equity risked against the single worst historically-observed trade) is retained unchanged as the reported figure throughout this program's own record. Tested here, for diagnostic purposes only, against three alternative — equally reasonable — sizing bases:

| Basis | MNQ_CAA1 filtered ROI | XAUUSD_ARLB1 filtered ROI |
|---|---|---|
| **1% vs. worst observed trade (PRIMARY, unchanged)** | **2.63%/yr** | **3.44%/yr** |
| 1% vs. 95th-percentile MAE | 6.31%/yr | 7.19%/yr |
| 1% vs. 99th-percentile MAE | 3.80%/yr | 3.38%/yr |
| 1% vs. the fixed catastrophic-stop distance itself | 1.70%/yr | 3.57%/yr |

**Direct answer: yes, a meaningful part of the "unattractive" reading is attributable to the specific sizing basis chosen, not purely to the underlying strategy.** Sizing against the single worst historical trade (an extreme tail event, observed only once in 6+ years) is a genuinely conservative choice; sizing against the 95th percentile of the MAE distribution instead — a common, defensible convention — very roughly doubles the reported ROI for both candidates (2.63%→6.31% for MNQ; 3.44%→7.19% for XAU). **This does not mean the true return is "really" 6-7%/year** — it means the headline 2.6-3.4% figure is itself a function of a specific, conservative risk-sizing choice, and a materially less conservative but still reasonable choice paints a meaningfully different picture. Both figures are honestly reportable; the primary convention is retained unchanged for all other comparisons in this program's own record, exactly as instructed.

## Q10 — Separating statistical validity, economic expectancy, execution robustness, scalability, and capital efficiency

| Dimension | MNQ_CAA1 (filtered) | XAUUSD_ARLB1 (filtered) |
|---|---|---|
| **Statistical validity** | Two-gate pass, 6/6-year sign-consistency, 12/12-cell parameter robustness, causal-threshold-verified, live-code parity-tested. Strong. | Two-gate pass, 6/6-year sign-consistency, 18/18-cell parameter robustness, causal-threshold-verified, decisively confirmed on a genuine new 2026 holdout. Strong — arguably the program's own cleanest record. |
| **Economic expectancy** | Small but real: PF 1.52, expectancy $12.28/trade, breakeven cost 7.64pt (5x current assumption). Modest, not thin to the point of fragility. | Small and fragile: PF 1.38, expectancy $5.91/trade, net edge only 1.35x the real spread already paid. Modest and thin. |
| **Execution robustness** | Comfortable cost headroom (§Q6/Q7); no live feed tested yet. | Directly fragile to slippage (§Q8) — the single most consequential open risk for this candidate. |
| **Scalability / capacity** | Low trade frequency, small notional per contract relative to MNQ futures' own liquidity — capacity very unlikely to bind (engineering judgment, v22.232 §10). | Same conclusion, same caveat — capacity very unlikely to bind; the binding constraint is execution QUALITY (spread/slippage), not market DEPTH. |
| **Capital efficiency (ROI)** | 2.63%/yr primary; 6.31%/yr under a less conservative sizing basis (§Q9). Scaling changes neither figure's own ratio. | 3.44%/yr primary; 7.19%/yr under a less conservative sizing basis. Scaling changes neither figure's own ratio. |

**These five dimensions are genuinely separable, and both candidates now score differently across them** — `MNQ_CAA1` is the more economically robust of the two (better cost headroom, no comparable slippage cliff, more balanced concentration); `XAUUSD_ARLB1` has the cleaner statistical record but the more fragile economics. Neither candidate's own classification changes as a result of this report (both remain PROMISING/EXPLORATORY); both remain completely frozen, exactly as instructed.

---

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — forensic diagnostic on already-registered, frozen trials; no rule, threshold, stop, or filter was modified for either candidate in producing this report.
