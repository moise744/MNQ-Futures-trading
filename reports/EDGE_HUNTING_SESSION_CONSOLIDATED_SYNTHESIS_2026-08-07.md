# Edge-Hunting Session Consolidated Synthesis — 2026-08-07

**Purpose**: this single session, driven by the owner's repeated explicit "never give up, keep hunting" directive,
tested more candidate mechanisms than any prior session in this project's history — **55 candidates** (corrected
2026-08-10 from an original "56" that didn't match its own itemized template breakdown — see §2) across
five rounds, on top of the discovery that produced Hypothesis S itself. This consolidates the whole arc into
one place so future hunting starts from a clear picture instead of scattered reports, per RESEARCH_RULES.md §0.11.

**The MBO order-flow-imbalance research arc is now complete**: every prior candidate this session used only
OHLCV data; the first MBO-based pass caught a genuine side-mapping bug via boundary-case scrutiny (first
attempt wrong-signed on its own premise check, corrected and re-verified — r flipped from −0.33 to +0.33,
p=0.0000 both times). From there, four genuinely distinct constructions were tested (full-day single-day,
full-day accumulated 5-day, first-hour session-windowed, large-vs-small trade-size-split), all well-powered
(n≈259–311), all clean nulls. Raw order-flow imbalance, in every reasonable form tried, does not predict MNQ
forward returns on the 2020 MBO corpus. Reusable, verified extraction infrastructure remains available for
future work of a genuinely different character — see Template G.

**The multi-timeframe regime-conditioning grid is now complete**: three regime signals (ADX, VIX, and
gap-magnitude — the session's most robust) tested against three intraday mechanisms (ORB, half-hour momentum,
VWAP-reversion), 8 of 9 combinations run, all clean nulls. This closes the regime-conditioning research line
for these three specific mechanisms — see Template B for the full grid and disposition.

**Session's most robust non-H_S result**: overnight gap magnitude predicts same-day intraday range
(r=+0.36, significant and same-signed in all 4 years — the only candidate this session with that level of
year-to-year stability). Not a directional edge (magnitude, not direction), so not itself tradeable — but
immediately reused as a regime-conditioning input. Even this, the strongest and best-validated regime signal
found all session, failed to rescue the ORB mechanism (7th regime-conditioning combination tested, 7th null)
— see Template B, strengthening the conclusion that ORB itself likely lacks a real edge on MNQ.

**First genuine multi-timeframe test**: the owner explicitly requested a "higher-timeframe mechanism gates
lower-timeframe execution" research design, distinct from a flat single-timeframe sweep. Built: daily ADX
(Wilder's standard trend-strength indicator, already implemented in `engine/features/adx.py`, reused not
rebuilt) as the higher-timeframe regime signal, gating the already-tested-and-null 30min ORB as the execution
layer. Clean null, wrong-signed if anything — see Template B.

**Round 5 addition**: the owner proposed a specific, testable idea — since everyone watches round-number
intraday windows (5/15/30/60min), do genuinely unconventional window lengths (2, 7, 13, 22min, etc.) reveal
structure the crowded, arbitraged round numbers don't? Tested directly across 18 window lengths (10
unconventional + 8 conventional control) × 2 structurally different intraday mechanisms (opening-range
breakout, first/last-N-minute momentum) = 36 tests — no support for the theory. **Extended with a second,
distinct mechanism** (bar-to-bar return autocorrelation) across another 16 bar lengths — same result, and a
genuine statistically-real-but-cost-negative 1-minute microstructure artifact was investigated properly rather
than oversold. Owner also elaborated the standing directive explicitly: preserve every validated edge found
(don't discard H_S or any future pass for finding another), and consider multi-timeframe designs (a mechanism
identified at one timeframe, executed at another) as a legitimate structure, not just single-timeframe tests —
see Template B for both timeframe-sweep candidates.

**The one success**: Hypothesis S (Market Profile Value Area breakdown reversion) — see
`HYPOTHESIS_S_CONSOLIDATED_STATUS.md` for its own full arc. Everything below is the rest of the hunt: what else
was tried, in what shape, and why it didn't produce a second edge — plus five real methodology catches that
are themselves a genuine, valuable output of doing this much testing carefully.

**Round 3 addition**: after 25 candidates, the owner was given an honest choice (another quick guess, a real
research pass, or waiting) and explicitly chose a real research pass — genuine literature search rather than
pattern-matching against exhausted templates. This surfaced two legitimate academic sources (Cheng & Madhavan
2009 on leveraged-ETF rebalancing; George & Hwang 2004, *Journal of Finance*, on 52-week-high momentum) that
prior rounds' brainstorming never reached. Neither survived proper scrutiny, but the research pass itself is
validated as the right move once brainstorm-driven hunting plateaus — see §5.

