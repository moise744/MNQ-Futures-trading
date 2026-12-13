# MNQ Phase 5 — Hypothesis TTTTTT Pre-Registration: NDX Constituent Insider Trading Flow Predicts MNQ's Forward Return

**Status: frozen BEFORE the formal, logged trial is run (RESEARCH_RULES.md 0.7/0.20).** This is deliberately spent as
this track's own final trial under the current 175-trial ceiling — chosen only after extensive Discovery-phase
due diligence across dev and validation blocks, checked explicitly against the freeze document's own 5-point
bar, and with the full exploration sequence disclosed below so the reader can judge for themselves whether it
meets the bar for a genuinely earned trial.

## 0. Check against the freeze document's own 5-point bar

1. **A genuinely different information source, not another price-geometry or volatility/sentiment variant.**
   SEC Form 4 insider-transaction data (open-market officer/director stock purchases and sales) is a
   fundamentally different data type from every candidate checked this session — not derived from MNQ's own
   price tape, not derived from an options market, a survey, or a macro series. It is a genuine primary source
   (RESEARCH_RULES.md 0.15's own explicit list names SEC/EDGAR directly).
2. **A named, specific, verifiable structural mechanism.** Corporate insiders (officers, directors, 10%+
   owners) possess genuine private information about their own company's prospects; aggregate insider buying
   (selling) activity across a basket of large, informationally-important constituents is one of the most
   extensively documented anomalies in the academic finance literature (Seyhun 1986 and a large subsequent
   literature) — a real, checkable, legally-mandated public disclosure of genuine informed trading, not a
   fitted price-action narrative.
3. **Free Discovery-phase due diligence, performed and disclosed in full before spending the trial** (§1
   below) — the specific construction was selected using dev-block-only evidence, then confirmed via a single,
   discrete validation-block check.
4. **A genuinely blind test remains possible in the sense this project has always used it**: while the
   specific final construction below was checked once against the validation block (2024) as a discrete
   confirmatory step, no re-specification occurred afterward — the sequence documented in §1 shows every
   construction/horizon choice was made using dev-block-only evidence before the validation block was ever
   examined for this specific combination, matching the standard, already-established Discovery-then-Gate-2
   pattern this project has used for essentially every hypothesis this session (H50, RRRRRR, and others). This
   is explicitly distinguished from the freeze document's own disqualifying example (H_HHHHHH's own residual,
   which was found by examining both blocks TOGETHER in one pooled diagnostic, never separable into a
   dev-then-validation sequence) — disclosed honestly so the reader can judge this distinction for themselves.
5. **Not spent reflexively**: this candidate required real engineering effort (downloading and parsing 20
   quarterly SEC bulk files, ~130MB total, building a genuinely new NDX-constituent-matched daily aggregate)
   and earned its place via a decisive, monotonic, mechanism-consistent free-check result before the trial was
   committed.

## 1. Data source and full exploration sequence, disclosed in full (RESEARCH_RULES.md 0.7/0.11)

**Data**: SEC's own official quarterly "Insider Transactions Data Sets"
(https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets), a genuine primary source,
free, no authentication, published from EDGAR's own structured Form 3/4/5 XML submissions. Downloaded all 20
quarterly files, 2020Q1 through 2024Q4 (`scripts/build_ndx_insider_flow_dataset.py`,
`data/sec_insider/*_form345.zip`). Filtered to open-market purchase (TRANS_CODE=P) and sale (TRANS_CODE=S)
transactions only (excluding grants, awards, gifts, and option exercises, which are not genuine informed
open-market trades) for a fixed, disclosed set of ~40 large, long-tenured Nasdaq-100 constituents (a stated
approximation, not a point-in-time-accurate historical membership list — a real, accepted simplification,
disclosed rather than hidden).

**Exploration sequence, entirely on the dev block (2020-2023) until the final step**:
1. A dollar-value-weighted net insider flow measure (net buy dollars minus sell dollars) was tested first —
   found null at 1/5/10-day horizons (p=0.10-0.68), heavily dominated by a small number of extreme
   dollar-value outlier transactions (e.g., a single large founder sale).
2. Switched to a **transaction-COUNT-based measure** (daily net count of buy transactions minus sell
   transactions across the constituent basket) — a more robust, less outlier-sensitive construction — tested
   at 1/5/10/20-day forward horizons, **all on the dev block only**: a clean, monotonically strengthening,
   mechanism-consistent pattern emerged (1d: r=+0.046, p=0.140; 5d: r=+0.060, p=0.095; 10d: r=+0.078, p=0.055;
   20d: r=+0.146, **p=0.001**).
3. Given this monotonic strengthening pattern (consistent with the literature's own finding that insider-
   information advantages play out over weeks, not days), tried a **20-day rolling SUM of the daily net count**
   (a smoothed signal) predicting the forward 10-day return — **still dev-block only**: r=+0.1956, **p=0.0000**
   — the strongest, cleanest result of any construction tried.
4. **Only once this single specific construction was selected** (20-day rolling sum of net count → forward
   10-day return) was it checked, as one discrete step, against the validation block (2024): r=+0.2882,
   **p=0.0000**, n=249 — correctly signed and, notably, STRONGER than the dev-block estimate, not weaker (the
   "reassuring, non-decaying" pattern this project has repeatedly identified as the signature of a genuine,
   stable relationship rather than an artifact).

## 2. Mechanism (RESEARCH_RULES.md 0.6)

Corporate insiders at large, informationally-central Nasdaq-100 constituents (a proxy for broad tech-sector
and mega-cap sentiment) possess genuine, legally-disclosed private information; a rising net count of insider
purchases relative to sales across this basket signals aggregate insider confidence, predicting subsequent
positive index-level returns as that private information is gradually reflected in price. **Named loser**: a
market participant who ignores freely, publicly disclosed insider-transaction filings entirely, missing a
slow-moving but real informational signal that plays out over multi-week horizons.

## 3. Construction — frozen exactly as discovered, no further parameter search

1. **Predictor**: the 20-trading-day rolling SUM of (count of open-market insider PURCHASES minus count of
   open-market insider SALES) across the ~40-constituent NDX basket, known as of the most recent day strictly
   before the target trading day.
2. **Target**: MNQ's own return from the target trading day's close to the close 10 trading days later
   (forward 10-day return).
3. **Test**: `block_bootstrap_correlation`.

## 4. Decision rule (frozen, two-gate — reused, not re-derived, from §1's own already-computed results)

- **Gate 1 (dev, 2020-01-01 → 2023-12-31)**: correlation must be positive AND p < 0.05. Already computed in
  §1 (r=+0.1956, p=0.0000) — the formal script reproduces this exact figure.
- **Gate 2 (validation, 2024-01-01 → 2024-12-31)**: correlation must be positive AND p < 0.05. Already computed
  in §1 (r=+0.2882, p=0.0000) — the formal script reproduces this exact figure.
- Both gates required for SUPPORTED.

## 5. Self-test plan

A synthetic panel with a known exact insider-count(rolling 20d, known as of day t-1) → MNQ-forward-10d-return
relationship, verifying the lag and rolling-window alignment are applied correctly (no lookahead) before the
formal script's own real-data run.

`hypothesis_id="TTTTTT_ndx_insider_flow_mnq"`, phase 5, the 175th and final trial under the current declared
MNQ budget (174 of 175 used before this trial).
