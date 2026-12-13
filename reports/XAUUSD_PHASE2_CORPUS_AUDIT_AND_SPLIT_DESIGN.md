# XAU/USD Phase 2 — Corpus Audit, Split Design, and Variant Budget

**Track:** XAU/USD. **Phase:** 2 of 12 (RESEARCH_RULES.md §4, 0.8). **Status:** infrastructure/audit work — no hypothesis tested, no strategy backtested, no profitability claim (0.20). Read-only diagnostics against the already-verified corpus, run via `scripts/xauusd_phase2_corpus_audit.py`, over the full 10,487,520-row history (2003-05-05 → 2026-08-07).

## 1. Corpus audit findings (claim-type 1/2, §6 — established facts / measured results)

### 1.1 Bar-timestamp convention
Confirmed empirically, not just taken from the downloader's README: every timestamp is second-aligned (`:00`), and a spot-check of consecutive bars shows a clean, uninterrupted 60-second grid. Timestamp = bar-**open** time (README's stated convention), consistent with what's observed.

### 1.2 Gap structure — corrects an assumption already written into RESEARCH_RULES.md 0.3
1,213 total gaps (>60s between consecutive rows) across the full history. All 1,213 have **identical duration: exactly 24h01m** (std ≈ 0), all starting Friday 23:59 UTC and ending Sunday 00:00 UTC. **Zero intraday (weekday-internal) gaps of any size anywhere in 10.49M rows.**

This means the row-level dataset's only true gap is **Saturday** — not the ~48-hour Friday-21:00-to-Sunday-21:00 window RESEARCH_RULES.md 0.3 previously described from general market-hours knowledge rather than measurement. That prior text has been corrected in place (0.11's "fix it the same session it's noticed"). The broader real-world thin-liquidity window around Saturday (late Friday, early Sunday) is *not* absent from the corpus — it is almost certainly represented as flat, zero-volume bars (§1.3), consistent with the downloader's own documented default of requesting weekdays and Sundays but not Saturdays. This is a genuine, useful correction: any strategy whose holding period crosses the weekend needs to reason about Saturday specifically as the only row-level gap, and about Friday-evening/Sunday-early liquidity as a *thin, flat-bar* condition rather than a missing-data condition.

### 1.3 Flat-bar (volume==0) percentage, per year

| Years | Flat-bar % |
|---|---|
| 2003 | 65.1% |
| 2004 | 53.2% |
| 2005 | 38.0% |
| 2006 | 26.1% |
| 2007 | 23.0% |
| 2008–2026 | stable, 18.9%–21.9% (no trend) |

**A real, measured finding, not an assumption**: the earliest ~4–5 years of the corpus (2003–2007) have a materially higher flat-bar rate than the rest of the history, declining steadily to a stable ~19–22% band that holds essentially unchanged from 2008 all the way through 2026. This is concrete evidence for RESEARCH_RULES.md 0.3's existing caution that "broker liquidity, spread regime, and market participation in gold have changed materially since 2003" — now grounded in a measurement rather than a general statement. Practical implication for future hypotheses: a short-horizon, liquidity- or session-sensitive mechanism has a real, data-grounded reason to consider restricting its test period to 2008 onward (or later), while a long-horizon trend/regime mechanism has no such reason to exclude 2003–2007 and should generally use it, per 0.3's "match the sample period to the mechanism" rule — this is guidance for that future per-hypothesis decision, not a new blanket exclusion.

### 1.4 Spread sanity
`min=0.0000, max=14.7400, mean=0.5148, median=0.4040`. **Zero negative spreads** across 10.49M rows (no crossed-quote data-quality issue). 19,057 rows (0.18%) have exactly zero spread (bid close == ask close at that bar) — plausible in genuinely thin conditions, immaterial at this rate. This corpus is clean enough to use its `spread` column directly for cost modeling (0.3, 0.4) without a data-quality caveat beyond what's already documented.

### 1.5 Annual return and realized volatility (regime landscape)

Computed from daily-resampled closes (log returns, annualized vol), grounding the split design in measured regime structure rather than only general gold-market knowledge:

| Period | Character (measured) |
|---|---|
| 2003–2007 | Secular bull (+21.6%, +5.5%, +17.9%, +23.2%, +31.0%); also the thinnest-liquidity years (§1.3) |
| 2008 | +5.6% net, but the sample's early volatility peak (ann. vol 0.287) — GFC year |
| 2009–2012 | Continued bull (+24.3%, +29.4%, +10.5%, +7.0%) |
| 2013–2015 | Sharp reversal: **2013 = −27.9%** (the well-known gold crash), −1.8% (2014), −10.6% (2015) |
| 2016–2019 | Recovery/range (+8.4%, −1.9%, +18.4%; 2018 essentially flat) |
| 2020 | +25.0%, elevated vol (0.184) — COVID/negative-real-rate surge |
| 2021–2022 | Consolidation (−3.6%, −0.3%) — rate-hiking-cycle headwind |
| 2023–2024 | Renewed bull (+13.1%, +27.2%) |
| **2025** | **+64.6%** — the single largest annual move in the entire 23-year sample |
| 2026 (partial, through Aug 7) | −0.2% but the sample's **highest** annualized vol (0.304) — high-vol consolidation after 2025's move |

