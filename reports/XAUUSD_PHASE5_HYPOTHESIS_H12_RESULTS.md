# XAU/USD Phase 5 — Hypothesis H12 Results: Pre/Post-FOMC Volatility Compression–Expansion — SUPPORTED (descriptive only)

**Track:** XAU/USD. **Phase:** 5. **Pre-registration:** `reports/XAUUSD_PHASE5_HYPOTHESIS_H12_PREREGISTRATION.md`, frozen before this test ran, including an explicit up-front statement that this hypothesis cannot reach Category B/C under this track's currently-owned data.

## Result — the strongest statistical result in this track so far

**Gate 1 PASSES, decisively.** Difference-in-differences — `(post-FOMC-window vol − pre-FOMC-window vol)` vs. the same difference on ordinary non-FOMC weekdays — 2008–2018:

- Mean (post − pre) volatility on FOMC days: **+0.000427** (per-minute log-return std, 14:00–15:00 ET window minus 13:00–14:00 ET window)
- Mean (post − pre) volatility on non-FOMC weekdays: **−0.000043**
- **Difference-in-differences: +0.000470**, 95% CI **[+0.000396, +0.000531]**, **p = 0.0000**

n=88 FOMC days (all 88 had valid pre/post window data — full coverage) vs. 2,782 non-FOMC weekdays. The confidence interval sits entirely above zero with real separation from it — this is not a borderline call.

## What this is, and — deliberately, per the pre-registration's own up-front limit — what it is not

**This is a real, statistically decisive finding**: realized volatility genuinely compresses in the hour before a scheduled FOMC statement and expands sharply in the hour after, well beyond whatever generic early-afternoon volatility pattern exists on an ordinary day. This lines up with strong theoretical priors from the general event-driven volatility literature and is, unsurprisingly, the cleanest statistical result this track has produced — a well-evidenced, mechanistically obvious phenomenon (uncertainty resolution) should be easier to detect than the more speculative candidates tested so far.

**It is explicitly not a Category B or C finding, and must never be reported as one.** As stated in the pre-registration before this test ran: a realized-volatility-regime pattern has no direct spot-instrument trading rule. Monetizing "volatility will expand at a known time" requires an options structure (e.g., a straddle around the event), and this project does not own options-market data (RESEARCH_RULES.md 0.18 — a disclosed, not silently ignored, data gap). **No P&L, Sharpe ratio, or trading claim is made anywhere in this report.**

## Practical use — a regime-conditioning input for future work, not a strategy of its own

The honest, useful next step for this finding is **not** to try to force it into a spot-directional rule — that would misuse a volatility finding as if it were a directional one. Its legitimate future use is as a **regime-conditioning input**: e.g., a future spot-directional hypothesis could condition its position sizing, stop width, or entry timing on FOMC-window proximity, now that this project has direct evidence the volatility regime genuinely differs in a predictable, scheduled way. This is noted as a candidate for later regime/condition-discovery work (Phase 6 of the pipeline), not pursued further within this hypothesis.

## Disposition

**Closed as SUPPORTED, DESCRIPTIVE ONLY.** Per RESEARCH_RULES.md 0.17, this does not enter the A–D edge classification scale at all, since that scale is defined in terms of cost-net *tradability*, which this hypothesis was pre-registered as unable to test. If options data is ever acquired for this track, a genuinely new, separately pre-registered hypothesis (an options-structure P&L test) would be needed to convert this descriptive finding into an economic one — not a reopening of this result.

## Variant budget

Trial logged: `hypothesis_id="XAU_H12_fomc_vol_regime"`, trial_id 12, phase 5. **Cumulative XAU/USD trial count: 12 of 50 declared.**

## Next step

Per the Phase 4 queue, candidate #13 — **seasonal demand patterns** — is next; data-ready, but flagged in Phase 1/4 for the sharpest staleness-gate caution of any remaining candidate (a widely-publicized folklore-adjacent claim) and a real regime-stability concern (financialized demand's growing share of the market over the 23-year sample).
