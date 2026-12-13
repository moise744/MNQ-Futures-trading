# Evidence-Gathering: VIX-Level Regime Gating Intraday Execution (ORB and Half-Hour Momentum) — Clean Null, Both Mechanisms

**Owner-directed multi-timeframe research design, third pass**: a genuinely different regime dimension from
the already-tested ADX (trend-strength/directional persistence) — **VIX level** (options-implied,
forward-looking expected volatility *magnitude*, a different axis entirely), gating the same two intraday
execution mechanisms already tested this session (30min ORB; half-hour first/last-N momentum).

## 1. The claim

Mechanism (0.6): both breakout and momentum strategies need enough realized intraday movement to overcome
transaction costs and noise. In low-VIX ("quiet") regimes, intraday ranges may be too compressed for either
signal to clear costs; in high-VIX regimes, larger realized ranges could make the same signal more
exploitable — a real, common idea, distinct from the trend/chop story already tested with ADX. VIX level
lagged 1 day (yesterday's close, known before today's session), split at the sample's own median (21.40, not
fitted/optimized) into high/low halves. Reused the exact ORB and momentum constructions already built this
session (0.11).

## 2. Results

**Part 1 (ORB)**: unconditional consistent with the already-known null (n=1002, mean=−1.86pt, p=0.656).
High-VIX half: mean=−4.94pt, p=0.474. Low-VIX half: mean=+1.24pt, p=0.780. Direct difference (high minus low):
−6.17pt, p=0.480 — **not significant, and wrong-signed** relative to the "breakouts need volatility" theory
(high-VIX underperforms low-VIX, if anything). Year breakdown of the high-VIX subset: only 2020 is
significant (mean=−25.89pt, p=0.0073) — again wrong-signed, and this is the **fifth** instance this session of
the 2020-COVID-crash-and-rebound regime dominating an extreme/conditioned subset (weekend gap, DAX spillover,
HYG/IEF credit proxy, the ADX-regime ORB test, now this).

**Part 2 (half-hour momentum)**: unconditional null as expected (r=+0.0065, p=0.892). High-VIX half: r=+0.045,
p=0.475. Low-VIX half: r=−0.090, p=0.076 — closer to conventional significance but does not cross it, and not
pursued with further sub-checks since it doesn't clear the primary threshold.

## 3. Disposition

**Closed. VIX-level regime does not rescue either intraday mechanism**, joining the ADX-regime result: two
genuinely different higher-timeframe regime dimensions (directional persistence, expected volatility
magnitude), tested against two genuinely different intraday execution mechanisms (breakout, momentum) — four
regime-conditioning combinations total this session, all clean nulls. The 2020-concentration pattern continues
to be the dominant confound whenever any subset conditioning is applied to this corpus, now confirmed five
separate times — worth treating as a standing, load-bearing fact about this specific 2020-2023 dataset rather
than re-deriving it each time. No variant-budget cost.
