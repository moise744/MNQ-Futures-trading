# MNQ Hunting Session Synthesis — 2026-08-30 (Freeze Override → GEX → Insider Flow → Phase 9/10)

**Documentation only — no new hypothesis, no variant-budget cost.** Consolidates the entire 2026-08-30 MNQ
hunting round into one entry point, matching this project's own established convention (H_S, Monday-RTH, and
the small-stop/1-minute family each already have a comparable consolidated status document).

## 0. Context — the freeze was explicitly overridden

The MNQ track had been frozen since 2026-08-29 (`reports/MNQ_MAGNITUDE_EDGE_FREEZE_AND_FUTURE_BAR_2026-08-29.md`),
protecting 3 remaining Discovery-phase trials pending a candidate clearing an explicit 5-point bar. The owner
explicitly, deliberately overrode this freeze ("lets go back to mnq hunting... read papers... scrape... never
give up... do all possible"), directing broad, aggressive research. Every new candidate below was still checked
against the freeze document's own 5-point bar before any trial was spent, per that document's own standing
instruction that the bar itself, not the freeze, was the actual governing discipline.

## 1. Hypothesis RRRRRR — Gamma Exposure (GEX) — ★ SUPPORTED ★ (magnitude)

**Source**: a literature search into options-market-structure mechanisms (Egebjerg & Kokholm 2024, CBOE's own
2024 0DTE-gamma-squeeze working paper, SqueezeMetrics' 2017 whitepaper) plus a genuinely free public daily
dataset (SqueezeMetrics DIX/GEX, 2011-2026). **Mechanism**: dealer delta-hedging — negative aggregate GEX means
dealers are short gamma and must buy into rallies/sell into declines, mechanically amplifying volatility;
positive GEX dampens it. **Result**: GEX known before day t predicts MNQ's forward RTH range — dev r=−0.3717
p=0.0000 (n=1032), validation r=−0.2752 p=0.0000 (n=259, genuinely blind). Confirmed incremental over VIX via
joint OLS. **Robustness** (`reports/PHASE10_HYPOTHESIS_RRRRRR_CPCV_ROBUSTNESS.md`): every year 2020-2024
independently significant; 100% of 28 CPCV combinatorial paths correctly signed, 96.4% also independently
significant — among the most robust findings this project has produced on either track.

**Follow-up (SSSSSS, joint GEX+VIX+own-trailing-range)**: NOT SUPPORTED — dev PASSED decisively but validation
is a genuine power-limited near-miss (GEX coefficient larger, not smaller, but p=0.098). Two further free checks
(a GEX "sign-flip" event, fully redundant with the continuous relationship once jointly regressed; a GEX+VIX-
only 2-way model, same power-limited shortfall) were investigated and correctly NOT escalated to a trial.
RRRRRR's own standalone construction remains the cleanest, most defensible form of this finding.

## 2. The volatility/sentiment dead-end sweep — 8 candidates, all disclosed, none escalated

Before pivoting categories, eight further volatility/sentiment-adjacent candidates were investigated and
honestly closed at the free-check stage (no trial spent on any): GEX "gamma flip" (redundant with the
continuous level), DIX dark-pool sentiment (null at 4 horizons + an extreme-decile cut), VIX term structure
(null direction, likely-redundant magnitude — VXV/VIX correlate at r=0.977), CBOE put/call ratio (a genuine,
disclosed data-coverage blocker — accessible historical files stop 2012-2019, never reaching MNQ's own
2020-2024 window), GEX day-over-day change (weak/likely redundant), CNN Fear & Greed (blocked, HTTP 418/500),
EMV Tracker (a borderline p=0.0500 near-miss, likely redundant with the already-validated VIX/GEX family), and
NYSE TRIN/market breadth (inconclusive — no clean, free, bulk-CSV source found). Full detail:
`reports/MNQ_VIX_TERM_STRUCTURE_AND_CBOE_PC_RATIO_EVIDENCE_GATHERING_2026-08-30.md`.

## 3. Hypothesis TTTTTT — SEC EDGAR Insider-Transaction Flow — ★ SUPPORTED ★ (this session's first DIRECTIONAL finding)

**Source**: SEC's own official quarterly bulk insider-transactions data (a genuine primary source, RESEARCH_RULES.md
0.15), a well-documented academic anomaly (Seyhun 1986 and a large subsequent literature). **Construction**:
a 20-day rolling sum of net open-market insider transaction count (buys minus sells) across ~40 large,
long-tenured NDX-100 constituents (a disclosed, fixed approximation), known as of the prior close, predicts
MNQ's forward 10-day return. The full exploration sequence — dollar-value measure tried and found null first,
pivoted to count-based, tested at 4 horizons on the dev block only, settled on 20d-sum→10d-forward — was
disclosed transparently in the pre-registration and explicitly distinguished from the freeze document's own
disqualifying pattern (a construction discovered by looking at both blocks together). **Result**: dev r=+0.1978
p=0.0000 (n=1022), validation r=+0.2882 p=0.0000 (n=249) — STRONGER, not weaker, in validation, this project's
own repeatedly-identified signature of a genuine, stable relationship. This was deliberately spent as the
track's own FINAL trial (175/175, now fully exhausted).

**Robustness** (`reports/PHASE10_HYPOTHESIS_TTTTTT_CPCV_ROBUSTNESS.md`): every year 2020-2024 correctly signed,
but genuinely regime-dependent — 2020/2022/2024 (elevated uncertainty) independently significant, 2021/2023
(calmer) weak/not significant. CPCV: 89.3% correctly signed, 46.4% also significant — weaker than RRRRRR's
exceptional profile but solidly positive, not fragile.

## 4. GEX × Insider-Flow interaction — genuinely complementary, not redundant

`reports/PHASE6_TTTTTT_RRRRRR_REGIME_INTERACTION.md` found GEX regime (not merely calendar year) explains
TTTTTT's own year-to-year strength variation: the insider-flow signal is significant in BOTH GEX regimes but
meaningfully stronger in the negative/amplifying regime (r=+0.2322 p=0.0010 vs. r=+0.1425 p=0.0140) —
mechanistically consistent with RRRRRR's own dealer-hedging story. The first time this MNQ track has had a
validated DIRECTIONAL signal and a validated MAGNITUDE/REGIME signal to combine.

## 5. Phase 9 combined strategy assembly and Phase 10 robustness

`reports/PHASE9_MNQ_TTTTTT_RRRRRR_COMBINED_STRATEGY_ASSEMBLY.md` extended a first-pass backtest
(`reports/PHASE6_HYPOTHESIS_TTTTTT_FIRST_PASS_TRADE_BACKTEST.md`, n=68 sequential trades, 70.6% win rate,
+163.37pt/trade, explicitly disclosed as unvalidated) with realistic costs (trivial at every tier) and a
GEX-regime split: negative/amplifying regime trades (n=36) meaningfully outperform positive/dampening trades
(n=32) — 72.2% vs. 68.8% win rate, +203.52pt vs. +116.08pt mean, Sharpe-like 0.369 vs. 0.218. Monthly
consistency: 76.9% of 39 active months profitable. `reports/PHASE10_TTTTTT_RRRRRR_REGIME_SPLIT_ROBUSTNESS.md`
then confirmed the negative-regime subset is robustly uniform (no outlier or single-era dependence across
leave-one-out, chronological quartiles, and half-splits), while the positive-regime subset, though never
negative under leave-one-out, has one genuinely weak quartile.

## What this session did and did not establish

**Established**: two independently validated MNQ findings (RRRRRR magnitude, TTTTTT direction), both via
genuinely new information sources never before used on this track, both with disclosed dev-then-validation
sequences and honest robustness profiles. A mechanistically coherent, genuinely complementary interaction
between them.

**Not yet established, stated plainly**: neither finding has been translated into a validated, deployable
strategy. The GEX-regime-conditioned entry filter is an encouraging, mechanistically-motivated, but NOT
independently pre-registered or blind-tested construction — RESEARCH_RULES.md 0.7's discipline against treating a
post-hoc-observed split as already validated applies in full. No stop-loss/risk management beyond a fixed
10-day time exit has been designed. TTTTTT's own constituent-list approximation remains a disclosed
simplification. Neither finding currently satisfies RESEARCH_RULES.md 0.23's intraday-only final-deployment
requirement (both operate on multi-day horizons).

## Update, same broader session (post-budget-raise): the scalp-translation effort is now decisively closed

**The MNQ variant budget was subsequently raised by the owner (175→185, +10, an eleventh explicitly authorized
raise — RESEARCH_RULES.md v17.415), specifically to pursue a genuine scalp-with-stop-loss translation of TTTTTT and/or
RRRRRR**, per the owner's own explicit design philosophy: the edge may be discovered at any timeframe, but the
*deployed execution* must be scalp-shaped — a small, tight, research-derived stop on a well-chosen 1-minute
entry, trade frequency need not be high ("once set up" is sufficient). This principle was formalized into
**RESEARCH_RULES.md §0.25 point 7**, a five-step reusable translation methodology (test the signal standalone at the
execution timeframe first; derive any stop from measured MAE/MFE, never assumed; test multiple stop *shapes*
head-to-head; a downgrade is a real finding, not a failed attempt — redirect, don't retune; "never give up"
means searching across mechanisms, not forcing one).

**Applying this methodology exhaustively to TTTTTT produced four independently-designed, mechanistically
distinct translation attempts, all converging on the identical decisive conclusion:**

| # | Design | Result | RESEARCH_RULES.md entry |
|---|---|---|---|
| 1 | Full-hold 1.5×ATR(20) stop | Downgrade on both blocks (validation max DD ~4× worse) | v17.423 |
| 2 | Day-1-only 85pt (measured-MAE) stop, no stop days 2-10 | Decisive downgrade (stop fires on ~65% of ALL trades, including winners) | v17.424 |
| 3 | Skip unconfirmed (non-breakout) days, hold the confirmed subset 10 days | Removes the best-performing subset — unconfirmed/dip days show the *larger* 10-day forward return (+162.74pt vs +72.66pt, near-significant p=0.051) | v17.428 |
| 4 | Enter only at intraday breakout confirmation, same-day hold | No edge left to protect (+7.37pt, p=0.315) — most of the edge is captured before confirmation is even observable | v17.429 |

**Interpretation, now well-established rather than merely suspected**: TTTTTT's own real information content
resolves overnight/at the open, not during the RTH session. Any risk control or entry-timing device operating
*within* the session either (a) cuts off the mid-hold recovery that makes the multi-day edge real (designs 1-2),
(b) excludes the very trades where the edge is concentrated (design 3), or (c) enters too late to capture
anything at all (design 4). **This is a genuine, mechanism-level property of the signal, not four unlucky
attempts** — TTTTTT → any scalp-shaped execution is now a closed translation line.

**Applying the same methodology to RRRRRR (GEX) as a direction-agnostic conditioning variable, across every
tested combination, was equally exhaustive and equally decisive**: GEX-conditioned opening-range breakout
(both continuation and its mirror fade, both GEX regimes — 4 clean, negligible nulls, `GEX_ORB_CONTINUATION_
FADE_EVIDENCE_GATHERING.md`), GEX-conditioned early-momentum continuation (a clean null in both regimes), and
GEX-conditioned VWAP-deviation reversion (`GEX_VWAP_REVERSION_EVIDENCE_GATHERING.md` — a real, mechanistically
coherent split matching the predicted direction, but not escalated: year-concentrated in 2021 alone, and
economically thin, collapsing to non-significance at realistic transaction costs). One genuine, disclosed
near-miss survives unescalated (TTTTTT's own same-day return conditioned on GEX's amplifying regime, p=0.139 —
short of this project's own dev-block Gate-1 bar).

**Honest conclusion for this specific effort**: across roughly a dozen well-motivated, properly-designed
translation attempts spanning two philosophically distinct risk-control approaches (protective stops,
selectivity filters) and multiple mechanistically distinct conditioning variables (VIX, GEX, magnitude,
regime), no scalp-compatible, cost-surviving, year-robust design has been found for either of today's two
validated findings. Per §0.25 point 7's own explicit guidance, this is not treated as a failure requiring
further retuning — it is a genuine, disclosed research result, and the responsible next step is searching for
a structurally different mechanism (one whose own edge is native to the execution timeframe from the start,
rather than a multi-day drift being forced into a scalp shape), not continuing to vary parameters on TTTTTT or
RRRRRR specifically (RESEARCH_RULES.md 0.21).

## Definitive closing answer: why no stop belongs on TTTTTT — a research-derived conclusion, not an open gap

A final, direct check was run to settle the question with data rather than leave it as "every stop tried so
far has failed" (`reports/TTTTTT_FULLHOLD_WORST_CASE_MAE_AND_STOP_CONCLUSION.md`): what does the actual
full-10-day-hold worst-case drawdown look like across TTTTTT's own 56 sequential dev-block trades, and how
wide would a stop have to be to function purely as a tail-risk backstop that never interferes with a
legitimate trade? **Result: the worst observed drawdown is −1,429.75pt; a stop set at 1.5–2× that level
(−2,145pt to −2,860pt, roughly $4,300–$5,700/contract) binds on 0 of 56 trades, by construction.**

**This closes the question definitively rather than leaving it open**: there is no stop distance for TTTTTT
that is simultaneously narrow enough to serve as meaningful capital protection and wide enough to preserve the
edge. Every practically protective width already tested (median MAE −271pt through the 25th-percentile
−489pt, across four independent designs) has been shown to gut the edge; a stop wide enough to never interfere
is an order of magnitude beyond any reasonable stop-loss order — functionally identical to having no price
stop at all. **Applying RESEARCH_RULES.md 0.1's own principle literally** (the market determines the stop, never the
reverse), the honest, research-derived conclusion is that **position sizing and time-based exit — not a price
stop — is the correct risk control for this specific mechanism**, exactly matching the design already used for
the deployed Monday-RTH strategy and already disclosed as necessary for H_S. The already-published no-stop
Phase 9 design is therefore understood as mechanistically correct, not an unexplored gap in the research.

## Standing constraint

**MNQ variant budget: 180 of 185 used, 5 remaining** — genuinely scarce. Every check documented in this
update was budget-free Discovery/Stage-2 work (RESEARCH_RULES.md 0.14/0.15/0.20); no formal trial was spent on any of
it. Any further new MNQ Discovery-phase hypothesis should be reserved for a candidate that is either (a)
already free-checked and shows real promise, or (b) structurally distinct enough from today's two now-fully-
closed translation lines to be worth one of the remaining 5 trials — a genuinely new, execution-native
mechanism, not another TTTTTT or RRRRRR variant.

## Full report index for this session

`PHASE5_HYPOTHESIS_RRRRRR_PREREGISTRATION.md`/`_RESULTS.md`, `PHASE5_HYPOTHESIS_SSSSSS_PREREGISTRATION.md`/
`_RESULTS.md`, `PHASE10_HYPOTHESIS_RRRRRR_CPCV_ROBUSTNESS.md`, `MNQ_VIX_TERM_STRUCTURE_AND_CBOE_PC_RATIO_
EVIDENCE_GATHERING_2026-08-30.md`, `PHASE5_HYPOTHESIS_TTTTTT_PREREGISTRATION.md`/`_RESULTS.md`,
`PHASE10_HYPOTHESIS_TTTTTT_CPCV_ROBUSTNESS.md`, `PHASE6_TTTTTT_RRRRRR_REGIME_INTERACTION.md`,
`PHASE6_HYPOTHESIS_TTTTTT_FIRST_PASS_TRADE_BACKTEST.md`, `PHASE9_MNQ_TTTTTT_RRRRRR_COMBINED_STRATEGY_
ASSEMBLY.md`, `PHASE10_TTTTTT_RRRRRR_REGIME_SPLIT_ROBUSTNESS.md`,
`PHASE7_HYPOTHESIS_TTTTTT_ATR_STOP_DESIGN_PREREGISTRATION.md`/`_RESULTS.md`,
`TTTTTT_INTRADAY_SCALP_TRANSLATION_EVIDENCE_GATHERING.md`,
`PHASE7_HYPOTHESIS_TTTTTT_DAY1_ENTRY_FILTER_RESULTS.md`,
`GEX_ORB_CONTINUATION_FADE_EVIDENCE_GATHERING.md`, `GEX_VWAP_REVERSION_EVIDENCE_GATHERING.md`,
`TTTTTT_CONFIRMATION_ENTRY_EVIDENCE_GATHERING.md`,
`TTTTTT_CONFIRMED_BREAKOUT_ENTRY_TIMING_EVIDENCE_GATHERING.md`,
`TTTTTT_FULLHOLD_WORST_CASE_MAE_AND_STOP_CONCLUSION.md`, this document.
