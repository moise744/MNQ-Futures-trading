# FX & XAU/USD Track — Phase 6 (Stage 2 Strategy Engineering) — Hypothesis AA Edge-to-Instrument Translation

> **⚠ CORRECTION, 2026-08-30 — the "real DXY reverses the sign" conclusion below is WITHDRAWN, corrected by a
> confirmed data-integrity bug.** `data/dxy/dxy_daily_full_history.csv` (used by the "REAL DXY" step of this
> report, §5 below) was built with a date-labeling bug — every single date was mislabeled exactly one day
> EARLY, due to converting Yahoo's own midnight-New-York-anchored raw timestamps to America/Chicago before
> truncating to a calendar date (Chicago is always one hour behind New York year-round, so this always rounds
> down to the previous day). **Corrected result, real DXY**: dev (2008-2021) r=+0.0758, p=0.0068 —
> **correctly signed AND significant**, not the originally-reported wrong-signed r=−0.0433, p=0.1436;
> validation (2022-2024) r=+0.0591, p=0.1012 — correctly signed, a genuine near-miss, not the originally-
> reported wrong-signed-and-significant r=−0.0752, p=0.0492. The real, tradable ICE US Dollar Index does NOT
> reverse Hypothesis AA's own relationship once dated correctly — it shows a weaker but directionally
> consistent version of it. Full root-cause, scope, and corrected-result detail:
> `reports/DXY_DATE_MISLABELING_BUG_CORRECTION_2026-08-30.md`. This does not affect Hypothesis AA's own
> original, frozen SUPPORTED disposition on DTWEXBGS (a separate, unaffected data pipeline) — only the
> downstream "real DXY" translation conclusion in §5 below is corrected. The rest of this report (the two
> synthetic 3-pair proxy translations, §§1-4) is unaffected and unchanged.

**Date:** 2026-08-23
**Status:** Stage 2 engineering step, NOT Discovery-phase hypothesis testing — not logged against any pair's variant budget (RESEARCH_RULES.md 0.14, matching the MNQ track's own established precedent for Stage 2 work on an already-validated mechanism).
**Governing framework:** RESEARCH_RULES.md 0.14 (Stage 1→2→3), 0.2 (Edge/Signal-Entry/Execution layering), 0.7 (no re-specification after seeing a result).

---

## 1. Why this step

Hypothesis AA (`FXGOLD_USDJPY_PHASE5_HYPOTHESIS_AA_RESULTS.md`) is the FX & XAU/USD track's strongest, most stable ★ SUPPORTED ★ finding: daily VIX changes predict the broad trade-weighted U.S. dollar index's (DTWEXBGS) own forward 1-day return, with a remarkably stable, strongly significant correlation in both the development block (2008-2021, r=+0.1571, p=0.0000) and the validation block (2022-2024, r=+0.1561, p=0.0000).

**The problem this step addresses**: DTWEXBGS is a Federal Reserve-published research index over ~26 currencies — it is **not itself a tradable instrument**. Before any further Stage 2 engineering (stop design, execution layer, position sizing, capital estimate — RESEARCH_RULES.md 0.14), the first question is whether this validated macro relationship can actually be captured through instruments this project owns and can trade: USD/JPY, EUR/USD, and GBP/USD.

This is explicitly **not** new Discovery-phase hunting. Hypothesis AA is already validated; this step asks how, not whether, to engineer around it — squarely RESEARCH_RULES.md 0.14's Stage 2 definition ("determine holding period, stop methodology, position sizing... from the validated mechanism's own characteristics").

**What Discovery already showed** (context, not re-tested here): the VIX effect does **not** cleanly transfer to any single pair. USD/JPY (Hypothesis C) was decisively wrong-signed. EUR/USD (Hypothesis C) and GBP/USD (Hypothesis B) were mixed/weak, both underpowered near-misses in the theory's own predicted direction on validation only. This step tests whether a **disclosed, principled combination** of the three pairs fares better than any single leg alone, since DTWEXBGS's own edge is inherently a broad-basket phenomenon that no individual pair needs to reproduce on its own.

## 2. Three independently-justified constructions tested

Per RESEARCH_RULES.md 0.7's discipline against tuning a construction after seeing its own result, **two weighting schemes were chosen for reasons fixed before either was run**, not searched over:

