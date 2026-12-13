# MNQ — Weekend Gap (Fri Close → Mon Open) vs. Ordinary Overnight Gap

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.42)
**Status:** Discovery-phase screen. Budget-free (Part II §II.12) — no additional variant budget consumed.
**Script:** `scripts/mnq_weekend_gap_fill_evidence_gathering.py`

## 1. Motivation

A narrower, distinct cut of the already-tested overnight gap-fill screen (v22.26, MARGINAL, which pooled all trading days together): does the weekend gap (Friday RTH close → Monday RTH open) show a different fill/continuation character than an ordinary weekday-to-weekday overnight gap? The weekend gap has a structurally different character — roughly 2.5 days of information accumulation with a thin, low-liquidity Sunday-evening Globex reopening in between, rather than a continuous overnight session.

## 2. Mechanism and named loser (Part II §II.6)

Weekend gap-fill (reversion): thin weekend/Sunday-evening liquidity may produce an even less information-efficient gap than an ordinary overnight move, with more room for Monday-session participants to correct it. Weekend gap-and-go (continuation): 2.5 days of accumulated information is structurally more likely to reflect genuine new information, and should be *less* likely to fully reverse than an ordinary overnight gap. Both tested with equal seriousness — this screen does not assume the weekend version is simply a stronger copy of the daily one in either direction.

## 3. Construction

Reuses `build_daily_gaps` from v22.26 verbatim. Days split by weekday: Monday (the weekend-gap subset) vs. all other trading days (the ordinary weekday-overnight subset). Same forward-return construction, cost/direction conventions, and dev 2020-2022/validation 2023-2025 split as v22.26.

## 4. Results

| Subset | Block | 5m | 10m | 15m | 30m | 60m |
|---|---|---|---|---|---|---|
| **Weekend** | Dev (n=155) | +0.000142 (0.59) | +0.000186 (0.50) | +0.000230 (0.44) | +0.000280 (0.24) | +0.000695 (**0.035**) |
| **Weekend** | Val (n=154) | +0.000120 (0.44) | +0.000016 (0.84) | +0.000095 (0.66) | −0.000350 (0.25) | −0.000226 (0.47) |
| **Weekday** | Dev (n=618) | −0.000390 (**0.0007**) | −0.000272 (0.078) | −0.000234 (0.135) | −0.000183 (0.354) | −0.000278 (0.231) |
| **Weekday** | Val (n=619) | −0.000059 (0.44) | −0.000103 (0.25) | −0.000029 (0.79) | −0.000015 (0.99) | −0.000039 (0.92) |

(Weekday here means all non-Monday trading days, matching v22.26's own construction restricted to a subset.)

## 5. Interpretation

**A genuinely informative decomposition of v22.26's own original pooled finding.** The weekday-only subset (ordinary overnight gaps) shows the SAME reversion-leaning pattern v22.26 found pooled — and slightly sharper: all 10 cells (5 horizons × 2 blocks) lean gap-fill/reversion with no sign flip anywhere, development significant at 5m (p=0.0007, actually *stronger* than the original pooled p=0.0040), validation correctly signed at every horizon though not individually significant. Excluding Mondays did not dilute the reversion signal — if anything it sharpens it slightly, suggesting the weekend subset was mildly diluting, not contributing to, the original pooled reversion pattern.

**The weekend gap shows a genuinely different, non-replicating character.** Development leans *continuation* at all five horizons (the opposite sign from the weekday subset), reaching significance only at 60 minutes (p=0.035, n=155) — but validation does not confirm this: it stays continuation-leaning at the three short horizons (none significant) before flipping to reversion-leaning at 30m and 60m (also none significant). This is not a clean, sign-consistent result in either direction.

**Classified NULL for the weekend-gap subset specifically** — a single significant cell in development that does not survive to validation, with an outright sign flip at the longer horizons, is not evidence of a real effect. **The weekday (ex-Monday) subset is now a slightly cleaner, more sign-consistent restatement of v22.26's own MARGINAL classification** — same overall status (real, sign-consistent development effect, insufficient for SUPPORTED/PROMISING once validation is honestly checked), but with the weekend "noise" now identified and separated out rather than pooled in.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
