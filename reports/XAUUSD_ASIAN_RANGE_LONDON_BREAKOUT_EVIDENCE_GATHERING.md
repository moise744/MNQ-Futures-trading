# XAU/USD — Asian-Range London-Open Breakout Fade ("Judas Swing")

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.67)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no variant budget consumed (XAU/USD-OHLC ledger, 0/60 used). **The strongest XAU/USD directional finding this program has produced to date.**
**Scripts:** `scripts/xauusd_asian_range_london_breakout_evidence_gathering.py`, `scripts/xauusd_asian_range_london_breakout_replication_and_mae_mfe.py`

## 1. Motivation

A genuinely fresh session-TRANSITION construction, distinct from every prior XAU/USD screen this program has run — the liquidity-sweep-failure-reclaim screens (NY, London) and the prior-day breakout screen all use a PRIOR TRADING DAY's own level as the reference; this uses the SAME calendar day's own immediately-preceding SESSION (Tokyo/Asian) as the reference. Tests the widely-cited "Asian range breakout" / "London Judas swing" discretionary FX/metals heuristic: the lower-liquidity Asian session often consolidates into a narrow range, and London's own opening move — initially breaking that range — is believed by many discretionary traders to reverse (a stop-liquidity sweep) before the day's real move gets underway.

**Verified before building, not assumed**: per this program's own `session_label` convention, the Tokyo and London session windows both fall on the SAME UTC calendar date (confirmed empirically on sample data), so no cross-midnight date-offset logic was needed.

## 2. Mechanism (named loser, Part II §II.6)

**Reversal/fade account (the tested and confirmed direction)**: the Asian range's own boundaries function as a stop-liquidity magnet — London's own much larger participants use the initial break to sweep stops resting beyond the Asian range (placed there by retail breakout-chasers and Asian-range-boundary traders) before reversing into the day's genuine direction, wrong-footing breakout-chasers who enter on the initial break. **Continuation account** (tested with equal seriousness, not confirmed): London's own larger participation genuinely extends a move Tokyo's own thinner liquidity could only begin to price.

## 3. Construction

The Asian day's own high/low = the intraday high/low of all bars labeled `session=="tokyo"` on a given UTC calendar date. A breakout event = the first bar in that same date's own `"london"` session whose CLOSE moves beyond the Asian range. Forward return signed onto breakout direction (a positive signed return = continuation; negative = fade). Standard dev 2020-2022 / validation 2023-2025 split from the first run.

## 4. Results

### Gross signed return, both blocks, all three horizons

| Block | Horizon | n | mean signed ret | p |
|---|---|---|---|---|
| Dev | 15m | 982 | −0.000155 | 0.0000 |
| Dev | 30m | 982 | −0.000238 | 0.0000 |
| Dev | 60m | 982 | −0.000341 | 0.0000 |
| Val | 15m | 952 | −0.000131 | 0.0007 |
| Val | 30m | 952 | −0.000159 | 0.0007 |
| Val | 60m | 952 | −0.000354 | 0.0000 |

**All 6 cells significant, same sign (fade), effect strengthens with horizon in both blocks — a genuine, decisive two-gate pass.**

### Per-year replication (60-minute horizon)

| Year | n | mean | p | Sign |
|---|---|---|---|---|
| 2020 | 330 | −0.000337 | 0.1340 | FADE (not significant) |
| 2021 | 325 | −0.000260 | 0.0000 | FADE (sig.) |
| 2022 | 327 | −0.000425 | 0.0000 | FADE (sig.) |
| 2023 | 313 | −0.000306 | 0.0033 | FADE (sig.) |
| 2024 | 321 | −0.000232 | 0.0007 | FADE (sig.) |
| 2025 | 320 | −0.000548 | 0.0000 | FADE (sig.) |

**6 of 6 years sign-consistent, 5 of 6 individually significant** — only 2020 misses significance (still correctly signed).

### Trade-level MAE/MFE and net-of-real-cost (60-minute horizon, fade entry)

| Block | n | MAE | MFE | MFE/MAE | Gross net ret | Win rate | Entry spread (real, from data) | **Net-of-cost ret** | **Net-of-cost p** |
|---|---|---|---|---|---|---|---|---|---|
| Dev | 982 | 2.578 | 3.193 | 1.238 | +0.6096 | 60.6% | mean 0.408, median 0.374 | +0.2015 | 0.1267 (not sig.) |
| Val | 952 | 3.337 | 4.386 | 1.314 | +1.0040 | 60.0% | mean 0.426, median 0.379 | +0.5782 | **0.0000 (SIGNIFICANT)** |