**Construction 1 — equal weight** (a neutral, no-information baseline, the simplest possible combination):
```
proxy_ret[t] = (1/3) * (usdjpy_ret[t] - eurusd_ret[t] - gbpusd_ret[t])
```
(USD/JPY rising = dollar strengthening under its JPY-per-USD convention; EUR/USD and GBP/USD rising = dollar weakening under their USD-per-currency convention, hence the sign flip on those two legs — RESEARCH_RULES.md's own standing quoting-convention discipline, applied here to construct the proxy, not to interpret a result after the fact.)

**Construction 2 — DXY-weighted** (the real, publicly published ICE US Dollar Index methodology weights, fixed by that index's own 1973 base specification, independent of anything measured in this project — and, unlike DTWEXBGS, DXY itself is a real, liquid, tradable futures/CFD instrument, making this construction directly relevant to a future Stage 3 vehicle question):
```
Official DXY weights: EUR 57.6%, JPY 13.6%, GBP 11.9%, CAD 9.1%, SEK 4.2%, CHF 3.6%
Renormalized over EUR+JPY+GBP only (83.1% of the full basket, since CAD/SEK/CHF
are not currently in this project's owned FX corpus):
  W_EUR = 57.6/83.1 = 0.6931, W_JPY = 13.6/83.1 = 0.1637, W_GBP = 11.9/83.1 = 0.1432

proxy_ret[t] = -W_EUR * eurusd_ret[t] + W_JPY * usdjpy_ret[t] - W_GBP * gbpusd_ret[t]
```

Both use the identical methodology as the original Hypothesis AA test: `block_bootstrap_correlation` against daily VIX change, on the identical frozen dev (2008-2021) / validation (2022-2024) splits, with no new data acquisition (VIX and the three FX pairs are all already-owned Dukascopy/FRED corpora).

**Construction 3 — the real, directly tradable ICE US Dollar Index itself (DXY, Yahoo ticker DX-Y.NYB)**, added as a follow-up once Constructions 1 and 2 both showed substantial dilution, and named explicitly in §4 below as the most promising remaining path before it was tested. Rather than a synthetic combination of only the 3 owned pairs, this tests VIX directly against DXY's own real price series — a genuinely different question ("does the actual tradable index show the effect") rather than "can 3 arbitrary pairs approximate a 26-currency index." Data: `data/dxy/dxy_daily_full_history.csv`, built this session by extending the MNQ track's own pre-existing, boundary-verified 2020-2023 DXY dataset (`data/dxy/dxy_daily_2020_2023.csv`, `scripts/build_dxy_dataset.py` — RESEARCH_RULES.md 0.11 reuse of the download *method* and *source* only, never of that track's own MNQ-specific Discovery-phase finding, per 0.12's non-transfer principle) to the full available history (2007-01-02 through present, via the same no-auth Yahoo Finance public chart API). Boundary-verified against DXY's own well-documented historical extremes before use: fetched range 71.33–114.11, matching the ~70.7 March 2008 all-time low and the ~114.1 late-2022 multi-decade high.

## 3. Results

| Construction | Dev block (2008-2021) | Validation block (2022-2024) |
|---|---|---|
| **Original AA (DTWEXBGS, 26ccy, non-tradable)** | r=+0.1571, **p=0.0000** | r=+0.1561, **p=0.0000** |
| Equal-weight 3-pair proxy | r=+0.0380, p=0.1976 | r=+0.0608, p=0.0968 |
| DXY-weighted 3-pair proxy | r=-0.0038, p=0.8908 | r=+0.0565, p=0.0968 |
| **Real DXY (DX-Y.NYB, tradable)** | r=**-0.0433**, p=0.1436 | r=**-0.0752**, **p=0.0492** |

The two 3-pair constructions are **directionally consistent on the validation block** (both correctly signed, both a genuine near-miss at p≈0.097) but far weaker than the original DTWEXBGS relationship, and neither reaches significance on either gate. The equal-weight construction is correctly signed on development (weak, p=0.198); the DXY-weighted construction is essentially exactly zero on development (r=-0.004).

**The real, tradable DXY index is a materially more decisive — and more concerning — result than either synthetic proxy: it is wrong-signed on both gates, and independently significant in the WRONG direction on validation (p=0.0492).** This is not merely "weaker than DTWEXBGS" the way the two 3-pair proxies were — VIX changes predict a *weaker*, not stronger, dollar on the real DXY index during 2022-2024, the opposite of what Hypothesis AA's own original finding and both 3-pair proxies all point toward.

**A genuinely informative comparison, not merely three failed attempts**: the "textbook correct" DXY weighting for the 3-pair proxy — which gives EUR/USD roughly 70% of the proxy's weight, matching its real-world dominance in the actual U.S. Dollar Index — performs no better than, and on development slightly worse than, the naive equal-weight guess. And now, the real DXY index itself — which by construction *is* that same EUR-dominated, 6-currency basket — actively reverses sign. **This strongly suggests Hypothesis AA's own edge is not a general "dollar strengthens on VIX spikes" phenomenon at all — it is substantially or specifically a property of DTWEXBGS's own broader composition**, which (unlike DXY) includes major emerging-market currencies (CNY, MXN, KRW, INR, and others) alongside the G10 majors. A plausible, mechanistically coherent explanation, offered but not further tested here (RESEARCH_RULES.md 0.7): emerging-market currencies are well-documented to depreciate sharply against the dollar during risk-off/VIX-spike episodes, while DXY's own G10-only basket includes JPY and CHF — both classic safe-haven currencies that can *strengthen* against the dollar in the same episodes, partially or fully offsetting the EM-driven signal that DTWEXBGS captures. This project's own instrument universe (RESEARCH_RULES.md 0.24 point 1: USD, EUR, GBP, JPY, CHF, AUD, NZD, CAD) contains **no emerging-market currency** — meaning the specific channel that may be driving DTWEXBGS's own result could be structurally outside what this track can directly trade at all.

## 4. Interpretation — a materially more decisive Stage 2 limitation than initially understood

**The core finding, updated after the third construction: none of the three tested translations reproduces Hypothesis AA's own DTWEXBGS-based edge — and the most direct, most literal translation (the real, tradable DXY index itself) reverses its sign.** This is stronger and more informative than the two-construction picture reported earlier in this document: it is not merely "the proxy needs more work," it is evidence that the specific broad-basket composition of DTWEXBGS — not G10 currency strength in general — may be doing the real work in the original finding.

**Three honest readings, updated**:

1. **The mechanism may be substantially EM-currency-driven, a channel this project's instrument universe does not currently include.** Testing this directly (e.g., acquiring a real EM-inclusive proxy, or a currency pair against an EM currency) would be a materially different, larger scope change to this track's own instrument universe (RESEARCH_RULES.md 0.24 point 1) — not attempted here, and not a small step.
2. **A real, tradable DXY futures/CFD contract — tested directly in §2-3 above — does NOT rescue the mechanism.** This closes off what had been named as the most promising remaining path; it is disclosed here as tested and found wanting, not left open.
3. **The VIX→broad-dollar relationship (on DTWEXBGS specifically) may be most useful as a regime/context filter for other, already-tradable signals — never as its own standalone tradable position**, since every attempt to trade "dollar strength" directly via an owned or readily-acquirable G10 instrument has now failed to reproduce the effect, in one case decisively reversing it.

**None of these is chosen or pursued further in this same step**, consistent with RESEARCH_RULES.md 0.7's standing discipline against reaching for a rescue construction immediately after a weak or reversed result — each is named explicitly as a legitimate, separately-scoped future direction, with reading 2 now closed rather than open.

## 5. What this does not change

Hypothesis AA's own frozen SUPPORTED disposition on DTWEXBGS is entirely unaffected — this is a downstream translation question, not a re-test of the original finding (RESEARCH_RULES.md 0.7/0.20). No variant budget was spent on either pair (Stage 2 engineering, per 0.14). New data was acquired this step (the full-history DXY series, an extension of an already-owned MNQ-track data asset via RESEARCH_RULES.md 0.11 reuse) but no new FX pair or currency was onboarded. This step does not resolve which of the two remaining named future directions (§4) is best — that remains an open Stage 2/3 question, most plausibly resolved by treating Hypothesis I (already directly tradable, no translation problem) as the primary Stage 2 engineering target going forward, or by using AA as a context filter rather than a standalone position.
