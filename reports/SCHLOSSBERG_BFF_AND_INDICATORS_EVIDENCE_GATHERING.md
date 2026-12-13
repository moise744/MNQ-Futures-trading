# Evidence-Gathering: Boris Schlossberg (BKForex) — Proprietary Indicators Paywalled; One Attributable Rule Tested, Significantly Wrong-Signed

**Not a pre-registered hypothesis test.** Owner-requested, specifically naming the "BFF Indicator."

## 1. What was found, and the honest limitation stated up front

Boris Schlossberg (BK Asset Management / BKForex, co-founder with Kathy Lien) publishes several named,
proprietary TradingView indicators: **BFF** ("blending breakout signals with dual moving averages," a
color-coded dot system, marketed as usable on "US30 and Nasdaq" among other markets), **FlowTrader**
("proprietary script... to trade Flow Levels," described in updates as "trend regime changes," "break-out
trades," "flow structure" — a level/support-resistance system, not order-flow data despite the name),
**Run.Trader** ("buys retraces in an uptrend and sells rallies in a downtrend at oversold/overbought points"),
and **BK Scalp Filter/Signal Trader** ("scalp tops and bottoms on intra-day charts").

**All four are invite-only, paid Pine Scripts.** Verified directly via each listing page: none discloses its
exact rule, threshold, or formula — TradingView's own access-restriction notice states these require author
authorization (typically after payment) and cautions that users must "fully trust its author" without seeing
the code. No primary-source explanation of BFF's exact dot-generation logic was found anywhere public.

**Reconstructing "BFF" from its marketing description would mean testing an invented guess wearing his name —
the same epistemic trap already explicitly avoided for Elliott Wave earlier this session.** That is not done
here. Separately, Run.Trader's description ("buy retraces in an uptrend, sell rallies in a downtrend at
oversold/overbought points") and FlowTrader's ("flow levels"/support-resistance framing) both map onto
already-considered territory in this project's own history — trend-plus-pullback ("EMA trend/pullback" family,
already flagged in `PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` as lacking a named loser beyond generic chart-pattern
language) and generic level-based support/resistance (Fibonacci/round-number family) respectively — so neither
warrants a separate new test even if their exact rules were public.

## 2. What WAS tested: a specific, attributed, third-party description of his general approach

A secondary source (EBC Financial Group's explainer article on his approach, found via web research, not
BKForex's own proprietary code) states a specific, precise, objectively testable rule distinct from any of the
named indicators above: **"A long is triggered when price breaks above the upper Bollinger Band with RSI
confirming strength (above 50), while a bearish breakout setup uses the lower band and RSI below 50."**
Flagged honestly: this is a secondary-source characterization of his general approach, not a verified
decompilation of BFF or any named indicator — treated with the same rank-6, hypothesis-generator-only status
as every other practitioner-adjacent source (RESEARCH_RULES.md §0.12), no more and no less.

**Mechanism** (§0.6, independently developed): Bollinger Bands are volatility-adaptive (band width scales with
recent realized volatility), so a breakout is a statistically unusual move relative to recent conditions, not
an arbitrary fixed distance — distinct from Hypothesis C's fixed 30-minute opening range. The RSI>50/<50 filter
requires directional momentum agreeing with the breakout. **Named loser**: participants slow to recognize a
volatility-adjusted, momentum-confirmed breakout, who provide continuation liquidity as the move extends.

**Distinct from prior work**: Hypothesis C tested a *fixed* opening-range breakout (falsified); this uses
volatility-adaptive Bollinger Bands. Hypothesis O used RSI(80/20) as a *reversal* trigger (betting against
extremes, falsified); this uses RSI>50/<50 as a *continuation* directional filter — the opposite
interpretation of the same indicator.

**Staleness gate (§0.7), stated in advance**: Bollinger Band breakout + RSI confirmation is textbook, decades-
old technical analysis — at least as high a staleness prior as any candidate tested this session.

## 3. Method

Standard, un-tuned default parameters (Bollinger 20-period/2-std, RSI 14) on the full 2020-2023 1-minute
development block. Fresh-crossing signal (fires once per breakout, same discipline as Hypotheses L/O/MSS):
long when close crosses above the upper band AND RSI(14) > 50; short when close crosses below the lower band
AND RSI(14) < 50. Markout from the signal bar's close at 5/15/30/60-minute horizons against the standard
unconditional baseline.

## 4. Results

**Detection**: 39,255 long signals, 40,350 short signals (79,604 total).

| Horizon | n | Mean | 95% CI | p | Baseline | Excess |
|---|---|---|---|---|---|---|
| 5m | 79,604 | **-0.158** | [-0.254, -0.065] | **0.001** | +0.026 | -0.183 |
| 15m | 79,604 | **-0.237** | [-0.411, -0.068] | **0.004** | +0.076 | -0.313 |
| 30m | 79,604 | -0.108 | [-0.353, +0.132] | 0.378 | +0.153 | -0.261 |
| 60m | 79,604 | -0.061 | [-0.411, +0.278] | 0.697 | +0.306 | -0.366 |

**Significantly negative at 5m and 15m, not just null.** Betting the breakout-continuation direction this rule
implies loses money beyond baseline, with a well-powered sample (n=79,604).

## 5. Interpretation

Same disposition class as this session's Market Structure Shift result: a mechanical, momentum-confirmation
breakout rule shows a statistically real effect in the *opposite* direction from what the rule's own logic
would predict. The likely honest reading: at 1-minute resolution, Bollinger Band breakouts confirmed by RSI
direction are common (79,604 in 4 years — roughly one every 18 bars) and capture routine volatility expansion
that tends to mean-revert in the short term rather than genuinely persist, the opposite of the "buy strength"
philosophy this rule operationalizes. Per RESEARCH_RULES.md §0.7's discipline (applied consistently throughout this
session — VIX, SKEW, Market Structure Shift), **this wrong-signed result is not adopted as a new "fade the
breakout" candidate** on the strength of this same look at the data.

## 6. Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. The one testable,
attributable rule found is closed — significantly wrong-signed, well-powered. BFF, FlowTrader, Run.Trader, and
BK Scalp Filter/Signal Trader remain genuinely untestable as stated: proprietary, paywalled, no public rule —
this is a **methodology blocker**, not a rejection on the merits, parallel in kind to this project's existing
data blockers (options open interest, QQQ flow) under RESEARCH_RULES.md §0.18's disclosure discipline. If the owner
can obtain access to any of these indicators' actual logic (e.g., through a paid BKForex membership), that
would resolve the blocker and allow a genuine test.