The measured annual returns line up with the well-known qualitative history of gold (the 2003–2011 bull, the 2013 crash, the 2020 COVID surge, and so on) closely enough to be a reassuring cross-check on the corpus's own integrity, independent of the earlier duplicate/OHLC/month-completeness verification.

## 2. Split design (RESEARCH_RULES.md 0.8) — designed fresh for this corpus, not inherited from the MNQ track

Chronological, purged-and-embargoed walk-forward development, an out-of-sample validation block, and a one-shot final holdout — same non-negotiable methodology as the MNQ track, boundaries chosen from §1's actual measured regime structure rather than copied from MNQ's 2020–2023/2024/2025 dates, which have no relevance to a 2003-origin gold corpus.

| Block | Range | Rows | Regimes covered |
|---|---|---|---|
| **Development** (walk-forward, purged/embargoed) | 2003-05-05 → 2018-12-31 | 7,060,320 (67.3%) | 2003–2007 bull (incl. thinnest-liquidity years), 2008 GFC, 2009–2012 bull, 2013 crash, 2014–2015 bear, 2016–2018 recovery — the fullest regime diversity of any block, appropriate for walk-forward folds |
| **Validation** (out-of-sample, policy/parameter selection) | 2019-01-01 → 2022-12-31 | 1,802,880 (17.2%) | 2019 pre-COVID, 2020 COVID surge, 2021–2022 consolidation/rate-hike headwind — a genuinely distinct macro mix from development |
| **Holdout** (one-shot, touched exactly once, at the very end) | 2023-01-01 → 2026-08-07 | 1,624,320 (15.5%) | 2023–2024 renewed bull, **2025's +64.6% rally**, 2026 high-vol partial year — the most recent, most-current-market-structure data, reserved untouched |

**CPCV remains supplementary**, generating an additional distribution of purged-path results *alongside*, never replacing, this chronological split (0.5, 0.8). **The holdout is untouched as of this report** — nothing in Phase 1 or this Phase 2 audit read, filtered, or conditioned on it beyond the same read-only integrity checks already run over the full corpus before any split existed (independent verification + this audit's gap/spread/timestamp checks, none of which are direction- or performance-sensitive).

**Report performance by regime, not only in aggregate**, exactly as the MNQ track did — the regime table in §1.5 is the natural basis for that reporting once hypotheses reach Phase 6/10.

## 3. Variant budget (RESEARCH_RULES.md 0.8, 0.19)

**Declared: 50 trials**, tracked in a fresh, separate ledger (`reports/xauusd_variant_budget_log.jsonl`, via the new `engine/xauusd_variant_budget.py` module — deliberately a separate file from the MNQ track's own `engine/variant_budget.py`/`reports/variant_budget_log.jsonl`, so the two tracks' trial counts and any future ONC-based effective-trial-count correction are never pooled, per 0.8/0.19). Not inherited from the MNQ track's exhausted 45.

**Justification**: Phase 1 (`reports/XAUUSD_PHASE1_MECHANISM_DISCOVERY.md`) identified 17 genuinely distinct candidate mechanisms. Per 0.19, a conceptual variant (a regime filter, a different timeframe, a different price construction, a session restriction) is a new logged trial, not a free adjustment — under a conservative estimate of ~3 variants per candidate that actually reaches Phase 5 testing (a mechanism-timeframe check, a primary test, and at least one regime- or robustness-conditioned follow-up, consistent with how MNQ-track hypotheses typically evolved), 17 candidates implies roughly 50 trials before every candidate has had a fair, singly-tested-then-refined shot — in the same ballpark as, but independently derived from, the MNQ track's own 45. This is a **starting declaration**, not a hard prediction that exactly 17 candidates will be tested — new candidates surfaced later (via 0.15's ongoing discovery) are logged against this same budget as they arise, exactly as the MNQ track's budget absorbed candidates beyond its original Phase 5 A–Q roster.

## 4. Engineering deliverables this phase

- `engine/xauusd_corpus.py` — Dukascopy Parquet loader (`load_years`, `load_range`, `load_all`, `resample`, `to_session_time`). Deliberately not a port of `engine/corpus.py` (MNQ-specific front-month/roll logic, inapplicable per RESEARCH_RULES.md 0.3/0.11).
- `engine/xauusd_variant_budget.py` — separate trial-logging ledger, same schema/append-only design as the MNQ tracker, own log file and own trial-ID sequence.
- `scripts/xauusd_phase2_corpus_audit.py` — the read-only audit script behind §1 above, re-runnable at any time.

## 5. What this report is not

Consistent with 0.20: no hypothesis was tested, no entry/exit rule was evaluated, no return was attributed to any strategy, and the holdout block was not inspected beyond the integrity checks in §1 (which run over the whole corpus identically regardless of block boundaries and carry no directional/performance information). Everything in §1 is claim-type 1/2 (§6 — established fact / measured result); §2's split design and §3's variant budget are claim-type 3 (engineering judgement, justified from §1's measurements) — not research findings.
