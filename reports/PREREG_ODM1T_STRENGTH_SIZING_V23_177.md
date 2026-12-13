# PREREG v23.177: signal-strength risk tiers for ODM1-T, $200 account, two-era (tactics loop, tick 3)

**Written 2026-10-19 00:03 Kigali, before running.** The R series is as in v23.175. STRONG = an opening move above the causal 90th percentile (`entries()` 'strong' flag); about 10% of signals.

**Schemes:**
- **S0:** 5% on every signal.
- **T1:** 8% on STRONG, 4.5% otherwise (average risk about 5%).
- **T2:** 10% on STRONG, 4% otherwise.
- **T3:** trade STRONG only, at 5% (far fewer trades).

**Criterion:** a scheme beats S0 if its 3-year median is higher **and** P(≤ $50) is ≤ S0's + 1 percentage point. Select on era A; validate on era B (backtest edge). The realistic edge is reported as a stress.

**Also reported:** mean R of STRONG vs normal signals per era (the evidence behind any tiering).

Engineering only. No rescue.
