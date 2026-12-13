# Systematic Trading Research Framework

A disciplined, evidence-first quantitative research effort. **As of 2026-09-03 (RESEARCH_RULES.md v20.0), the active
program is Technical & Microstructure Edge Discovery** — investigating whether robust, repeatable intraday
directional patterns exist in observable market behavior (price structure, order flow, positioning, volatility,
time) on **MNQ** (Micro E-mini Nasdaq-100 futures) and **XAU/USD** (spot gold), and whether either converts into
a selective, cost-net scalp. This is the same active program that began as OHLC-Based Technical Edge Discovery
(v19.0), with its own central data-scope restriction deliberately reversed after an honest, evidence-based
diagnosis: 26 Discovery-phase screens run under the OHLC-only restriction (v19.0–v19.30) all closed NULL or
MARGINAL, and the most plausible explanation — this project's own *prior*, archived MNQ track's validated edges
all depended on order-flow or options-positioning data, not price patterns alone — led the owner to explicitly
reopen MBO/order-book data and options/volatility-surface data as full, primary, combinable inputs (RESEARCH_RULES.md
§0, §3). One further prior program remains **paused, not closed**: the FX Macro Nowcasting & Economic
Intelligence program. Every validated finding from every program is preserved as valid research of record, and
any archived program may resume on the owner's own future explicit direction. This file is a navigation aid
only — it is **not** a source of truth for project status or rules.

## Start here

**`RESEARCH_RULES.md`** (repo root) is the single governing authority for this project. It was rewritten on 2026-09-03
(v20.0) — read it in full before doing anything else, even if you've read a prior version. It is organized as:

- **Part I — The Research Program**: the Technical & Microstructure Edge Discovery program itself — the core
  question, the two independent tracks (MNQ, XAU/USD) and their own hard requirements, the broadened data scope
  (§3 — OHLC/time as the foundational layer, MBO/order-book data and options/volatility-surface data now full
  primary inputs, XAU/USD volume permitted for exploratory use with mandatory broker-specific labeling), the
  full technical-analysis family list, the magnitude/direction/tradability distinction, the two-gate validation
  discipline (tied to a split-sample lesson learned recursively across two programs, with a further hard-won
  calibration from a v19.30-era placebo diagnostic: a single "significance traces to one year" instance is not,
  by itself, strong evidence of anything), the standing "be dynamic" instruction against mechanically working
  through a fixed pattern catalog, and the Phase A–G research order for each track (now a coverage checklist,
  not a rigid sequence).
- **Part II — Non-Negotiable Methodology**: every statistical and validation standard that has governed this
  project across all three of its major research-direction pivots so far, unchanged in substance (capital-
  neutral discovery, the EDGE/SIGNAL-ENTRY/EXECUTION layer separation, PSR/DSR/PBO/CPCV, the ML Discovery
  Workflow, name-the-loser, the named-bias checklist — now including the split-sample gate — the Stage 1/2/3
  capital-scaling path, the source hierarchy, Discovery/Validation separation, and the variant-budget/
  reopening policy).
- **Parts III–VI**: instrument universe and a budget snapshot table (fresh, separate ledgers for this
  program's own two tracks — see below), the research pipeline, the session-start protocol, and communication
  standards.

**Two prior RESEARCH_RULES.md documents** are preserved verbatim, not deleted: the original v1.0–v17.488 (the full MBO-
microstructure MNQ track and the Kathy-Lien-informed FX/XAU/USD history) at
`reports/archive/RULES_v17_FX_XAUUSD_MNQ_FRAMEWORK_ARCHIVE.md`, and v18.0–v18.34 (the FX Macro Nowcasting &
Economic Intelligence program) at `reports/archive/RULES_v18_FX_MACRO_NOWCASTING_FRAMEWORK_ARCHIVE.md`. A
third snapshot, the OHLC-only phase of the *current* program (v19.0–v19.30), is not separately archived — it is
the same active program, just under a now-broadened data scope; its own 26-screen record is documented in
`reports/MNQ_OHLC_PHASEA_E_SYNTHESIS.md` and the topic memory file for this program.

## Repository layout

### Active — Technical & Microstructure Edge Discovery Program

- **`data/ohlcv-1m/`** — MNQ's own canonical 1-minute OHLCV corpus (Databento DBN, Zstandard-compressed),
  currently confirmed through 2025-12 — **verify and extend current coverage before relying on it for recent-
  period research** (RESEARCH_RULES.md Part V).
- **`data/mbo/`** — MNQ's own order-book/MBO data (Databento DBN), currently confirmed through 2026-05.
  **Now explicitly in scope** (RESEARCH_RULES.md Part I §3, v20.0) — reused directly from the archived v1–v17 program,
  not rebuilt. Verify current coverage fresh before relying on it (RESEARCH_RULES.md Part V).
- **`data/vix/`, `data/vix9d/`, `data/external_macro/`, `data/cftc_cot/`** — options- and volatility-surface-
  derived data (VIX, VXN, GVZ, GEX/DIX, VIX9D, VIX futures positioning), already owned from prior programs and
  **now a full primary input, not conditioning-only** (RESEARCH_RULES.md Part I §3, v20.0).
- **`xauusd-dukascopy-downloader/`** — the data-acquisition tool and dataset for XAU/USD. `data/processed/`
  holds the compiled 1-minute corpus (bid-primary OHLC + real spread), current through 2026, independently
  verified. The tool's own `symbol` field is configurable and already generalizes to other pairs (used
  extensively by the now-paused FX Macro Nowcasting program) but only XAU/USD is in scope for this program.
