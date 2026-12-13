# MNQ CLV Friday Time-Dependency — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.413)
**Track:** Track B, autonomous continuation — Phase 6 of the owner-directed research-strategy revision (v22.408)
**Status:** Discovery-phase screen — NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger, 3/60 used, unaffected). `MNQ_CAA1`/`MNQ_SMBR1`/`MNQ_MDEHV1`/`XAUUSD_ARLB1` entirely untouched.

## 1. Motivation

An explicit TIME-DEPENDENCY test (Phase 6 of the v22.408 framework) on the program's own current-best Track B lead, LOW-CLV/REVERSAL (v22.407/409, PROMISING/EXPLORATORY) — genuinely distinct from the three already-closed market-STATE regime-conditioning attempts on this same candidate (trend-vs-range v22.410, volatility v22.411, illiquidity v22.413, all NULL). This tests whether the effect concentrates at a specific point in the weekly calendar cycle, not a market condition.

A single, pre-registered split (not a five-way weekday fishing expedition, per Part I §12's anti-data-mining discipline): FRIDAY LOW-CLV events (whose "next day" correctly resolves to the following Monday, crossing the full weekend gap) vs. every OTHER weekday. Independently motivated by this program's own already-documented finding that the weekend gap behaves qualitatively differently from an ordinary weekday gap (v22.43).

## 2. Construction

Reuses `build_daily()` from the CLV screen (v22.407) verbatim; Friday detection via `index.dayofweek == 4`; LOW-CLV bottom-tercile split applied separately to Friday and non-Friday subsets within each block.

## 3. Result — a genuine cross-block ordering flip, and both "significant" subgroups trace substantially to a single year

| Block | Subgroup | n | P(continuation) | prob p | mean | ret p |
|---|---|---|---|---|---|---|
| Dev | Friday | 50 | 0.4400 | 0.5987 | −17.56bp | 0.1793 |
| Dev | Other-weekday | 208 | 0.4279 | **0.0267** | −13.89bp | 0.0627 |
| Val | Friday | 57 | 0.2807 | **0.0027** | −25.62bp | **0.0160** |
| Val | Other-weekday | 200 | 0.4700 | 0.3907 | −5.61bp | 0.4700 |

Development's own significant subgroup is OTHER-WEEKDAY; validation's own significant subgroup is FRIDAY — the opposite pairing, not a stable confirmation of the pre-registered Friday-concentration hypothesis.

**Year-by-year decomposes both "significant" pooled results into single-year artifacts**: OTHER-WEEKDAY's own development-block significance traces almost entirely to 2020 (p=0.0000; every other year non-significant). FRIDAY's own validation-block significance traces almost entirely to 2023 (p=0.0000; 2025 a near-miss at p=0.063; every other year non-significant) — the classic "pooled significance concentrates in one unusual year" pattern this program has repeatedly calibrated against (v19.30's own placebo diagnostic).

## 4. Classification

**NULL for the Friday-concentration time-dependency hypothesis** — no stable, cross-block-confirmed calendar-timing effect; both apparently-significant pooled results are substantially single-year artifacts once checked year-by-year.

## 5. Interpretation

A genuinely informative negative result on the time-dependency question, distinct in kind from the three already-closed market-state regime tests on this candidate (all NULL for the same reason — non-generalizing cross-block ordering, though this is the first to additionally show the significant subgroups themselves tracing to single years). Combined, four conditioning/time-dependency attempts on the CLV lead have now all failed to find a stable sub-population where the edge concentrates — the edge appears fairly uniform across trend/volatility/illiquidity regimes and across the weekly calendar, matching the shape `MNQ_CAA1` itself showed across its own five independent conditioning attempts. The unconditioned LOW-CLV/REVERSAL result remains the program's cleanest evidence and is entirely unaffected.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
