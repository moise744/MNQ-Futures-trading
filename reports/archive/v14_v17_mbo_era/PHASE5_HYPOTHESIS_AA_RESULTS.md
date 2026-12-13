# Phase 5 — Hypothesis AA Results: Post-NVIDIA-Earnings Volatility Regime on MNQ — SUPPORTED, DESCRIPTIVE ONLY

**Result: SUPPORTED, decisively — descriptive only, no Category B/C.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_AA_PREREGISTRATION.md` — no definition, threshold, or decision rule was changed
after seeing output. Full console output and script:
`scripts/phase5_hypothesis_aa_nvda_earnings_vol_regime.py`. **Genuinely MNQ-native — sourced via a fresh
WebSearch discovery pass on Nasdaq-100/MNQ-specific mechanisms, not ported from or motivated by the XAU/USD
track** (gold has no earnings-driven single-constituent concentration mechanism; this candidate could not have
come from that track by construction).

## 1. What was tested

Difference-in-differences: (16:00–17:30-ET-minus-15:00–16:00-ET realized volatility on NVIDIA
earnings-release days) vs. (the same construction on ordinary weekdays), 2020–2023 development block. All 17
of 17 verified NVIDIA earnings dates (sourced directly from SEC EDGAR's own 8-K filing history — ground truth,
not a third-party list) had valid pre/post windows.

## 2. Result

**Diff-in-diff = +0.000216, 95% CI = [+0.000106, +0.000333], p = 0.0000.** The construction here differs from
Hypotheses V/W/Z in a genuinely informative way, worth stating explicitly rather than just citing the top-line
number: mean post-pre volatility change on **ordinary** weekdays is **negative** (−0.000254 — realized
volatility typically *decays* in the 16:00–17:30 ET window as the regular session's participation winds down),
while on NVIDIA earnings days it is roughly flat (−0.000038). **NVDA earnings days don't show the usual
post-close volatility decay** — the earnings-driven information arrival roughly offsets the ordinary winding-
down pattern, producing the same decisive relative (diff-in-diff) result as V/W/Z through a different absolute
mechanism than a simple "volatility spikes up" story.

**Decision, applied exactly per the frozen rule: SUPPORTED, DESCRIPTIVE ONLY** (RESEARCH_RULES.md 0.17 — no
Category A/B/C classification; no MNQ options data owned to monetize a volatility-only view).

## 3. Interpretation

This is a genuinely new mechanism family for this project, not a fourth repetition of the FOMC/NFP/CPI
generalization: single-constituent concentration risk within a market-cap-weighted growth index, a mechanism
that structurally could not exist for a commodity like gold. It confirms, with real ground-truth data and a
decisive result, the specifically-cited practitioner claim this candidate was sourced from — NVIDIA's own
earnings have become a genuine, statistically detectable driver of MNQ-wide volatility, not merely a claim
about NVDA's own stock. The finding's specific shape (a normally-decaying volatility pattern getting
"propped up" rather than an outright spike) is itself a useful, honestly-reported nuance — the after-hours
timing of the release (unlike FOMC/NFP/CPI's intraday timing) means the relevant window straddles the
regular session's own natural volatility decline, and the effect shows up as resistance to that decline rather
than a dramatic spike within a single clean window.

## 4. Disposition

**Closed as supported, descriptive only (RESEARCH_RULES.md 0.17, not classified A/B/C)** — same category as
Hypotheses V, W, and Z. Not eligible for deployment without MNQ options data this project does not own. Given
the now-scarce remaining MNQ budget (4 trials left), extending this specific construction to other mega-cap
constituents (Apple, Microsoft, Amazon, Meta, Google, Tesla) is flagged as a legitimate future candidate but
not pursued immediately — each would need its own justification weighed against other uses of the remaining
budget, not tested reflexively as "one more constituent."

## 5. Variant budget

Trial logged: `hypothesis_id="H_AA_nvda_earnings_vol_regime"`, raw trial_id 54, phase 5. Genuine MNQ trial
count now **51 of the raised 55-trial budget — 4 remaining.**