- **`engine/mnq_ohlc_variant_budget.py`**, **`engine/xauusd_ohlc_variant_budget.py`** — this program's own
  trial-logging ledgers (`Trial`/`log_trial()` pattern), unchanged since v19.0, still at 0 used both instruments
  as of this writing (the entire v19.0–v19.30 cycle stayed Discovery-phase) — their own scope now covers any
  formal trial regardless of which data layer(s) it depends on, per the v20.0 broadening. Deliberately distinct
  from the archived MBO-era MNQ ledger and the archived macro-causal-model XAU/USD ledger below, so no trial
  count is ever conflated across programs.
- **`engine/features/order_flow.py`, `flow_persistence.py`, `queue_promotion.py`** — reusable MBO-derived
  feature infrastructure from the archived v1–v17 program, now back in active scope (RESEARCH_RULES.md Part II §II.8's
  own reuse discipline).
- **`reports/`** — new work for this program should follow the naming convention already established by every
  prior track (`<PROGRAM>_PHASE<N>_HYPOTHESIS_<ID>_...md` for formal work; a Discovery-phase mechanism-
  inventory report per family/session for exploratory work), with any MBO- or options-dependent finding
  explicitly labeled as such and never silently merged with a pure-OHLC finding (RESEARCH_RULES.md Part I §3).

### Paused, not closed — FX Macro Nowcasting & Economic Intelligence Program (v18.0–v18.34)

- **`data/external_macro/`**, **`data/eur_*`, `data/gbp_*`, `data/cad_*`, `data/jpy_*`, `data/chf_*`** — the
  full primary-source data catalog this program built: verified, mostly-free economic data for seven
  currencies, several with genuinely novel earliness properties. Preserved as valid research of record; not
  used by the new OHLC program.
- **`engine/fxgold_*_variant_budget.py`** — this program's own per-pair trial ledgers (USD/JPY, EUR/USD,
  GBP/USD), frozen at their final states (RESEARCH_RULES.md Part III).
