# Evidence-Gathering: Bollinger Bands — Two Distinct Claims, Both Cleanly Disconfirmed (One Decisively Wrong-Signed)

**Not a pre-registered hypothesis test.** Closes real backlog debt: catalog item #106/Q_HM27.1
(`PHASE1_KNOWLEDGE_MAP.md`, `PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md`) flagged Bollinger Band mean-reversion
as "a low-prior baseline check, not a priority" and left it untested for the whole project's history — closed
here, plus a second, distinct claim (squeeze/breakout) not previously catalogued. **Explicit staleness-gate
scrutiny stated up front** (0.7): Bollinger Bands are among the most well-known retail technical indicators
in existence, tested with an appropriately low prior.

## 1. Claim A — mean-reversion (previously catalogued, now closed)

Mechanism: price touching/exceeding a Bollinger Band (2 std devs) marks a statistically extended level where
mean-reversion pressure should dominate. Daily MNQ bars, 20-day bands, 2020-2023.

**Result: clean null, unstable sign**: 5d r=+0.012 (p=0.80, momentum-signed), 10d r=+0.046 (p=0.50,
momentum-signed), 20d r=−0.012 (p=0.86, reversion-signed) — no horizon significant, sign flips across
horizons. A direct trading-rule test (fade the top/bottom decile %B extremes, 10d hold) shows a loss, not
significant (n=122, mean=−33.48pt, p=0.619).

## 2. Claim B — squeeze precedes volatility expansion (new)

Mechanism: volatility is regime-switching/mean-reverting (GARCH clustering); a period of unusually compressed
band width ("squeeze," bottom decile of trailing 120-day bandwidth) should precede an expansion. 152 squeeze
days identified.

**Result: decisively wrong-signed.** Post-squeeze 10-day realized volatility (mean=0.00960) is *lower* than
non-squeeze realized volatility (mean=0.01303) — the direct difference test confirms this is not noise:
**−0.00343, p=0.0000**. Squeeze periods in this corpus precede significantly *calmer*, not more volatile,
markets — the opposite of the "coiled spring" theory this indicator is built around. This likely reflects
ordinary volatility persistence/clustering dominating at the 10-day horizon (calm regimes tend to stay calm
longer than the squeeze theory's implicit "compression must resolve soon" framing assumes), rather than any
genuine predictive breakout-timing signal.

**Breakout-direction continuation** (does the direction price broke out of a squeeze predict continuation):
clean null at every horizon (5d p=0.94, 10d p=0.59, 20d p=0.35), all positive but nowhere near significant.

## 3. Disposition

**Both claims closed.** Claim A (mean-reversion) is an unremarkable clean null, exactly matching the low
prior already logged for this indicator family. Claim B (squeeze/breakout) is more interesting — not a clean
null but a **decisive, highly significant disconfirmation in the wrong direction**: the specific mechanism
this indicator is built around (compression precedes expansion) does not hold on MNQ's daily bars; if
anything the opposite is true. Real backlog debt (#106) is now closed rather than left as a "someday" item.
No variant-budget cost.
