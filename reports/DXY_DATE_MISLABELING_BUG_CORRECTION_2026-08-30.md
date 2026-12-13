# CRITICAL DATA-INTEGRITY CORRECTION — DXY Full-History Dataset Date Mislabeling (Uniform One-Day-Early Shift)

**Found while investigating a candidate for the FX & XAU/USD track's own final variant-budget trial.** A free
Discovery-phase check (RESEARCH_RULES.md 0.15/0.20, no variant-budget cost) of a lagged real-DXY-vs-gold construction
produced a suspiciously enormous correlation (r=+0.3997, p=0.0000, n=3,019) — dramatically larger than the
near-identical construction using EUR/USD as a single-pair USD proxy (already closed as XAU/USD Hypothesis H8,
r=−0.0123, p=0.525). This size discrepancy was investigated rather than accepted, and traced to a genuine,
confirmed data-construction bug in `data/dxy/dxy_daily_full_history.csv` and `data/dxy/dxy_daily_2020_2023.csv`
— **NOT a real market relationship.** The candidate that surfaced this bug was NOT pursued as this track's
final trial once the bug was found (no variant-budget cost either way).

## 1. Root cause, confirmed directly

`scripts/build_dxy_dataset_full_history.py` and `scripts/build_dxy_dataset.py` both converted each raw Yahoo
Finance chart-API timestamp to **America/Chicago** before truncating to midnight (`.normalize()`) to derive a
calendar-date label. Directly inspecting the raw JSON confirmed Yahoo's own daily bar timestamps represent
**midnight America/New_York** exactly, in both winter and summer (e.g. `2007-01-02 05:00:00 UTC` = `2007-01-02
00:00:00-05:00` in New York; `2007-07-01 04:00:00 UTC` = `2007-07-01 00:00:00-04:00` in New York — both land
exactly on midnight, confirming the true anchor timezone). **Chicago is always exactly one hour behind New
York, year-round** (both US regions observe the same DST transition dates) — converting a "midnight New York"
timestamp to Chicago always lands at 23:00 the PREVIOUS day, and `.normalize()` then truncates that down to
the previous calendar day. This is a **uniform, 100%-of-rows, one-day-EARLY mislabeling** — not a DST-dependent
or intermittent bug, confirmed by direct inspection of both a winter and a summer example.

**Direct confirmation via a shift test**: recomputing the suspicious correlation with the DXY date label
shifted forward by exactly one day collapsed it from r=+0.3997 (p=0.0000) to r=+0.0003 (p=0.9950) —
essentially exactly zero — decisive proof the original result was a pure date-mislabeling artifact, not a
genuine forward-predictive relationship.

## 2. Scope — what this bug actually affects

Searched every script referencing `dxy_daily_full_history.csv` or `dxy_daily_2020_2023.csv`. **Only one
formal, decision-bearing test uses this dataset**:

- `scripts/phase6_hypothesis_aa_real_dxy_translation.py` — the FX & XAU/USD track's own Stage 2 (Strategy
  Engineering, RESEARCH_RULES.md 0.14) "real, tradable DXY" edge-translation test for the already-SUPPORTED Hypothesis
  AA (VIX change → forward broad-dollar-index return). This is Stage 2 engineering, not a Discovery-phase
  hypothesis gated by a variant budget — its own header already states "NOT logged against any pair's variant
  budget," so this correction consumes no trial on any track.
- `reports/DXY_EVIDENCE_GATHERING.md` (MNQ track) — an explicitly **Discovery-phase-only**, non-pre-registered
  evidence-gathering pass (its own title already states "Forward Claim Unstable") using a same-day DXY-vs-MNQ
  co-movement construction. Per RESEARCH_RULES.md 0.20, Discovery-phase findings carry no binding profitability claim
  regardless — flagged here as affected by the same underlying data bug, but not re-run in this correction,
  since nothing decision-bearing rested on it.

No formally pre-registered Phase 5 hypothesis on any track used this specific dataset — the FX-track's own
"dollar index momentum" family (Hypotheses F/BB/CC/EUR-BB/GBP-CC and the AA/decomposition family Y/BB/CC) all
use **DTWEXBGS** (the Federal Reserve's own broad trade-weighted dollar index, from FRED — a completely
separate data pipeline, unaffected by this bug) or **DTWEXAFEGS** (the G10-only Fed index, also FRED, also
unaffected). Confirmed by direct code inspection of each script's own data-loading logic.

## 3. Fix applied

`scripts/build_dxy_dataset_full_history.py` and `scripts/build_dxy_dataset.py` both corrected: `America/Chicago`
→ `America/New_York` (the timezone the raw data is actually anchored to), with an explanatory comment added at
the fix site in both files. Both datasets rebuilt from the already-downloaded raw JSON (no re-download needed):

