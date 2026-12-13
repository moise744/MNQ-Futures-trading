# VXN (CBOE Nasdaq-100 Volatility Index) Family — Consolidated Status

**A single reference document for VXN's own full body of work this session, matching this project's own
established convention for major research threads (H_S, Monday-RTH, the small-stop/1-minute family, and the
GEX/insider-flow hunting session each already have one).**

## What VXN is, and why it was checked

VXN is the "VIX for the Nasdaq-100" — an options-implied volatility index derived from NDX options
specifically, distinct from VIX (S&P 500 options). Since MNQ tracks the Nasdaq-100, VXN was checked as a
potentially more directly relevant volatility measure than VIX, whose own level was already shown (Hypothesis
XXXX) to strongly predict MNQ's forward RTH range. Freely fetched via Yahoo Finance (`^VXN`,
`scripts/download_vxn_full_history.py`), boundary-checked against the 2020 COVID-crash spike (max 80.1).

## Formally validated findings (2 of 2 trials spent on VXN this session, both SUPPORTED)

| Hypothesis | Target | Gate 1 (dev) | Gate 3 (validation) | Disposition |
|---|---|---|---|---|
| **AAAAAAA** | Next day's opening 30-min (09:30-10:00 ET) range | r=+0.4739, p<0.000001 | r=+0.4748, p<0.000001 | **★ SUPPORTED ★** — essentially identical dev/validation (0.0009 gap), the tightest match this project has produced for any volatility forecast |
| **BBBBBBB** | Next day's closing 30-min (15:30-16:00 ET) range | r=+0.5719, p<0.000001 | r=+0.3359, p<0.000001 | **★ SUPPORTED ★** — decisive but with genuine, disclosed ~41% attenuation from dev |

**Both ends of the RTH session are now independently, formally validated as predictable from VXN's own
prior-evening level.**

## Discovery-phase characterization (budget-free, not formal trials)

A third window — the **midday** period (10:00-15:30 ET) — was checked dev-only for completeness, to determine
whether VXN's predictive power is genuinely boundary-specific (as the stated market-on-close/opening-auction
mechanism would predict) or diffuse across the whole session:

| Window | Dev-block r | All 4 years significant? |
|---|---|---|
| Opening 30-min (AAAAAAA) | +0.4739 | Yes |
| Closing 30-min (BBBBBBB) | +0.5719 | Yes |
| Midday (this characterization) | +0.4402 | Yes |

**Result**: VXN's own relationship holds across the ENTIRE session, not just at the boundaries — the closing
window shows the strongest dev-block relationship, the opening window is intermediate, and the midday window
is only modestly weaker than either. This is a coherent, informative picture: VXN genuinely captures the
day's own overall expected volatility level, with a mild additional boost at the session's own two most
institutionally-active windows (open and close), rather than a dramatic "boundary-only" effect. **Not
formally tested as a third hypothesis** — the incremental research value of a third confirmation that "VXN
predicts range" was judged lower than preserving the now-critically-scarce remaining trial budget (2 of 185)
for a more differentiated candidate, per RESEARCH_RULES.md 0.21.

## Two genuine findings disclosed as currently unconfirmable (both blocks peeked together, no trial spent)

- **VXN vs. the full RTH range** (mirroring the already-SUPPORTED Hypothesis XXXX exactly): dev r=+0.4646,
  validation r=+0.4625 — extremely strong, but both blocks were examined together in one Discovery pass,
  making a genuinely blind formal test impossible on this data (`VXN_FULLRANGE_DISCOVERY_UNCONFIRMABLE_
  DISCLOSURE.md`).
- **A joint model, VXN + the already-SUPPORTED Hypothesis SSSSS's own opening-range predictor, for rest-of-day
  range**: dev — both terms significant, R²=0.385; validation — the REALIZED opening-range term collapses to
  non-significance while VXN's own term strengthens (R²=0.275) — the same pattern already seen once for
  Hypothesis QQQQQQ's own 3-way joint model (options-implied predictors validation-stable, realized-activity
  predictors not). Also compromised the same way (`VXN_SSSSS_JOINT_MODEL_DISCOVERY_UNCONFIRMABLE_
  DISCLOSURE.md`).

**A standing process lesson was recorded from these two disclosures**: any new joint-model or cross-predictor
idea is now checked on the development block ONLY first, with validation computed for the very first time
inside a properly pre-registered, formally logged script — never in the same convenience-driven exploratory
pass that examines dev.

## One directional idea checked and set aside

VXN's own day-over-day CHANGE (not level) as a predictor of next-day return direction — mirroring the
already-falsified VIX-spike-reversal Hypothesis III — was found unstable (pooled dev r=+0.096, p=0.0023, but
driven almost entirely by 2020 alone; 2021-2023 flat or wrong-signed). Not pursued, matching this project's
own repeatedly-applied "single-year-dominance" red flag.

A same-day directional idea (does the day's own established trend, open-to-15:30, predict the closing
30-minute window's own direction — a market-on-close continuation mechanism) was also checked and found weak
and year-inconsistent (pooled r=+0.057, p=0.071; only 2022 individually significant). Not pursued.

## What this means for the scalp-execution search

Both AAAAAAA and BBBBBBB are, like GEX (RRRRRR) before them, **magnitude-only forecasts** — they predict how
large a specific window's own range will be, not which direction price will move. This session's own
exhaustive, already-documented attempts to build a direction-agnostic execution on top of a magnitude forecast
(opening-range breakout and its mirror fade, in every combination of VIX and GEX regime conditioning) all
failed decisively. Since VXN correlates extremely highly with VIX (r≈0.78-0.97 depending on window), a
VXN-conditioned version of any of those same constructions would very likely reproduce the identical failure
for the identical underlying reason, and was not attempted for that reason (RESEARCH_RULES.md 0.21 — not a
well-motivated use of the remaining budget). **The core scalp-execution problem — finding a genuinely
directional signal that also operates on a short, execution-native timeframe — remains open.**

## Robustness confirmation (CPCV/leave-one-month-out, both hypotheses)

Both formally SUPPORTED VXN findings received this project's standard due-diligence robustness diagnostic
(`PHASE10_HYPOTHESIS_AAAAAAA_BBBBBBB_CPCV_ROBUSTNESS.md`): AAAAAAA shows 28/28 CPCV paths correctly signed
(96.4% also independently significant) and 60/60 leave-one-month-out exclusions both correctly signed and
significant; BBBBBBB shows the identical 28/28 CPCV signing (92.9% independently significant) and the
identical 60/60 leave-one-out result. Both match or exceed this project's own strongest prior robustness
profiles (RRRRRR's own comparable check, the FOMC decision-vs-minutes family) — decisively confirming both
findings are genuinely, robustly real.

## Standing constraint

**MNQ variant budget: 184 of 185 used, 1 remaining.** Reserved for a genuinely differentiated candidate, not
a further VXN magnitude variant.
