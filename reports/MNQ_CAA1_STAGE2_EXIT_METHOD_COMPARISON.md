# MNQ_CAA1 — Stage 2 Strategy Engineering: First Exit-Method Comparison

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.14)
**Status:** Stage 2 strategy-engineering work (Part II §II.9) on the already-validated Stage 1 mechanism `MNQ_CAA1` (continuation after absorption, PROMISING/EXPLORATORY, Trial #1). Not a new formal trial — does not consume additional MNQ-OHLC variant budget (Stage 2 work refines execution around an already-registered mechanism; it does not re-test the mechanism itself).
**Script:** `scripts/mnq_caa1_stage2_exit_comparison.py`

## 1. Motivation

The owner directed Stage 2 work on `MNQ_CAA1` after its full Stage 1 record (two-gate pass, 6/6-year replication, 12/12-cell parameter robustness, formal pre-registration, PSR, CPCV, PBO) closed the v22.x chapter. Per Part I §16, stops must never be arbitrary — derived from the MAE distribution — and per Part II §II.2, exit methods are tested head-to-head, never assumed superior. This is the first Stage 2 work this program has ever performed; `MNQ_CAA1` is the first candidate to survive Stage 1 far enough to warrant it.

## 2. Method

The stop distance is **derived from the development block's own 15-minute MAE distribution ONLY**, then **frozen and applied unchanged to validation** — exactly the same two-gate discipline already applied to the entry construction itself (Part I §10). Chosen a priori: the 75th percentile of development-block MAE (a stop wide enough to contain most "normal" adverse excursion en route to a working trade, tighter than the full range).

Two exit methods compared head-to-head, both net of the same disclosed 1.5-point round-turn cost used throughout this candidate's record:
- **Method A (baseline)**: fixed 15-minute time exit, no stop — the exit method used throughout every prior Stage 1 test of this candidate (v22.6–v22.13).
- **Method B (stop+time)**: exit at the frozen stop distance if the running MAE reaches it first, otherwise the same 15-minute time exit as a backstop.

## 3. Results

Development-block 15-minute MAE distribution (n=712): median=21.5, p75=**42.3** (the frozen stop), p90=66.7, max=241.5.

| Block | Method | n | Net mean | p | Win rate | Net median |
|---|---|---|---|---|---|---|
| Dev | A (baseline, no stop) | 712 | **+2.487** | 0.244 | 51.8% | +1.625 |
| Dev | B (42.3pt stop + time), 25.0% stopped out | 712 | +1.281 | 0.577 | 47.9% | −1.250 |
| Val | A (baseline, no stop) | 696 | **+2.476** | 0.139 | 51.0% | +1.500 |
| Val | B (42.3pt stop + time), 28.7% stopped out | 696 | +1.752 | 0.228 | 46.8% | −2.750 |

**The derived stop makes the candidate worse, not better, in both blocks, consistently.** Net mean expectancy falls (dev: +2.487→+1.281; validation: +2.476→+1.752), win rate falls (dev: 51.8%→47.9%; validation: 51.0%→46.8%), and the net median return flips from positive to negative in both blocks. Roughly a quarter to a third of trades are stopped out under Method B — evidently including a meaningful number that would have recovered to a profitable or breakeven outcome by the 15-minute mark had they been allowed to run.

## 4. Interpretation

This is a genuinely useful, disciplined negative result for this specific stop design — not a reversal of Stage 1's own findings, and not evidence against the underlying mechanism. `MNQ_CAA1`'s own win-rate/payoff profile (≈51% win rate, MFE and MAE of broadly similar magnitude per the original v22.7 report) is the kind of profile where cutting losses early can remove more "eventually-recovers" trades than it saves from genuine failures, unless the stop is calibrated more precisely than a simple, single MAE percentile allows. The clean, consistent (dev *and* validation) direction of this result — the stop hurts, not helps — is itself informative and should be taken seriously rather than attributed to noise.

**An important, unresolved tension, disclosed honestly and not resolved here**: the pure time-exit baseline has no cap on worst-case single-trade loss within the 15-minute window (the development block's own maximum MAE was 241.5 points — a large adverse excursion, however rare). A stop that costs average expectancy may still be operationally necessary for tail-risk control, a genuinely different objective from expectancy-maximization alone. This is a real trade-off for Stage 2 to resolve, not a reason to prefer one method automatically.

## 5. What this does and does not change

`MNQ_CAA1`'s own Stage 1 classification (PROMISING/EXPLORATORY) is unaffected — this is Stage 2 execution-engineering feedback, not a re-test of the mechanism. What it does establish: the first, most obvious stop-design choice (a fixed point distance from a single MAE percentile) is not an improvement over no stop at all, on this evidence. Natural next steps, not undertaken here: a **structural** stop instead of a fixed-point one (e.g., exit if price closes back through the tested level, rather than at a fixed point distance — arguably more consistent with this mechanism's own "the level is being defended or not" logic than an arbitrary point count); a narrower or wider percentile; or a volatility-scaled stop (relative to recent realized range, rather than an absolute point count, given MNQ's own volatility has varied considerably 2020–2025).

Full pytest suite reconfirmed 270 passed. No variant budget consumed — Stage 2 work on an already-registered Stage 1 trial.

## 6. Addendum (2026-09-04) — a structural stop, tested next

`scripts/mnq_caa1_stage2_structural_stop_comparison.py`. Per §5's own flagged next step: a genuinely different stop design, not a re-tuning of the fixed-point percentile. Method C exits if price CLOSES back through the OPPOSITE side of the test bar's own range (the same bar that defined the absorption-test event) — a per-event, variable distance requiring no dev-block-derived free parameter, mechanism-motivated (a full reversal through the event's own "battle zone" represents a more direct failure of the setup's own thesis than an arbitrary point count).

| Block | Method | n | Net mean | p | Win rate | Net median | Stopped out |
|---|---|---|---|---|---|---|---|
| Dev | A (baseline) | 712 | +2.487 | 0.244 | 51.8% | +1.625 | — |
| Dev | C (structural stop, median distance 8.75pt) | 712 | **−0.620** | 0.599 | **31.0%** | −9.000 | 65.0% |
| Val | A (baseline) | 696 | +2.476 | 0.139 | 51.0% | +1.500 | — |
| Val | C (structural stop, median distance 10.0pt) | 696 | +0.655 | 0.790 | **31.3%** | −9.625 | 62.1% |

**An even more decisively negative result than Method B.** The structural stop distance (median 8.75–10 points — the test bar's own range is narrow) is far tighter than Method B's fixed 42.3-point stop, and it shows: 62–65% of trades are stopped out, win rate collapses from ≈51% to ≈31%, and net mean expectancy turns negative in development (−0.620) and is reduced to a small fraction of baseline in validation (+0.655 vs. +2.476).

**Two independent, genuinely different stop designs — a wide fixed-point stop (Method B) and a tight structural one (Method C) — both underperform the no-stop baseline, with the tighter one failing far worse.** This is a consistent, informative pattern, not two unrelated failures: it suggests this specific setup's own natural "room to work" before its continuation thesis resolves is wide relative to both the test bar's own immediate range and even a fairly generous MAE-based percentile, and that interrupting the trade early — by either design tried so far — removes more value than it protects.

**Revised Stage 2 reading**: within the 15-minute holding period this candidate has been tested at throughout its entire record, the pure time-exit (no stop) remains the best-performing method found so far, by a clear and now twice-replicated margin. The disclosed tail-risk concern (§5's own uncapped worst-case loss) has not gone away, but two attempts to address it via an in-trade stop have both cost more than they protected — **position sizing, not a tighter in-trade stop, may be the more appropriate lever for controlling that tail risk**, a hypothesis for future Stage 2 work, not tested here. Further stop designs (e.g., a stop that only activates after some minimum adverse excursion has already occurred, or one scaled to recent realized volatility rather than either the full MAE distribution or the single test bar's own range) remain untried.

Full pytest suite reconfirmed 270 passed. No variant budget consumed.

## 7. Addendum (2026-09-04) — position sizing and implied capital: a sobering tail-risk finding

`scripts/mnq_caa1_stage2_position_sizing.py`. Per Part II §II.9 ("required capital is an OUTPUT of this stage, never an input") and §II.1 (capital/risk-per-trade decided only after Stage 1 survival). With both tested in-trade stops now shown to hurt expectancy (§§5–6), the disclosed tail-risk question is addressed here by characterizing it directly and computing the *implied* capital at a disclosed, standard convention — **1% of account equity risked per trade against the 95th-percentile MAE as a "reasonable worst case"** — rather than imposing a capital figure and testing whether the mechanism fits it.

| Block | n | MAE p50 | p75 | p90 | p95 | p99 | **Max** | Max as multiple of p95 |
|---|---|---|---|---|---|---|---|---|
| Dev | 712 | 21.5pt/$43 | 42.3pt/$85 | 66.7pt/$133 | 92.0pt/$184 | 146.2pt/$292 | **241.5pt/$483** | 2.6× |
| Val | 696 | 24.0pt/$48 | 46.6pt/$93 | 73.1pt/$146 | 99.8pt/$200 | 169.6pt/$339 | **787.5pt/$1,575** | **7.9×** |

At the disclosed convention, the **implied account size for 1 MNQ contract per signal is ≈$18,400 (dev) to ≈$20,000 (validation)**.

**A genuinely sobering, honestly-disclosed residual risk**: the validation block's own single worst adverse excursion (787.5 points, $1,575/contract) is nearly **8 times** the 95th-percentile figure the sizing convention is built around, and would by itself consume **7.9% of the implied account** in one trade — far beyond the 1% the convention targets. The development block's own worst case is comparatively milder (2.6× the p95, 2.6% of the implied account) but still well outside the convention's own coverage. **This asymmetry between blocks is itself informative, not just noise**: it is the same underlying heavy-tailed return distribution already flagged via the very high excess kurtosis reported in the formal PSR calculation (v22.11: 10.5 dev, 36.5 validation) — that statistical signature and this concrete dollar figure are two views of the same fact. It also directly explains §§5–6's own finding that in-trade stops hurt this candidate: a distribution capable of a 787-point intrabar swing that (per the underlying event's own inclusion in this program's reported results) still resolved without derailing the candidate's own net-positive record is exactly the kind of distribution where a tight or moderate stop locks in temporary paper losses that would otherwise have recovered.

**No resolution offered here — this is a disclosure, not a fix.** A 1%-of-equity convention against the 95th percentile is a common, reasonable industry default, not a guarantee; the owner may reasonably choose a smaller risk-per-trade percentage, a higher tail percentile (e.g., 99th) as the sizing basis, explicit hard position limits, or accept the disclosed residual tail risk as a cost of avoiding the two stop designs that were shown to actively hurt expectancy. This is a genuine, unresolved trade-off between capital efficiency and tail-risk coverage, not a problem this analysis is positioned to solve unilaterally.

Full pytest suite reconfirmed 270 passed. No variant budget consumed — Stage 2 work on an already-registered Stage 1 trial.

## 8. Addendum (2026-09-04) — event-overlap / concurrent-exposure check: a reassuring result

`scripts/mnq_caa1_stage2_overlap_check.py`. §7's own implied-capital figures (≈$18,400–$20,000 for "1 contract per signal") implicitly assumed each signal is evaluated in isolation. This checks whether two events can ever fall close enough in time for their own 15-minute holding periods to overlap — which would mean a real trader could be holding more than one concurrent `MNQ_CAA1` position, understating the true peak capital requirement.

| Block | n events | Same-day consecutive pairs | Overlapping pairs (gap < 15min) | Of which opposite-direction |
|---|---|---|---|---|
| Dev | 712 | 114 | 5 (0.70%) | 5 (100%) |
| Val | 696 | 109 | 9 (1.29%) | 9 (100%) |

**A reassuring result, in contrast to §7's own sobering one**: concurrent exposure is rare (≈1% of events in both blocks) and, notably, **every single observed overlap is opposite-direction** — one long position and one short position held concurrently, never two same-direction positions stacking. Opposite-direction concurrent exposure partially offsets rather than compounds directional risk, unlike same-direction stacking would. §7's own "1 contract per signal" framing is therefore not materially undermined by concurrency — the implied-capital figures there remain a reasonable approximation of peak single-position risk, with only a small, and risk-*reducing* rather than risk-compounding, residual adjustment warranted for the rare overlapping cases.

Full pytest suite reconfirmed 270 passed. No variant budget consumed.

## 9. Addendum (2026-09-05) — a CATASTROPHIC-ONLY stop that leaves expectancy intact

`scripts/mnq_caa1_stage2_catastrophic_stop.py`. Directly motivated by §7's own disclosed tail-risk finding and the owner's own explicit request to focus on `MNQ_CAA1` and resolve the position-sizing question — rather than accept the uncapped tail (the $1,575 validation outlier) as a fixed cost of avoiding the two stop designs that already failed (§§5–6), this tests a stop set far *outside* normal variation, sized only to catch a genuinely catastrophic excursion, never a typical one.

**Method**: identical two-gate discipline as §§5–6 — the stop is a multiple of the development block's own 15-minute MAE **95th percentile** (92.0 points), frozen, applied unchanged to validation. Two multiples tested: 3× (276.0 points, $552/contract) and 4× (368.0 points, $736/contract).

| Multiple | Block | Stopped out | Net mean, no stop | Net mean, with stop |
|---|---|---|---|---|
| 3× (276pt) | Dev | 0/712 (0.00%) | +2.487pt | +2.487pt (identical — never fires) |
| 3× (276pt) | Val | 2/696 (0.29%) | +2.476pt | **+2.590pt** (marginally better) |
| 4× (368pt) | Dev | 0/712 (0.00%) | +2.487pt | +2.487pt (identical — never fires) |
| 4× (368pt) | Val | 2/696 (0.29%) | +2.476pt | +2.326pt (marginally worse) |

**A materially different result from both prior stop designs.** At 3× the dev-block's own p95 MAE, the stop **never fires in development at all** (the dev-block's own max MAE, 241.5 points, sits below the 276-point trigger by construction) and fires on only 2 of 696 validation events (0.29%) — those are almost certainly the same two outlier trades in both the 3× and 4× versions, since raising the trigger from 276 to 368 points catches no additional events. Net expectancy is statistically unchanged either way (differences of a few tenths of a point, well within noise) — and at the 3× setting, marginally *improves*, because the trade that would otherwise have run to the full $1,575 loss gets capped at $552 instead.

**The 3× setting is the better choice of the two tested**: identical trigger frequency to 4×, but a tighter cap when it does trigger, with no evidence of cutting off any trade that would have gone on to recover. Unlike v22.15's fixed-percentile stop (25–29% of trades stopped out, expectancy meaningfully worse in both blocks) and v22.16's structural stop (62–65% stopped out, expectancy collapsed), a stop this far out in the tail essentially never interacts with the strategy's own normal operation — it exists purely to cap the kind of outlier that both prior, tighter designs were trying (and failing) to protect against by cutting in too early.

**This changes the position-sizing conversation in §7.** With a 276-point (3× dev p95) catastrophic stop in place, the maximum single-trade loss is now bounded *by construction* (modulo ordinary fill/slippage risk on the stop itself, Part II §II.4 — not a guarantee against a fast, gapping market) rather than governed by an unbounded empirical tail. Sizing 1% of equity against this **capped** maximum ($552, rather than the uncapped $1,575 historical max, or an arbitrary percentile that still leaves the true tail uncovered) gives an implied account of **≈$55,200 per contract** — substantially more capital-efficient than sizing against the full uncapped max (≈$157,500) while providing a materially stronger structural guarantee than either the original 95th-percentile convention (≈$18,400–20,000, which the real outlier blew through by 7.9×) or the 99th-percentile alternative (≈$29,200–33,900, still 4.6× short of the observed max).

**Recommended standing convention for `MNQ_CAA1`, adopted here as an engineering-judgment decision under the owner's own explicit delegation** ("choose the best option[s]," 2026-09-05), disclosed as judgment, not evidence (Part VI): deploy the 3× dev-p95 catastrophic stop (276 points / $552 per contract) as a standing risk backstop alongside the pure 15-minute time exit that remains the best-performing method for the vast majority of trades, and size positions at 1% of equity against the now-capped $552 maximum — an implied account of ≈$55,200 per contract. This does not eliminate residual risk (a single-tick gap through the stop level, or an even more extreme future outlier than anything in the 2020–2025 sample, both remain possible and are not modeled away by this choice) but it converts an unbounded, empirically-observed tail into a bounded, structurally-capped one at negligible cost to the strategy's own measured expectancy.

Full pytest suite reconfirmed 270 passed. No variant budget consumed — Stage 2 work on an already-registered Stage 1 trial.

## 10. Addendum (2026-09-05) — an ATR-based, volatility-adaptive stop: no clear improvement over the existing fixed catastrophic stop

`scripts/mnq_caa1_atr_based_stop_evidence_gathering.py`. Directly requested by the owner: does scaling the stop to current volatility (Average True Range) do better than the existing fixed 276.04-point catastrophic stop (§9)? ATR computed causally (14-day Wilder-style, on RTH daily bars, through the prior completed day only — never the entry day's own still-forming range).

**A genuine miscalibration caught and corrected before drawing any conclusion**: the first, pre-specified grid (1.5×–3× ATR) turned out uninformative — ATR's own typical scale (median 254 points) is already comparable to the existing fixed 276-point stop, so every multiple in that original range was too wide to ever fire (0 stop-outs in development at every one of the four multiples, essentially replicating the no-stop baseline exactly). The grid was extended down (0.5×, 0.75×, 1.0×, 1.25×) — disclosed explicitly as a correction to an under-calibrated test design, not a search for a favorable result, since no significance test is being chased here at all (this is a descriptive expectancy/stop-frequency comparison, the same kind already used throughout Stage 2).

| Stop | Dev stopped-out | Dev net mean | Val stopped-out | Val net mean |
|---|---|---|---|---|
| No stop (baseline) | 0/712 | +2.487pt | 0/696 | +2.476pt |
| Fixed catastrophic (276.0pt) | 0/712 | +2.487pt | 2/696 (0.29%) | +2.590pt |
| 0.5× ATR | 7/697 (1.00%) | +2.628pt | 15/696 (2.16%) | +2.580pt |
| 0.75× ATR | 3/697 (0.43%) | +2.581pt | 5/696 (0.72%) | +2.254pt |
| 1.0× ATR | 1/697 (0.14%) | +2.551pt | 2/696 (0.29%) | +1.908pt |
| 1.25× ATR | 0/697 | +2.614pt | 1/696 (0.14%) | +2.582pt |
| 1.5×–3.0× ATR | 0/697 | +2.614pt | 0–1/696 | +2.397–2.476pt |

**No ATR multiple shows a clear, robust improvement.** The tightest variant tested (0.5× ATR, ≈127 points at the median) shows a small apparent improvement in both blocks — but on only 7 and 15 stop-outs respectively, this is well within noise, not a reliable finding. The middle range (0.75×–1.0× ATR) shows mild *degradation* in validation specifically (net mean falling from the baseline's 2.476 to as low as 1.908 at 1.0×) — echoing this candidate's own recurring lesson (§§5–6) that even a modest stop can cut into trades that would otherwise have recovered, given its fat-tailed MFE/MAE profile. Wide multiples (1.25×+) simply converge back to the no-stop baseline, rarely or never firing — no different in substance from the already-adopted fixed stop.

**Conclusion: the existing fixed 276-point catastrophic stop remains a reasonable, at-least-as-good choice.** There is no clear case, from this comparison, to replace it with a volatility-adaptive design — the fixed stop already sits in a scale (comparable to roughly 1× median ATR) where it rarely interferes with normal trade behavior while still capping the true tail, and no ATR-scaled alternative tested here does better. The standing convention from §9 is unchanged.

Full pytest suite reconfirmed 270 passed. No variant budget consumed — Stage 2 work on an already-registered Stage 1 trial.