- `data/dxy/dxy_daily_full_history.csv`: date range corrected from `2007-01-01 to 2026-08-20` to `2007-01-02 to
  2026-08-21` — every single date shifted exactly +1 day, confirming the uniform nature of the original bug.
  Boundary-case check re-verified and still passes (range 71.33–114.11, matching the documented 2008 low /
  2022 high).
- `data/dxy/dxy_daily_2020_2023.csv`: date range corrected from `2020-01-01 to 2023-12-28` to `2020-01-02 to
  2023-12-29`. Boundary-case check re-verified and still passes.

## 4. Corrected result for the one affected formal test — a genuinely reversed conclusion

**Original (buggy) reported result** (RESEARCH_RULES.md v17.259, `reports/FXGOLD_PHASE6_HYPOTHESIS_AA_STAGE2_TRANSLATION.md`):
dev (2008-2021, n=2658) **wrong-signed**, r=−0.0433, p=0.1436; validation (2022-2024, n=599) **wrong-signed AND
independently significant**, r=−0.0752, p=0.0492 — interpreted at the time as evidence that DXY's own narrower,
G10-only, safe-haven-currency-inclusive composition genuinely *reverses* the VIX-vs-dollar relationship found on
the broader DTWEXBGS index.

**Corrected result** (identical script, corrected date labels, re-run 2026-08-30):

| Construction | Dev (2008-2021) | Validation (2022-2024) |
|---|---|---|
| Original AA (DTWEXBGS, 26ccy, non-tradable) — unaffected, unchanged | r=+0.1571, p=0.0000 | r=+0.1561, p=0.0000 |
| Equal-weight 3-pair proxy — unaffected, unchanged | r=+0.0380, p=0.1976 | r=+0.0608, p=0.0968 |
| DXY-weighted 3-pair proxy — unaffected, unchanged | r=−0.0038, p=0.8908 | r=+0.0565, p=0.0968 |
| **REAL DXY (DX-Y.NYB), corrected** | **r=+0.0758, p=0.0068** | **r=+0.0591, p=0.1012** |

**The corrected real-DXY result is CORRECTLY SIGNED on both blocks, and independently SIGNIFICANT on
development** (p=0.0068) — the exact opposite qualitative conclusion from the original buggy finding
(wrong-signed, and significantly so in validation). The corrected magnitude sits between the two synthetic
3-pair proxies and the original DTWEXBGS relationship — directionally consistent with, not contradicting,
Hypothesis AA's own original finding, unlike the original (buggy) analysis's own conclusion that real DXY
"closes off" the tradable-vehicle path.

**Honest, disclosed nuance**: the corrected validation-block result is a genuine near-miss (p=0.1012), not an
independent pass — this does not elevate real DXY to a second confirmed instrument, but it does remove the
specific, actively-misleading "reversed sign" finding that had previously been used to argue AGAINST pursuing
a real-DXY vehicle. The most parsimonious reading, now consistent across all three DXY-adjacent constructions
(equal-weight, DXY-weighted, and now the corrected real DXY), is a real but small, not-yet-independently-
validated signal — not a compositional reversal.

## 5. What this changes and does not change

- **Hypothesis AA's own original, frozen SUPPORTED disposition (on DTWEXBGS) is entirely unaffected** —
  DTWEXBGS is a separate, unrelated data pipeline (RESEARCH_RULES.md 0.7/0.20/0.22 — this correction touches only a
  downstream Stage 2 translation question, never the underlying Discovery-phase finding).
- **The specific "real DXY reverses the sign, closing off this translation path" conclusion is WITHDRAWN and
  corrected** — the real, tradable ICE US Dollar Index does NOT reverse the relationship once its own dates
  are labeled correctly; it shows a weaker but correctly-signed, dev-significant version of it.
- **No variant-budget trial is consumed on either track by this correction** — the original test was already
  Stage 2 engineering work exempt from the budget, and this is a data-integrity fix to that same exempt work,
  not a new hypothesis.
- **`reports/FXGOLD_PHASE6_HYPOTHESIS_AA_STAGE2_TRANSLATION.md` gains a correction banner** pointing here,
  rather than having its own historical text silently rewritten (RESEARCH_RULES.md 0.11's append-only convention,
  matching the precedent already established for the JJJ/H47 pooled-P&L correction).
- **A general, reusable lesson for this project**: whenever converting a raw exchange-timestamp series to a
  calendar-date label via a timezone conversion, verify which timezone the raw data is ACTUALLY anchored to
  by direct inspection (as done here, and as should have been done originally) — never assume a plausible-
  looking regional timezone (e.g., "Chicago," home of CME/ICE futures trading) is the correct one without
  checking. A one-hour timezone-offset error that happens to straddle a midnight boundary silently produces a
  systematic, uniform date-mislabeling bug that can dramatically inflate an otherwise-null correlation into a
  spurious, highly "significant"-looking one when combined with any subsequent forward-lag construction.