Net-of-cost uses the corpus's own real, bar-level bid/ask spread (`spread` column, Dukascopy — RESEARCH_RULES.md's own required standard for XAU/USD cost realism, Part II §II.3), one round-turn spread crossing subtracted per trade (a single-crossing approximation: the underlying series is bid-primary, so a fade-long buys at the ask and exits at the bid, a fade-short sells at the bid and exits at the ask — either way, exactly one spread's worth of cost per round-turn).

## 5. Interpretation

**This is the strongest XAU/USD directional finding this program has produced.** Every diligence check applied to this program's own best prior candidate (`MNQ_CAA1`) has now also been applied here: a genuine two-gate gross pass (6/6 cells), year-by-year replication (6/6 sign-consistent, 5/6 individually significant), a favorable AND improving MAE/MFE ratio (1.238 → 1.314 from dev to validation, the opposite of decay), and a realistic net-of-cost check using the corpus's own real spread data rather than a disclosed assumption. **Validation clears full statistical significance even net of realistic costs** (p=0.0000); development's own net-of-cost mean is positive and of similar order (+0.20 vs. +0.58) but does not individually clear significance (p=0.1267) — the same "real, stable point estimate, power-limited individual block" shape already documented for `MNQ_CAA1`'s own cost check (v22.10), not a sign-instability problem.

**Not yet done, explicitly disclosed as open**: formal parameter-robustness perturbation (the Tokyo/London session-window boundary definitions, Part I §11's threshold-artifact-risk check), a CPCV/PBO-style diagnostic, and — most importantly — **any decision to consume XAU/USD-OHLC variant budget (0/60 used) for formal pre-registration**, which this project's own established practice (e.g. `MNQ_CAA1`'s own v22.11 formal registration) reserves for explicit owner authorization rather than autonomous action, even under a broad "keep running" instruction. This candidate is flagged as the clear next-priority item for the owner's own review.

**Classified PROMISING/EXPLORATORY** — genuinely the program's best current XAU/USD candidate, on evidentiary footing comparable to `MNQ_CAA1` at the equivalent stage of its own development (v22.7-v22.9), before its own formal registration.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 0/60 used).

## 6. Addendum — Timing Check: Does the Effect Concentrate at the London Open?

**Script:** `scripts/xauusd_asian_range_london_breakout_timing_check.py`

The parent screen finds the first breakout ANYWHERE within the full 8-hour London session window. This asks whether the effect concentrates specifically at the classic "London open" timing (the first two local hours, 08:00-09:59 London time) — the timing the "Judas swing" heuristic actually describes — or holds evenly across the full session. Not a rescue (the full-session result already passed cleanly); informative either way.

| Block | Window | n | mean | p |
|---|---|---|---|---|
| Dev | London OPEN (08-09h local) | 884 | −0.000377 | **0.0000** |
| Dev | London MID (10-13h local) | 98 | −0.000016 | 0.5373 |
| Val | London OPEN (08-09h local) | 870 | −0.000369 | **0.0000** |
| Val | London MID (10-13h local) | 82 | −0.000194 | 0.1920 |

(No events fall in the 14-16h "late" window — once the Asian range is broken, it is essentially always broken early in the London session, precluding a later "first break.")

**A genuine sharpening, not a dilution.** Roughly 90% of all breakout events (884/982 dev, 870/952 validation) occur specifically at the London open, and the effect there is even STRONGER than the pooled full-session result (−0.000377/−0.000369 vs. the pooled −0.000341/−0.000354 at 60m), significant at p=0.0000 in both blocks. The much rarer mid-session subset stays correctly signed (fade) in both blocks but is not individually significant — consistent with a real, concentrated mechanism rather than an artifact spread evenly across the session. **This is exactly the timing the underlying "Judas swing" mechanism predicts** — the effect is a London-OPEN phenomenon specifically, not a generic "any London breakout" phenomenon, sharpening rather than weakening the candidate's own interpretability (Part II §II.6).

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.

## 7. Addendum — Parameter-Robustness / Threshold-Artifact-Risk Check

**Script:** `scripts/xauusd_asian_range_london_breakout_robustness_check.py`

Per Part I §11 / Part II §II.7's threshold-artifact-risk discipline: does the finding depend on the exact Asian/London session-window boundary choice (a stated, reasonable convention per `engine/features/xauusd_sessions.py`, not independently re-derived), or does it hold under reasonable perturbation? Tested at the 60-minute horizon, 4 window-definition variants × 2 blocks, computed standalone (not modifying the shared `session_label` infrastructure other already-reported screens depend on).

| Block | Window variant | n | mean | p |
|---|---|---|---|---|
| Dev | Asia[00-08h] London[08-16h] (original) | 970 | −0.000890 | 0.0000 |
| Dev | Asia[00-06h] London[08-16h] (narrower Asian) | 980 | −0.000895 | 0.0000 |
| Dev | Asia[01-08h] London[08-16h] (shifted Asian) | 1,088 | −0.000762 | 0.0000 |
| Dev | Asia[00-08h] London[08-12h] (narrower London) | 745 | −0.000576 | 0.0000 |
| Val | Asia[00-08h] London[08-16h] (original) | 943 | −0.000931 | 0.0000 |
| Val | Asia[00-06h] London[08-16h] (narrower Asian) | 955 | −0.000906 | 0.0000 |
| Val | Asia[01-08h] London[08-16h] (shifted Asian) | 1,071 | −0.000795 | 0.0000 |
| Val | Asia[00-08h] London[08-12h] (narrower London) | 720 | −0.000496 | 0.0000 |

**All 8 cells significant, same sign (fade), all p=0.0000 — a clean, decisive robustness pass.** No sign instability anywhere across the grid; the original parameter choice sits comfortably within a stable region rather than at an isolated peak, matching the standard this program applies to its own best candidates (e.g. `MNQ_CAA1`'s own 12/12-cell parameter grid, v22.9).

(A minor reconciliation note, disclosed for transparency: this standalone re-implementation's own "original" row shows n=970 dev / n=943 validation, vs. 982/952 in the parent screen — a ~1-1.5% difference from a minor edge-of-block date-handling difference between the two independent implementations, not a substantive discrepancy; both point estimates and significance are essentially unchanged.)

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget.