- **`reports/FXGOLD_MACRO_NOWCASTING_...md`**, **`reports/FXGOLD_<PAIR>_HYPOTHESIS_...md`** — the full
  session-by-session Discovery record and the one formal hypothesis this program reached (EUR/USD Hypothesis
  OO, NOT SUPPORTED). Read before proposing anything that might resemble work already done here (RESEARCH_RULES.md
  Part II §II.13's reopening policy applies).

### Paused, not closed — original MBO-microstructure MNQ track and Kathy-Lien-informed FX/XAU/USD track (v1.0–v17.488)

**Note (v20.0)**: this program's own raw MBO *data* and reusable feature infrastructure are no longer paused —
they are shared, active resources for the current program too (listed above, under "Active"). What remains
specifically paused here is this program's *own formal work product*: its own closed hypotheses, its own frozen
variant-budget ledger, and its own strategy outputs — none of that is reopened by the current program's own
broadened data scope (RESEARCH_RULES.md Part II §II.13).

- **`engine/corpus.py`**, `engine/adapters/`, `engine/book_builder.py`, `engine/canonical.py`,
  `engine/variant_budget.py` — the old MBO-era MNQ engine stack (front-month/roll-aware loader, the MBO
  microstructure stack, this track's own frozen trial ledger, 195/205 used). The loader and microstructure
  stack are reusable infrastructure (RESEARCH_RULES.md Part II §II.8); the ledger itself stays frozen — any new formal
  MBO-inclusive trial under the current program consumes the current program's own ledger instead.
- **`strategies/`** — the library of research-validated (not yet deployed) strategies from this era:
  `H_S_value_area_breakdown_reversion/`, `JJJ_dollar_strength_mnq/`, `monday_rth_effect_mnq/` (MNQ), and
  `H47_breakeven_inflation_gold/` (XAU/USD). Being here means a real, tested edge was found and engineered —
  not that it has been paper- or live-traded, or that it clears every deployment requirement.
- **`pine_scripts/`** — older, informal TradingView implementations predating the `strategies/` folder.
- **`data/cot_gold/`** — CFTC COT gold positioning data, 2010–2018.
- **`video-trascripts-2/`** (folder name's own typo — "trascripts" — kept verbatim so paths resolve) — the
  Kathy Lien / Boris Schlossberg video-transcript corpus from this era.

### Shared across every program, active and paused

- **`engine/features/`** — the data-agnostic statistical/validation library (significance testing incl. block
  bootstrap, purged CV, bar markouts, ADX, fractional differencing, Corwin-Schultz, structural breaks, RSI,
  realized vol) — reused directly, unmodified, per RESEARCH_RULES.md Part II §II.8.
- **`config/project_config.yaml`** — a large, detailed config file specific to the original MBO-era MNQ
  track's own resolved values (roll rules, instrument specs, capital settings) — historical documentation for
  that archived program; the current program's own scripts do not read it directly, though its own resolved
  roll-rule/instrument-spec values remain a useful reference now that MBO work is back in active scope.
- **`books/`**, `video_transcripts/` — the original shared research corpus. Rank-6 hypothesis-generation
  material only (RESEARCH_RULES.md Part II §II.11), never a primary source.
- **`tests/`** — pytest regression suite covering `engine/`. Run with `pytest`.
- **`reports/`** — every research artifact from every program, in one folder, distinguished by filename prefix
  (`MNQ_OHLC_`/`MNQ_FREEZE_CONFIRM_`/`MNQ_PLACEBO_`/`MNQ_` for the current program's own work, `FXGOLD_` for
  the paused macro program, `XAUUSD_PHASE`/unprefixed for the original MBO-era program). The authoritative
  record of what has been tried and found — read it before proposing anything that might already have been
  tested.

## Setup

```
pip install -r requirements.txt
```

MNQ OHLC work requires `data/ohlcv-1m/`; MNQ order-flow work requires `data/mbo/`; MNQ options/volatility work
requires `data/vix/`, `data/vix9d/`, `data/external_macro/`, `data/cftc_cot/` (all already compiled — verify
current coverage before relying on any of them, see RESEARCH_RULES.md Part V). XAU/USD work requires
`xauusd-dukascopy-downloader/data/processed/` (already compiled and current). No corpus is fetched
automatically by research scripts; acquisition/extension is its own documented step.

## Running tests

```
pytest
```

`pytest.ini` sets `testpaths = tests`. Almost all tests are pure-logic/synthetic-data unit tests and do not
depend on either real corpus being present. The one exception, `tests/test_corpus.py` (integration coverage
for `engine/corpus.py`, the old MBO-era MNQ canonical loader), needs the real `data/ohlcv-1m/` corpus and
`reports/ohlcv_front_month_schedule.json` — it auto-skips (not a failure) if they're absent.

## Current status

Do not treat this README as a status report — it will go stale. For current phase and what's actually
happening: read `RESEARCH_RULES.md`'s own REVISION LOG and version header first (always).

- **Active — Technical & Microstructure Edge Discovery**: began as OHLC-Based Technical Edge Discovery (v19.0);
  26 Discovery-phase screens under that OHLC-only restriction (v19.0–v19.30) all closed NULL/MARGINAL — see
  `reports/MNQ_OHLC_PHASEA_E_SYNTHESIS.md`. As of v20.0, MBO/order-book data and options/volatility-surface
  data are now full primary inputs (RESEARCH_RULES.md §3) — start with the still-untested combination of order-flow
  structure with the already-inventoried OHLC constructions, per RESEARCH_RULES.md §0/§25's own "be dynamic" guidance,
  rather than resuming the exhausted pure-OHLC catalog.
- **Paused — FX Macro Nowcasting**: `reports/FXGOLD_MACRO_NOWCASTING_PROGRAM_SESSION10PLUS_SYNTHESIS.md` for
  the program's own final, consolidated state (earliness proven, no surviving price-impact result across every
  angle tried, one genuinely load-bearing methodological lesson about pooled results carried forward into the
  new program).
- **Paused — original MBO-era MNQ / Kathy-Lien FX-XAU track**: `reports/MNQ_HUNT_SESSION_FINAL_SYNTHESIS_2026-08-13.md`,
  `reports/HYPOTHESIS_S_CONSOLIDATED_STATUS.md`, `reports/MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`,
  `reports/MNQ_HYPOTHESIS_JJJ_CONSOLIDATED_STATUS.md`, `reports/XAUUSD_EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS.md`,
  and `reports/FXGOLD_EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS.md` for the full closed-hypothesis record.
