# MNQ — OHLC+MBO/Options Chapter Synthesis (v20.1–v20.6)

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Status:** Consolidated synthesis of Discovery-phase work. Not itself a hypothesis test; no variant budget consumed.

## 1. What this covers

Following RESEARCH_RULES.md's own v20.0 reversal of the prior OHLC-only data restriction (in direct response to the honest "why nothing are we getting" diagnosis of the 26-screen v19.0–v19.30 cycle, all NULL/MARGINAL), this chapter ran six genuinely distinct screens combining OHLC-derived structure with MBO order-book data and options/positioning data, now fully in scope as primary inputs per Part I §3.

| # | Screen | Data layer | Result |
|---|---|---|---|
| v20.1 | Raw intraday order-flow imbalance | OHLC+MBO | NULL — internally inconsistent (2020 leans continuation, 2026 leans reversal, neither significant) |
| v20.2 | Order flow at swing-structure break | OHLC+MBO | MARGINAL — significant, internally robust *within* 2020 (18/18 cells sign-consistent), but fails to replicate on 2026 (the only other available period); also found the *opposite* sign from its own pre-registered mechanism |
| v20.3 | GEX regime × RTH intraday momentum | OHLC+options | NULL — directionally consistent with dealer-hedging theory in both dev/validation blocks, but underpowered (negative-gamma regime rare, only 33/744 days in validation) |
| v20.4 | NQ E-mini COT positioning (Asset Manager + Leveraged Fund) | OHLC+options-adjacent | NULL, both groups — dev-only near-miss (Asset Manager, p=0.085) fully sign-flips in validation |
| v20.5 | DIX dark-pool buying pressure | OHLC+options | NULL — dev near-miss (p=0.095) fully sign-flips in validation |
| v20.6 | VIX-futures leveraged-fund positioning | OHLC+options-adjacent | REJECTED for its own sharpest sub-test (extreme-short-tail) — significant in development, but in the *opposite* direction from the "Volmageddon" mechanism; validation shows the same wrong sign |

**Tally: 0 SUPPORTED, 0 PROMISING/EXPLORATORY, 1 MARGINAL, 4 NULL, 1 REJECTED (for a sub-test).**

## 2. What's genuinely different from the v19.0–v19.30 OHLC-only record

The prior 26-screen cycle's own honest diagnosis (RESEARCH_RULES.md §0) pointed specifically at data scope — this project's own prior validated edges (RRRRRR/GEX→range, AAAAAAA/BBBBBBB/VXN→range, TTTTTT/insider-flow→direction) all depended on order-flow or options-positioning data, none on price patterns alone. This chapter directly tested that diagnosis by using exactly those data types as primary *direction* inputs (not just the magnitude role they played in the archived program). The diagnosis is **partially, not fully, borne out**:

- The one screen with a genuinely significant, internally-robust result (v20.2, swing-break order flow) *did* come from combining MBO data with OHLC structure — consistent with the diagnosis's own logic. But it failed the one cross-period check available, leaving it unresolved rather than confirmed.
- The options-based screens (v20.3–v20.6) did not surface anything stronger than the OHLC-only cycle's own near-misses — if anything, the pattern of "real-looking development result, full sign flip or non-replication in validation" repeated almost identically to the OHLC-only cycle's own recurring shape (Monday effect, turn-of-month, overnight-return screens, etc.), just with a different data layer underneath. This suggests the earlier diagnosis's "wrong data type" explanation, while directionally reasonable, was not the *complete* explanation — the same split-sample fragility that affected pure-OHLC candidates affects options/positioning candidates too.

## 3. The binding constraint that emerged this chapter: MBO data coverage

Two of six screens (v20.1, v20.2) were constrained by a severe, disclosed MBO corpus coverage gap — only 2020 (314 days) and January–May 2026 (129 days) are available, with 2021–2025 entirely missing. This made a genuine two-gate dev/validation split impossible for MBO-dependent work, forcing single-period tests and one disjoint two-period replication check (v20.2's own 2026 true-OHLC re-extraction). The one MARGINAL finding this chapter produced (v20.2) is specifically a casualty of this gap: internally very clean within 2020, but with only one other, much smaller (5-month) period available to check it against, and that check failed.

**This is now the single most valuable, actionable finding of this chapter**: further MBO-dependent work is fundamentally power-limited by data coverage, not by a lack of good hypotheses. Extending the MBO corpus (a data-acquisition question, likely requiring the owner's own action — a new Databento pull for 2021–2025) would do more for this specific research line than any further within-2020 construction could.

The options/positioning data (GEX, DIX, COT, VIX-futures positioning) had no such coverage problem — all four screens ran on the full, standard 2020–2025 two-gate split — so their own NULL/REJECTED results are not attributable to a data-availability limitation; they are genuine negative findings on genuinely-testable questions.

## 4. Recurring cross-cutting pattern, again

Four of six screens (v20.2 optionally aside, v20.3, v20.4, v20.5, v20.6) show some version of "a real-looking development-block signal that does not survive to validation" — the same shape that dominated the entire v19.0–v19.30 OHLC-only cycle and was the direct trigger for this chapter's own broadened data scope. This is now observed across two full major data-scope regimes (pure OHLC, and OHLC+MBO/options), which weakens (without eliminating) the hypothesis that data scope alone explains this project's own difficulty finding a durable MNQ edge. A competing, not-yet-tested explanation: the specific 2020–2022 vs. 2023–2025 split boundary this program has used throughout may itself interact with a genuine regime shift around that boundary (a slower-moving structural change in market behavior, options-market participation, or algorithmic competition) in a way that would recur under almost any construction tested across it — this remains speculation (Part VI), not evidence, and is not pursued further here without a dedicated diagnostic.

## 5. What remains untested

- **VIX9D term structure** (VIX9D/VIX ratio, near-term vs. standard implied volatility) — has a genuine, disclosed coverage limitation (data only spans 2020–2023, no 2024–2025), which would materially weaken any two-gate test built on it now.
- **A genuinely conditional MBO+options combination** (e.g., order-flow imbalance conditioned on GEX regime, or at options-expiration-adjacent dates) — not yet tried.
- **XAU/USD's own OHLC+options/volume track** — entirely untouched under the broadened v20.0 scope; Part I §25's own research order places this after MNQ is "sufficiently developed," a judgment call not yet exercised.

## 6. Recommendation (not a decision — see Part V's own owner-confirmation discipline)

Given the coverage-driven limitation identified in §3, and the now twice-observed (OHLC-only cycle and this chapter) pattern of development-only near-misses, further within-this-chapter MBO/options screening faces genuinely diminishing returns without either (a) extended MBO data coverage, or (b) a materially different research angle. The two most promising next directions, neither yet exhausted: a dedicated diagnostic on the 2020-2022/2023-2025 boundary itself (mirroring the earlier placebo/single-year-concentration diagnostic that proved valuable for the OHLC-only cycle), or beginning the XAU/USD track under the full v20.0 scope from the start (never yet attempted this program).
