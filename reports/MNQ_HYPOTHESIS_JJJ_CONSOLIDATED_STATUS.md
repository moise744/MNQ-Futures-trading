# MNQ Dollar-Strength Effect (Hypothesis JJJ) — Consolidated Status

**⚠ CRITICAL CORRECTION, 2026-08-14: every performance figure in this document (§4 Phase 9 assembly, §9 full
trade log, and the underlying Gate 2/CPCV/DSR checks in §3) was computed by summing every qualifying day's
1-day return independently — a construction that silently assumes overlapping positions, impossible for a
real single-position account, and this signal fires on ~80% of trading days. A corrected sequential
(single-position) backtest, matching exactly what the Pine Script already correctly implements, shows the
strategy is net NEGATIVE (−5,362 pts / Sharpe −0.032 over 2020-2025, vs. the +66,744 pts / Sharpe +0.1999
figures below). Full detail: `reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_SEQUENTIAL_BACKTEST_CORRECTION.md` — READ
THAT DOCUMENT FIRST. JJJ is no longer recommended as a candidate strategy. The correlation itself (§3) remains
a real, evidenced statistical fact about co-movement — only the "this is tradeable P&L" reading is corrected.**

**Read this document first for this candidate's full picture.** Mirrors the XAU/USD track's own H47
consolidated-status documentation pattern.

## 1. Mechanism

Dollar strength pressures multinational Nasdaq-100 constituents via two channels: currency-translation
losses on overseas revenue, and reduced export competitiveness. Uses the Federal Reserve's own Broad
Trade-Weighted Dollar Index (DTWEXBGS), a Fed-published series (not subject to the ICE-licensing
redistribution restriction that blocked an earlier credit-spread attempt — see
`reference_ice_bofa_fred_blocked.md`).

## 2. Frozen design

```
ENTRY SIGNAL:  DTWEXBGS daily change, no threshold (pooled, unconditioned)
               direction = -sign(dollar_change)
               [dollar rises -> SHORT MNQ] [dollar falls -> LONG MNQ]
HOLD:          1 trading day (confirmed optimal vs 2/3/5-day holds -- front-loaded, not slow-diffusing,
               identical pattern to XAU/USD's H47)
EXIT:          next daily close
STOP:          NONE (confirmed best -- every tested stop multiple, 1.0x/1.5x/2.0x realized vol,
               slightly WORSENED performance; unlike H47, no stop is the better design here)
```

## 3. Evidentiary summary

| Check | Result |
|---|---|
| Correlation (dev, 2020-2023) | r=−0.2991, p=0.0000, n=995 |
| **Correlation (validation, 2024)** | **r=−0.1793, p=0.0060, n=249 — independently significant, not a near-miss** |
| Cost-clearance (both blocks) | Clears the 2.0pt materiality floor by 17-23x |
| CPCV (dev block, 28 combinatorial paths) | **28/28 (100%) correctly signed and independently significant** |
| DSR (corrected benchmark, sr0=0.307) | Sharpe=+0.16-0.24, DSR≈0.003-0.009 — **decisive fail** |
| Vol-scaled position sizing | Does not resolve the DSR tension (Sharpe roughly flat) |
| Holding period | 1-day confirmed optimal |
| Stop-loss design | No stop confirmed best |

**This is the strongest, most stable statistical result this project has produced on either track** —
CPCV's 28/28 stability rate exceeds every other candidate tested this session. But DSR is a clean, decisive
fail even after finding and correcting a second MNQ benchmark bug (see
`reports/MNQ_VARIANT_BUDGET_DSR_BENCHMARK_SECOND_CORRECTION.md`) — not a near-miss like H47's own DSR
tension, a clear miss. Per RESEARCH_RULES.md 0.5's full-toolkit requirement, this is **not declared Category C**.

## 4. Phase 9 assembly — monthly consistency, day-trading feasibility, capital estimate

| Metric | Value |
|---|---|
| n trades (dev block) | 995 |
| Total return | +45,770.00 pts |
| Win rate | 57.8% |
| Sharpe (per-trade) | +0.2371 |
| Profitable months | **89.6% (43 of 48)** |
| Best month | +2,754.00 pts (2022-05) |
| Worst month | −1,022.50 pts (2022-01) |
| Max cumulative monthly drawdown | −1,368.75 pts |
| Worst single trade | −532.25 pts (≈ −$1,064.50 at 1 contract) |

**Monthly consistency is exceptionally strong** — 89.6% profitable months substantially exceeds H47's own
54.4%, and the max cumulative drawdown (−1,368.75 pts, ≈−$2,737.50) is modest relative to total return.

## 5. CRITICAL LIMITATION — this construction does NOT satisfy MNQ's own intraday-deployment requirement

**Unlike the XAU/USD track (where same-day closeout is disclosure-only), RESEARCH_RULES.md 0.23's v17.5 revision makes
intraday-only a hard requirement for the MNQ track's *final deployed* strategy specifically.** This
construction enters at the prior day's close and exits at the signal day's close — it crosses one full
overnight session by construction and is **not currently deployable as-is** under this project's own
standing rule, exactly the same situation H_S's own 5-day hold faces. The raw Stage 1 finding remains fully
valid and preserved (0.23's protection for Stage 1 research is explicit and unaffected by this) — but whether
JJJ's edge can be harvested via a genuine intraday signal/entry and execution translation, without destroying
the thesis, is an open research question, not yet investigated. This is disclosed here plainly rather than
glossed over.

## 5a. Intraday-harvesting investigation — SETTLED NEGATIVE

Directly tested whether JJJ's edge can be captured entirely during the MNQ trading day: used yesterday's
already-fully-known dollar_change (available before today's session opens) to predict today's RTH-only
return (RTH open → RTH close, zero overnight exposure). **The effect essentially vanishes** — dev block
r=+0.0372 (p=0.235, wrong-signed relative to the original), validation block r=+0.0106 (p=0.850) — collapsing
from a strong, highly significant relationship to noise. This strongly suggests the edge is concentrated in
the overnight session (continuous currency-market trading reprices the dollar move well before RTH begins),
not the RTH session itself. **Settled negative, not chased further** — mirrors, for a different underlying
reason, the same conclusion already reached for H_S: an edge whose own mechanism isn't RTH-native cannot be
translated into an RTH-only execution by simply shifting entry/exit times. Full detail:
`reports/PHASE7_HYPOTHESIS_JJJ_INTRADAY_TRANSLATION_RESULTS.md`.

## 6. Overall disposition

The strongest MNQ candidate produced this session by every statistical measure (correlation strength, CPCV
stability, validation-block independence, monthly consistency) — but held back from a stronger claim by two
disclosed, specific gaps: (1) DSR is a clean fail, not merely marginal; (2) the effect is now confirmed
(§5a) to be an overnight-driven phenomenon, not an RTH-native one — it cannot become the MNQ track's final
deployed strategy under 0.23's hard intraday-only rule, and the natural translation attempt to fix this has
already been tried and failed. Both gaps are named explicitly, matching this project's own standing honesty
discipline. JJJ joins H_S as a genuine, real, well-evidenced MNQ finding of record that is not, as currently
understood, eligible for final intraday deployment.

## 7. Variant budget and what's next

MNQ track: 87 of 95 used, **8 remaining**. Natural next steps, none yet authorized: (a) a pre-registered
attempt at an intraday signal/entry translation (the same kind of work already attempted, and settled
negative, for H_S — worth checking whether JJJ's own dollar-index signal behaves differently before
assuming the same outcome); (b) resume fresh-candidate hunting with the 8 remaining trials; (c) hold in
reserve.