**Round 4 addition**: after the OpEx correction (§3, catch #6) was reported, the owner reaffirmed the standing
"never give up" directive, explicitly naming intraday-tradeable edges as of particular interest (alongside
H_S's 5-day-hold profile) and the long-term goal of an uncorrelated multi-strategy portfolio. A second
research pass, targeted specifically at intraday/session-dynamics literature this time, surfaced Gao, Han, Li
& Zhou (2018, JFE-track) — a strong, well-corroborated source (independently shown on S&P 500 futures per the
paper's own footnote) that still didn't replicate on MNQ. See Template B.

---

## 1. Full candidate roster, organized by template

### Template A — Daily external/cross-asset signal → forward MNQ return (18 candidates, 17 failures, 1 inconclusive)

| Candidate | Premise confirmed? | Forward claim |
|---|---|---|
| VIX level (Giot 2005) | — | Wrong sign, unstable |
| CBOE SKEW | — | Same wrong-signed/unstable disposition as VIX |
| VRP (2 constructions: daily RV, then primary-paper high-freq RV) | — | Null on both, even at the paper's own best horizon |
| BTC-MNQ lead-lag | Yes (r=+0.42) | Marginal, wrong-signed, weakens on largest moves, 2020-only |
| Treasury auction settlement spillover | — | Clean null |
| DXY (US Dollar Index) | Yes (r=−0.14) | Horizon-non-monotonic, year sign-flip |
| COT Leveraged Funds | Yes (funds trade with price) | Flat null |
| COT Dealer | Yes (dealers trade against price) | Flat null |
| Calendar spread / roll yield (new data resource) | — | Null pooled, same year-sign-flip instability |
| VIX9D−VIX term-structure slope | Yes (r=−0.17, p=0.0004) | **Looked real — collapsed under bet-independence correction (see §3)** |
| Futures-cash basis (MNQ vs. NDX spot) | Yes (mean basis +28.06pt, plausible only after fixing a `roll_adjust` bug — see §3) | Clean null, p=0.40-0.80 at every horizon |
| Semiconductor (SMH) lead-lag vs. MNQ | Yes (same-day r=+0.835) | Pooled null; an extreme-subset "hit" (p=0.002) survived clustering/momentum-confound/year-direction checks but failed the decisive decile-gradient check (no trend across deciles 0-8, a discontinuous spike only at decile 9) — closed as noise, not a finding |
| Cross-market spillover (Nikkei 225, DAX → MNQ) | Yes (same-date co-movement r=+0.47/+0.41, both year-stable — but contemporaneous, not predictive) | Predictive check clean null (Nikkei p=0.08, DAX p=0.04 but wrong-signed vs. Nikkei and 2020-only) |
| HYG/IEF credit-spread proxy (resolves the HY-credit-spread data blocker) | Yes (same-day r=+0.559) | Pooled null; extreme-subset "hit" (p=0.002) was 51% 2020-COVID-crash days with no decile gradient — artifact; full-range correlation went the theoretically correct (negative) sign in 3/4 years but too weak/inconsistent to call supported |
| Treasury yield curve slope (10yr−3mo) — **inconclusive, not a clean null** | Real, extremely well-documented mechanism (Estrella & Mishkin, NY Fed's own recession-probability input) | Wrong-signed pooled correlation (120d r=−0.48, p=0.006), survived an initial "it's just 2022" robustness check unexpectedly — but 2020/2022 directly contradict each other in sign (both individually strong), and only ~7-8 independent 120-day windows exist in a 4-year corpus for a mechanism whose literature describes a 12-24 MONTH lag. Corpus-length-limited, same category as the earlier CAPE candidate, not resolved either way |
| "Dr. Copper" (copper price leading industrial/economic activity) | Yes (same-day r=+0.162) | Clean null; every marginally-significant result (1d p=0.046, extreme-subset p=0.053) is wrong-signed vs. theory; 4/4 years individually significant but inconsistent, pooled 60d null (r=+0.006) |
| Gold as safe-haven/flight-to-quality signal | Weak (same-day r=+0.04, not sig) | Pooled checks clean null, wrong-signed; extreme-subset "hit" (p=0.0000) failed a U-SHAPED decile gradient (both tails elevated, middle depressed) — a decisive "extreme volatility in either direction, not directional signal" artifact, distinct signature from SMH/credit-proxy's single-tail spikes |
| Nasdaq-100 vs. S&P 500 relative strength ("tech leadership") | n/a (own-index-vs-broad-market comparison) | Pooled clean null; marginal extreme-subset hit (p=0.042) failed both gradient (decile 8 negative, right before the decile-9 spike) and year-concentration (88% from 2 of 4 years) checks; directly contradicted by 2021's own strongly significant opposite-signed result |

**Pattern** (an early, partial 9-candidate snapshot of this pattern is in
`CROSS_ASSET_SIGNAL_FORWARD_PREDICTABILITY_SYNTHESIS_2026-08-07.md`, written mid-session before Template A grew
to its final 18 — corrected 2026-08-10; the table above, not that sub-document, is this project's complete,
authoritative Template A roster):
contemporaneous/premise relationships replicate cleanly and match literature almost every time; forward-predictive
versions never survive. Failure signatures: horizon non-monotonicity, year-to-year sign flips, extreme-subsets
failing to strengthen, and — newly identified this round — apparent multi-year consistency that turns out to be
driven by a handful of clustered events counted as if independent.

### Template B — Intraday, same-session, short-horizon MNQ-own-data signals (17 candidates, 16 failures, 1 suggestive-not-significant)

| Candidate | Result |
|---|---|
| Initial Balance extension + volume confirmation | Clean null, premise itself unconfirmed |
| Volume spike price-impact persistence (Kyle 1985) | Clean null, extreme subset doesn't strengthen |
| Corwin-Schultz illiquidity-spike reversal | **Looked like the session's cleanest result — was a lookahead bug (see §3)** |
| POC migration (intraday fair-value reversion) | Clean null |
| Intraday half-hour momentum (Gao/Han/Li/Zhou 2018, JFE-track) | Genuine top-tier source, corroborated on S&P 500 futures per the paper's own footnote — primary claim (first half-hour predicts last half-hour) wrong-signed/unstable across years and volatility-conditioning shape; an unplanned secondary result (prior half-hour predicts last half-hour) also fails on year-stability and correlation-vs-tradeable-P&L divergence |
| Timely Opening Range Breakout (Tsai et al. 2019, IEEE Access) | Real, directly on-topic source (tests NASDAQ futures specifically, same underlying index as MNQ) — clean null across all 4 tested probe times (1/5/15/30min) and all cost tiers; 83% daily signal-trigger rate itself undercuts the selectivity/informed-flow story before even reaching P&L |
| Unconventional-timeframe sweep (owner-directed: 2/7/13/22/37/47/67/90/113/150min vs. conventional 1/5/10/15/20/30/45/60min control, 2 mechanisms) | Own-data breadth test, not a single external source | ORB breakout: clean null at all 18 windows, both groups. First/last-N momentum: 3/18 windows crossed p<0.05 (60/113/150min), but all sign-flip in 2021 vs. 2020/2022/2023 and the largest windows (77% session coverage at 150min) are barely distinguishable from "does the day trend" — no support for the unconventional-beats-conventional theory in either mechanism |
| Bar-to-bar return autocorrelation sweep (owner-directed, 2nd pass, 16 bar lengths incl. 2/7/13/22/37/47/67/90min) | Real, classic microstructure literature (Lo & MacKinlay 1988) | Only 2 of 16 hit p<0.05, both CONVENTIONAL (1min, 15min), not unconventional. 1min "edge" (p=0.0000, n=396K) flips to a decisively significant loss the moment even the lowest realistic cost tier is applied — textbook statistical-significance-without-economic-significance from sample size alone, not noise, but not tradeable |
| Higher-timeframe (daily ADX) trend-regime gating lower-timeframe (30min ORB) execution — first genuine multi-timeframe test | Real practitioner heuristic (trade breakouts with the trend), Wilder's standard ADX thresholds, not fitted | Both regimes null (trending p=0.42, choppy p=0.54), direct difference null AND wrong-signed (trending underperforms choppy by −10.3pt, p=0.30); only significant sub-result (2020) also wrong-signed and 2020-artifact-pattern-consistent |
| Same daily-ADX regime gating half-hour momentum execution — second multi-timeframe test | Same regime infrastructure, different execution mechanism | Sign pattern superficially theory-consistent (trend +0.070, chop −0.065) but neither significant, trading rule shows zero P&L (+0.067pt, p=0.98), and the trending subset itself flips sign significantly between 2020 (+, p=0.002) and 2021 (−, p=0.009) — not a stable relationship |
| VIX-level regime (different dimension — expected volatility magnitude, not trend strength) gating both ORB and half-hour momentum — third/fourth multi-timeframe tests | Real idea: breakouts/momentum need enough realized range to clear costs | Both mechanisms null under both VIX halves; ORB difference wrong-signed (high-VIX underperforms low-VIX, −6.17pt, p=0.48); only significant sub-result (2020 high-VIX ORB) is the 5th confirmed instance of the 2020-COVID-artifact pattern this session |
| ADX regime gating VWAP-deviation reversion (Hyp L, already-falsified) — fifth multi-timeframe test, third distinct mechanism | Opposite-direction theory from ORB/momentum: mean-reversion should work better in chop, worse in trends | Clean null both regimes, direct difference wrong-signed both ways (trending +1.17pt, choppy −0.56pt — theory predicts the reverse), no year individually significant |
| Gap-magnitude regime (the session's most robust regime signal) gating 30min ORB — seventh regime-conditioning combination | Better-grounded than ADX/VIX: ORB needs realized range, gap magnitude directly validated to predict range | Clean, wrong-signed null (large-gap −4.63pt vs small-gap +1.52pt, diff p=0.46); only significant year (2020, 6th confirmed instance of the pattern) also wrong-signed. Even the best regime signal found this session can't rescue ORB — strengthens the case that ORB itself lacks a real edge on MNQ, independent of regime |
| Gap-magnitude regime gating momentum and VWAP-reversion — 8th/9th (final two) regime-conditioning combinations, completing the full 3×3 grid | Same robust regime signal, two remaining mechanisms | Both clean nulls at the primary check; year breakdowns show the same instability signatures (adjacent-year sign contradiction for momentum, single-year-only for VWAP-reversion) already seen throughout. **Grid complete: 8/9 combinations tested (ADX×3, VIX×2, gap-mag×3), all null** — regime-conditioning research line for these 3 mechanisms is now comprehensively closed, not just individually null |
| "Lunch effect" (quiet midday consolidation → afternoon resumption of morning trend) — **still open, not closed** | Real, specifically-named source (QuantPedia article) | Directionally consistent at every check tried (median split AND a more efficient continuous interaction regression), consistently short of significance (median-split p=0.083, interaction-coefficient block-bootstrap p=0.083) but 3/4 years individually same-signed — a real cautionary tale too: naive OLS on the interaction term showed p=0.002, looked decisive, but the properly-blocked bootstrap brought it back to borderline (p=0.083). Looks more like underpowered-by-sample-size than an artifact; flagged as priority for revisit if the corpus is ever extended |
| Round-number psychological price barriers (multiples of 50/100 points), tested with roll_adjust=False | Real academic mechanism (Donaldson & Kim, DJIA multiples-of-100 barriers; Osler, FX round-number effects) | 50pt grid clean null; 100pt grid shows a small, real "magnet" (not barrier) effect, significant at 3/4 horizons — but gross edge (+0.22pt/trade) flips to a significant loss at even the cheapest realistic cost tier (−0.28pt, p=0.004). Real, statistically genuine, economically untradeable — same signature as the 1min bar-autocorrelation catch |

**Pattern** (an early, partial 6-candidate snapshot of this pattern is in
`INTRADAY_MICROSTRUCTURE_SIGNAL_SYNTHESIS_2026-08-07.md`, written mid-session before Template B grew to its
final 17 — corrected 2026-08-10; the table above, not that sub-document, is this project's complete,
authoritative Template B roster): a second, distinct
structural null pattern from Template A — same-session, minutes-to-hours-horizon signals derived from MNQ's own
intraday data show no exploitable structure at this data resolution.

### Template C — Multi-day, MNQ's-own-price-action mechanisms (H_S's own bucket) (9 candidates: 1 success, 7 failures, 1 real-but-not-directional)

| Candidate | Result |
|---|---|
| Value Area breakdown reversion | **SUCCESS — Hypothesis S** |
| Market Profile day-type momentum (trend day → next-day continuation) | **Disconfirmed, wrong-signed** — reversal, not continuation |
| Moving-average-deviation ("stretch") reversion | Clean null, both directions, explicitly flagged never-tested-before |
| Day-over-day POC migration continuation | Clean null, no strengthening in extreme subset |
| Volume-price (accumulation/distribution) divergence | **Disconfirmed, wrong-signed** — weak-volume trends outperformed confirmed ones; real 2022 sign flip |
| Amihud (2002) illiquidity (|return|/volume) | Clean null, p=0.21-0.27 at all horizons, extreme-decile subset wrong-signed and not significant, year breakdown flips sign |
| Bollinger Bands: mean-reversion (backlog item #106, now closed) + squeeze/breakout (new) | Well-known indicator, staleness-gated low prior stated up front | Mean-reversion: clean, unstable null. Squeeze/breakout: DECISIVELY WRONG-SIGNED — squeeze precedes significantly LOWER, not higher, subsequent volatility (p=0.0000); breakout-direction continuation clean null |
| Realized volatility term structure (5d/60d ratio, own-data only) | Real, well-documented vol mean-reversion/regime-switching literature | Clean, unremarkable null at every check (pooled, extreme-subset, direction-conditioned, year breakdown) — no artifact requiring further chase-down this time |
| Overnight gap magnitude → same-day range (own-data only) — **real, robust, NOT a directional edge** | Real, extremely well-documented volatility-clustering literature (GARCH-family) | r=+0.36, p=0.0000, ALL 4 YEARS individually significant same sign — the session's most stable non-H_S result. Not a trading edge (magnitude not direction); reused as a regime signal instead — see Template B |

**Even the best-performing template settles to a similar overall hit rate once sampled enough** (1 success in
5 tries) — encouraging relative to the other templates (0-for-10, 0-for-4), but not a guaranteed vein either.

### Template D — Weekly/calendar-cadence events (5 candidates)

| Candidate | Result |
|---|---|
| Weekend gap (Friday close → Sunday reopen) | Real only in the 2 most volatile years (2020, 2022) — matches ordinary volatility-clustering, not a genuine weekend-specific mechanism |
| Monthly OpEx (3rd Friday) directional drift | First pass looked significant (p=0.01) — was a block-bootstrap-over-a-set-ordered-list artifact; corrected, not significant (p=0.061-0.054 across horizons) |
| Monthly OpEx (3rd Friday) volatility compression | **Initially reported as "real and robust" (p=0.0004, n=47) — subsequently shown to be a generic day-of-week volatility confound, not an options effect (see §3, catch #6). Closed, not a finding.** |
| Post-FOMC drift/continuation | Clean null, distinct from the already-falsified pre-FOMC Hypothesis F |
| Pre-holiday effect (actual NYSE/CME holiday calendar) | Clean null, p=0.25/0.60/0.96, tested with an explicitly lowered staleness-gate prior |

### Template E — Index-construction/breadth and institutional-flow signals (2 candidates)

| Candidate | Result |
|---|---|
| Cap-weighted vs. equal-weight NDX breadth (QQQE vs. MNQ) | Structurally different from Template A (internal weighting comparison, not external market) but same instability signature — clean null |
| Leveraged ETF (TQQQ/SQQQ) daily rebalancing flow | Genuine academic source (Cheng & Madhavan 2009); marginal (p=0.0496 overall, but the extreme-move subset — the strongest test — doesn't clear significance, p=0.085); a real alternative explanation (generic trend continuation) can't be ruled out |

### Template F — Anchoring/reference-point signals (1 candidate)

| Candidate | Result |
|---|---|
| 52-week-high proximity momentum | Genuine top-tier academic source (George & Hwang 2004, *Journal of Finance*). Striking first-pass result (calendar-year-demeaned r=−0.398, p<0.0001) was a look-ahead artifact — corrected to a causal, trailing-window version: pooled null, year breakdown mixed, extreme subset flips sign. Genuinely inconsistent, closed |

### Template G — MBO (market-by-order) order-flow signals (3 candidates, all null) — new this round, first non-OHLCV data source used all session, arc now COMPLETE

| Candidate | Result |
|---|---|
| Order-flow imbalance (buy-aggressor vs. sell-aggressor volume, Kyle 1985 family) — single-day AND accumulated 5-day | Real mechanism, genuinely new data dimension. First pass's side-mapping (BID/ASK → buy/sell) was empirically caught backwards via a strongly wrong-signed premise check (r=−0.33, p=0.0000) — corrected and re-verified (r=+0.33, p=0.0000). Escalated from a weekly-sampled tractability check to a FULL consecutive-day run (312/314 days) — premise holds at scale (r=+0.328, p=0.0000, n=311), single-day predictive claim is a clean, WELL-POWERED null (r=+0.048, p=0.354, tight CI). Accumulated 5-day OFI also clean null (r=−0.006, p=0.88) |
| First-hour (09:30-10:30 ET) session-windowed OFI predicting the REST of that same day — genuinely multi-timeframe (MBO signal → intraday OHLCV target) | Same verified extraction/side-mapping, reused directly | Clean null throughout: r=+0.039 (p=0.435, n=259), extreme-subset not significant (p=0.165), trading rule essentially zero P&L (+0.85pt, p=0.908) |
| Large-vs-small trade-size-split OFI (contested "informed size" vs. "stealth trading" literature, tested honestly for both directions) | Same infrastructure, size-filtered aggregation | Both clean nulls (large p=0.74, small p=0.23); the two categories genuinely diverge (76.8% same-sign agreement, r=0.60 — not a redundant re-test) but neither predicts. **Completes 4 distinct OFI constructions this session, all well-powered (n≈259–311), all null — the MBO order-flow-imbalance research line is comprehensively closed** |

### H_S follow-up diagnostics (not new candidates, robustness checks on the existing success)

Does H_S's own edge depend on monthly-OpEx timing? Tested directly: no significant difference between
near-OpEx and away-from-OpEx bets (p=0.564) — a reassuring robustness result for H_S, not a new lead, and
unaffected by the OpEx volatility-compression correction above (this diagnostic tests H_S against calendar
timing directly, not against the now-corrected mechanism explanation).

### External validation

An independent, non-peer-reviewed academic preprint (Mesfin 2026, arXiv 2605.04004) tested 14 signal families
on 947 days of 5-minute MNQ bars with a rigorous walk-forward/cost-inclusive standard — **all 14 failed**,
independently corroborating this project's own repeated finding. Two impressive-looking signals in the same
paper were correctly not pursued: the paper itself states they are unverified claims from a separate,
unpublished research program, not part of its own tested methodology. See
`EXTERNAL_ACADEMIC_CORROBORATION_MESFIN_2026.md` for full detail.

### Two full source-avenues re-audited and confirmed exhausted, not merely assumed so

- **The v14.0-era two-book microstructure framework** (Harris; Lehalle & Laruelle — 19 candidate ideas). Checked
  `MBO_HYPOTHESIS_COMPLETE_AUDIT.md` before spending effort re-reading either book: all 19 ideas are already
  resolved (17 tested and closed, one excluded by deliberate policy, one shown to duplicate an already-answered
  question three separate ways). Nothing left there.
- **Kevin Davey's books** (`Algo Trading Cheat Codes`, `Entry and Exit`). One explicitly-flagged, never-tested
  candidate found and tested (MA-stretch, above) — the only outstanding item; now closed.

### One data blocker, later resolved with a disclosed free proxy

High-yield credit spread (ICE BofA OAS, FRED series BAMLH0A0HYM2) — paywalled: FRED capped free history to a
rolling 3-year window; full 2020-2023 history is a commercial ICE Data Indices product. Confirmed blocked via
web search and a direct ALFRED-archive attempt. **Later revisited with a free ETF proxy** (HYG vs. IEF relative
performance, standing in for the same credit-stress concept) — see Template A's credit-proxy row: pooled null,
one extreme-subset artifact (2020-COVID-crash-dominated), one weak/inconsistent but theoretically-correctly-
signed full-range signal, not elevated to a finding.

### A second data blocker, still open

VIX futures (VX) daily front/second-month term structure — five free sources tried (CBOE's own CDN archive,
CBOE's current historical-data page, stooq.com, Nasdaq Data Link/Quandl, GitHub mirrors), all blocked or
insufficient. See `reports/VIX_FUTURES_TERM_STRUCTURE_DATA_BLOCKER.md`. Unlike the HY credit spread, no
adequate free proxy was found (the already-closed VIX9D-VIX spot-index-slope candidate is a related but
distinct object, not a substitute for the actual futures curve this candidate needs). Ready to test immediately
if the owner obtains a small daily VX front/second-month CSV from any source.

---

## 2. What this adds up to

**55 candidates tested this session across seven templates (CORRECTED 2026-08-10: the original text said "56,"
which did not match its own breakdown below — 18+17+9+5+2+1+3=55, and every individual template subtotal was
verified against its own section's table, so the itemized breakdown is treated as authoritative, not the
headline figure) — 18 Template A + 17 Template B + 9 Template C
(7 failures + 1 success + 1 real-but-not-directional) + 5 Template D + 2 Template E + 1 Template F + 3
Template G (new, MBO-based, arc complete), one of Template D's five since corrected from an apparent secondary finding to
a closed confound; one of Template A's eighteen — yield curve — genuinely inconclusive rather than
falsified, per corpus-length limits; one of Template B's seventeen — lunch effect — suggestive-not-
significant [**UPDATE 2026-08-10: formally tested as Hypothesis T on the 2024 validation block and closed,
NOT SUPPORTED at p=0.0504 — a borderline near-miss, correctly signed and consistent with this session's own
estimate; see `reports/PHASE5_HYPOTHESIS_T_RESULTS.md`, no longer "still open"**]), plus 1 disclosed data
blocker still open (1 resolved via a free proxy), 1 H_S robustness diagnostic, and 1 independent external
academic corroboration.** Two entire prior-research avenues (the MBO microstructure framework, the Kevin
Davey books) independently re-confirmed exhausted rather than assumed. This is, by a wide margin, the most
extensive single-session edge-hunting effort in this project's history.

**Post-closure addendum, 2026-08-10/11 (owner directed MNQ hunting to resume after the XAU/USD track's own
discovery effort thinned out)**: Hypothesis T (lunch-effect continuation, 2024 validation block, NOT SUPPORTED
borderline p=0.0504) and Hypothesis U (Asian-session-to-London-session liquidity-vacuum reversion, correctly
signed but FALSIFIED p=0.2788, mechanism precedent from XAUUSD H2) are genuine 56th and 57th candidates, tested
and closed after this document's own original session — not folded into the "55" figure above, which describes
that specific session's own count. Four Stage 2 execution-structure/stop-design diagnostics on the
already-validated H_S were also run (delayed-confirmation entry, early VAL-recovery exit, hybrid stop,
penetration-scaled stop — all diagnostic, none touching the variant budget; see
`reports/HYPOTHESIS_S_CONSOLIDATED_STATUS.md` for the full roster, which now closes out Phase 8's entire
originally-flagged stop-design follow-up list). Also found and fixed along the way: `config/project_config.yaml`'s
variant-budget bookkeeping had gone stale; reconciled across both new trials. Hypothesis U was deliberately the
last trial in the then-declared 45-trial MNQ budget — it became genuinely exhausted, 0 remaining.

**Further addendum, 2026-08-12: the owner explicitly authorized raising the budget** ("continue finding new
MNQ mechanisms, lets hunt," given in direct response to being told the 45-trial ceiling was the blocker) — per
RESEARCH_RULES.md v17.3, raised to **55**, a deliberate +10 increase, not open-ended. **Hypothesis V** (pre/post-FOMC
volatility regime — the MNQ analog of XAU/USD's own single strongest result, H12, and its NFP generalization,
H30) was tested under the new ceiling and found **SUPPORTED, DESCRIPTIVE ONLY**, decisively (diff-in-diff =
+0.000778, p=0.0000, all 31/31 verified FOMC dates matched) — a genuine gap closed in MNQ's own research
history: the closed Hypothesis F tested FOMC *drift* only (falsified); no prior MNQ hypothesis had tested FOMC
*volatility regime* specifically, despite it being this project's own best-validated event-driven mechanism
type on the sibling track. Like XAU/USD's H12/H30, this is a real, decisive statistical fact with no options
data to monetize it — not a Category A/B/C classification.

Immediately followed by **Hypothesis W** (pre/post-NFP volatility regime, generalizing V exactly as XAU/USD's
own H12→H30 pattern), which caught a real bug before producing a result: the NFP release-date calendar built
for XAU/USD H30 only covered 2004–2018, with zero overlap with MNQ's own 2020–2023 sample. Fixed by extending
`scripts/download_nfp_calendar.py` through 2023 (240/240 months found; the original 180 pre-2019 rows verified
unchanged, so XAU/USD H30 is unaffected) before rerunning. Result: **SUPPORTED, DESCRIPTIVE ONLY**, decisively
(diff-in-diff = +0.000272, p=0.0000, 48/48 NFP dates matched) — a smaller but still highly significant effect
than FOMC's, mirroring the same relative FOMC>NFP ordering XAU/USD's own H12/H30 pair showed, a genuine
cross-track, cross-instrument consistency check on the underlying mechanism. **47 of 55 genuine trials used, 8
remaining.**

**Hypothesis X** followed: thin-volume large-move reversion (Amihud illiquidity), the MNQ analog of XAU/USD
H29 — motivated by MNQ having genuine, consolidated exchange volume rather than XAU/USD's feed-specific
Dukascopy figure, a real data-quality advantage. Result: falsified, but genuinely underpowered (n=14, even
smaller than XAU/USD's own n=51) — MNQ's 4-year development block turned out to be the binding constraint for
this rare double-conditioned (large-move AND thin-volume) event, not signal quality; the data-quality advantage
didn't translate into a more decisive test because there simply isn't enough MNQ history for this specific
construction. **48 of 55 genuine trials used, 7 remaining.**

**Hypothesis Y** followed: weekly return short-term reversal, the MNQ analog of XAU/USD H33, genuinely distinct
from MNQ's own already-closed Hypothesis N (long-horizon momentum, a different side of the same broader
academic literature). Result: falsified, correctly signed but not significant (r=−0.0161, p=0.7924, n=207).
Both tracks now agree the classic short-term reversal literature has no traction at the weekly horizon on
either instrument — a reasonable template to deprioritize going forward absent a genuinely new angle.
**49 of 55 genuine trials used, 6 remaining.**

**Hypothesis Z** followed: pre/post-CPI volatility regime — a third scheduled-event generalization (after
FOMC/V and NFP/W), and the **first CPI test on either track** (XAU/USD's own H12/H30 covered FOMC and NFP
only). Required genuinely new data acquisition — a CPI release calendar, built via the same proven BLS-archive
method as the NFP calendar (`scripts/download_cpi_calendar.py`, 48/48 months found cleanly). Result:
**SUPPORTED, DESCRIPTIVE ONLY**, decisively (diff-in-diff = +0.000202, p=0.0000, 47/48 CPI dates matched). MNQ
now shows a clean, sensible relative ordering across all three tested event types — FOMC (~50× baseline) > NFP
(~6×) > CPI (~4.6×) — mirroring XAU/USD's own independent FOMC>NFP ordering. Combined, this is real,
converging evidence across two structurally different instruments and three distinct scheduled-event types
that this volatility-regime mechanism is a general, robust phenomenon, not specific to any one event or
market. Per Hypothesis Z's own pre-registration, this is intended as the last vol-regime generalization for
now, absent a new reason to test a fourth event type. **50 of 55 genuine trials used, 5 remaining.**

**Hypothesis AA followed — the owner explicitly directed a pivot away from gold-derived mechanisms toward
genuinely MNQ-native, freshly-discovered ones.** A WebSearch discovery pass on Nasdaq-100/MNQ-specific
mechanisms (not general equity literature already mined via the original 56-candidate catalog) surfaced a
specifically-cited practitioner claim: NVIDIA's own earnings, given its outsized and growing Nasdaq-100 weight,
have become disproportionately market-moving for the whole index. Built a ground-truth NVIDIA earnings-date
calendar directly from SEC EDGAR's own 8-K filing history (Item 2.02, "Results of Operations," 17 dates
2020-2023, `scripts/build_nvda_earnings_calendar.py`) — not a third-party list. Result: **SUPPORTED,
DESCRIPTIVE ONLY**, decisively (diff-in-diff = +0.000216, p=0.0000, 17/17 dates matched). A genuinely new
mechanism family — single-constituent concentration risk within a market-cap-weighted growth index — that
could not have come from the gold track by construction, and with a genuinely different effect shape than
V/W/Z: because NVIDIA reports after the close, the effect shows up as *resistance to the normal post-close
volatility decay* rather than an outright spike within one clean intraday window. **51 of 55 genuine trials
used, 4 remaining.**

**Hypothesis BB followed**: secular growth (2020 vs. 2023) in MNQ's closing-volatility premium, a correlational
proxy for growing 0DTE index-options gamma-hedging flow (cited academic literature: Brogaard/Han/Won 2024,
Adams/Fontaine/Ornthanalai) — genuinely MNQ-native, its own causal-attribution limitation disclosed *before*
running it. Result: falsified, decisively wrong-signed (the ratio fell from 1.57 to 1.19, p=0.0000, opposite
the predicted growth). Almost certainly the disclosed confound materializing: 2020 was the COVID-crash year,
whose broad-based extreme volatility has nothing to do with 0DTE growth (negligible that year regardless) and
likely swamps whatever real effect might exist. An honest, informative negative result, not silently reframed.
**52 of 55 genuine trials used, 3 remaining — critically scarce.**

**No candidate was rejected by category** (RESEARCH_RULES.md §0.7 — each failed on its own, individually-checked merits,
not by association with a template that failed elsewhere). But the templates themselves are now well-enough
sampled that RESEARCH_RULES.md §0.21's resource-allocation principle applies: continuing to generate one-off Template
A/B variants has a demonstrated, repeated low hit rate and should be deprioritized relative to genuinely
different approaches, without being declared permanently closed.

---

## 3. Six real methodology catches — a genuine output of this session, not overhead

Doing this much testing surfaced six separate near-misses where a result *looked* real and wasn't. Five were
caught before being reported; the sixth is more consequential — it corrects a result that had already been
reported as solid:

1. **Hypothesis R's bet-independence flaw.** 394 raw daily "bets" were 76% overlapping, not independent;
   corrected, the joint decision rule failed (though the surviving 5-day-only component became Hypothesis S).
2. **Corwin-Schultz's lookahead bug.** The spread estimator's own indexing secretly used bar i+1's data;
   using it as a live trigger produced the session's most convincing-looking false positive (p<0.0001
   everywhere), which completely vanished once corrected. `engine/features/corwin_schultz.py` is now patched
   with an explicit warning for any future caller.
3. **VIX9D−VIX term-structure slope's clustering artifact.** A seemingly clean, monotonically-strengthening,
   multi-year-consistent result (n=101 "extreme" days) was really ~9 genuine volatility events counted as if
   independent; corrected, p=0.084, not significant.
4. **Monthly OpEx's block-bootstrap-over-a-set artifact.** Iterating dates from a Python `set` (no guaranteed
   order) while block-bootstrapping assumed a temporal structure that wasn't there; a seemingly significant
   directional result (p=0.01) corrected to not significant (p=0.061-0.054 across horizons) once dates were
   sorted and the bootstrap made properly i.i.d.
5. **52-week-high proximity's calendar-year-demeaning artifact.** A striking within-year relationship
   (r=−0.398, p<0.0001) required knowing a full calendar year's average — including future days — to compute.
   Corrected to a causal trailing-window version: the result became inconsistent across every check (pooled
   null, mixed year breakdown, sign-flipped extreme subset).
6. **Monthly OpEx's volatility-compression finding was a day-of-week confound, not an options effect —
   caught after already being reported as "real and robust."** `MONTHLY_OPEX_EVIDENCE_GATHERING.md` §2
   originally found MNQ's range measurably wider before monthly OpEx than after (p=0.0004, n=47) and reported
   it as a genuine secondary finding. Extending the same construction to *every* Friday (a legitimate
   replication attempt, more events on the same claimed mechanism) reproduced an equally strong result
   (n=201, p=0.0000) — then running the identical construction on every other weekday as a control (which the
   original test never did) showed **every single weekday** produces a significant effect, with the sign
   flipping systematically by day (Mon/Tue/Wed range-expansion, Thu/Fri range-compression) — a well-known,
   generic intra-week volatility cycle. Directly confirmed: OpEx Fridays (n=47, mean −54.04) vs. ordinary
   Fridays (n=154, mean −49.70) are statistically indistinguishable (p=0.804). See
   `MONTHLY_OPEX_EVIDENCE_GATHERING.md` §5 for the full correction.

**The common thread**: every one of these was caught by the same discipline — treat an unusually clean or
convenient result as a prompt for *more* scrutiny, not less, and check bet-independence, look-ahead validity,
real-time computability, and (per catch #6) whether a claimed mechanism-specific effect actually has a
mechanism-neutral control it was never checked against. Two feedback memories now encode this for future
sessions: verifying reused infrastructure's causality, and the boundary-case discipline more generally. Catch
#6 is the most important precedent of the six: **a result already written up and cited elsewhere as real was
still wrong**, and was only caught because a later, unrelated replication attempt happened to include a
control the original never ran — a reminder that "already reported" is not the same as "verified," and that
genuine replication attempts are worth doing even for findings that already look solid.

---

## 4. What's genuinely still open for future hunting

Per §0.21, these are *not* templates worth repeating with another one-off variant — they are the comparatively
unexplored directions this synthesis points toward:

- **Genuinely new academic/practitioner literature, read and tested one at a time, with full rigor.** Round 3
  demonstrated this works as a source of fresh candidates (it surfaced 2 genuine finds brainstorming never
  reached) even though neither survived — the method is validated, it just needs to keep running.
- **Genuinely longer horizons** (weekly+) with a real, specific, stated-in-advance mechanism — the one attempt
  this session (weekend gap) turned out to be volatility-clustering in disguise, not a clean test of the
  category.
- **All six templates sampled this session (A-F) now show the same pattern**: real premises, no surviving
  forward-predictive edge, once enough tries accumulate. Template C (multi-day, own-price-action) still has
  the best hit rate (1/5) but is no longer the obviously under-explored option it was early on. Further
  hunting from here needs a different kind of input each time — a new source, new data, or real time passing
  — not another one-off variant pattern-matched against what's already been tried.
- **A real, non-directional finding worth remembering — corrected from an earlier misattribution**: MNQ's
  daily range follows a robust, generic day-of-week volatility cycle (range expands Mon/Tue/Wed, compresses
  Thu/Fri; p<0.0001, n≈200-207 per weekday) — **not**, as originally reported, an options-expiration-specific
  effect (see §3, catch #6). Near-certainly a well-known, stale microstructure regularity (RESEARCH_RULES.md §0.7's
  staleness gate) rather than a fresh discovery, and not independently verified against the broader literature
  here — but worth remembering accurately, since it could still inform position sizing or timing decisions
  independent of any options connection.

## 5. Process note for future sessions

Round 3 (the owner-directed "real research pass") is worth naming as a template for how to resume hunting
after brainstorm-driven candidate generation plateaus: (1) search genuinely new academic/practitioner sources,
not just re-derive ideas from the same mental model; (2) read the actual source, not just a search snippet,
before building a test; (3) hold literature-sourced candidates to the exact same rigor as everything else —
being a *Journal of Finance* paper didn't exempt the 52-week-high candidate from the same bet-independence/
look-ahead scrutiny that caught four other near-misses this session. This produced two genuine finds in one
short pass; it is a repeatable move, not a one-time lucky search.

This document should be updated, not left to go stale, the next time a new candidate is tested — per RESEARCH_RULES.md
§0.11's own documentation-synchronization discipline.
