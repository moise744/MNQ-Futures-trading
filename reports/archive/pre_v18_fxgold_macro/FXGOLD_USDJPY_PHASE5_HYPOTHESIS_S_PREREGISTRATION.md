# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis S Pre-Registration: FOMC Decision-vs-Minutes Magnitude Comparison

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 19 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the first central-bank-communication-TYPE hypothesis in this track

Kathy Lien seed #100 (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` line 3656): **"relative information
content of FOMC minutes vs. concurrent Fed speeches"** — minutes reflect the prior meeting's already-stale
reasoning while speeches reflect real-time current thinking, implying systematically lower realized volatility
around a minutes release than around a comparable concentration of Fed speeches. **This track owns no
Fed-speech-date dataset**, making the seed's own full speech-comparison construction currently untestable
without new data acquisition (RESEARCH_RULES.md 0.18). **This hypothesis tests the directly available, closely related
half of the same underlying claim instead**: FOMC minutes carry *less* new information than the original
policy *decision* itself (both are Fed communications about the identical meeting, at different points in
time) — predicting a **smaller** price reaction on the minutes-release day than on the original decision day.
This is a genuinely new predictor/event-comparison TYPE for this track (communication content/staleness, not
meeting tier as in Hypotheses I/J or a scheduled-release-type comparison as in Hypotheses O/P), reusing the
identical magnitude-comparison statistical design already validated by Hypotheses I/O/P.

**Data construction, disclosed explicitly (RESEARCH_RULES.md 0.18)**: this track owns no scraped, per-date-verified
FOMC minutes release-date corpus. Minutes-release dates are **computed**, not independently scraped for every
date, from the already-owned, already-verified `fomc_meeting_dates.csv` corpus via the Federal Reserve's own
stated, longstanding institutional policy: minutes are released at 2:00 p.m. ET on the Wednesday **exactly
three weeks (21 days)** after the policy decision — confirmed accurate for a modern spot-checked example this
session (the January 31, 2024 meeting's own minutes page states "Last Update: February 21, 2024," exactly 21
days later). **This 3-week-fixed schedule is the Fed's own modern-era policy (in effect since 2011)** — prior
to 2011, the release schedule was materially different (typically released after the *following* meeting, not
on a fixed 3-week timer). **This hypothesis is therefore restricted to 2011-01-01 onward**, a disclosed,
data-availability-driven departure from this track's own standard 2008-2021 development block (matching the
precedent already set by Hypothesis G's own CFTC-driven 2011 start).

**Mechanism**: minutes reveal detailed *deliberation* behind an already-known decision (the market already
knows the rate outcome from the original statement day); the decision day itself carries the actual,
previously-unknown policy outcome — genuinely new information. The minutes release is expected to carry
comparatively little incremental surprise.

**Named participant**: not a specific counterparty — a magnitude/information-content claim, matching
Hypotheses I/O/P's own explicit non-directional framing.

**Sign, stated in advance**: **positive** — mean |2-day price reaction| on the original FOMC decision day minus
mean |2-day price reaction| on the corresponding minutes-release day is greater than zero (decision day reacts
more than minutes day).

## 2. Construction — frozen, reuses the identical |2-day reaction| formula from Hypotheses I/O/P

**Group A = FOMC decision days** (from `fomc_meeting_dates.csv`, restricted to 2011-01-01 onward):
`|ln(close[d+2]) − ln(open[d])|`. **Group B = the corresponding minutes-release days** (`d + 21 days` for each
decision date `d` in Group A — a paired, not independently-sampled, construction, since each minutes date
corresponds to exactly one decision date): identical |2-day reaction| formula computed on the minutes-release
date itself.

**Statistical tool**: `block_bootstrap_difference` (mean Group A − mean Group B), `block_size=5` (consistent
with this track's own established default; despite the natural pairing, a group-difference test is used rather
than a paired test to remain consistent with this track's own established magnitude-comparison methodology
from Hypotheses I/O/P, all of which use `block_bootstrap_difference`).

## 3. Sample period and split — a disclosed departure, restricted to the Fed's own modern 3-week-release era

Development block: **2011-01-01 to 2021-12-31** (not 2008-2021, per the disclosed pre-2011 schedule
incompatibility in §1). Validation block: 2022-01-01 to 2024-12-31 (unchanged). Holdout: 2025-present,
reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference`, α=0.05, one-tailed positive (decision-day mean >
minutes-day mean). Gate 2 (validation block): same construction, run and reported regardless of Gate 1's
outcome for transparency, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — a magnitude/volatility-impact finding only, NOT
  a directional trading signal, matching Hypotheses I/O/P's own explicit disclosure standard).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_S_fomc_decision_vs_minutes_magnitude"`, phase 5, trial 19 of the declared 40.
Logged via `engine/fxgold_usdjpy_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2), a magnitude/volatility-impact comparison, NOT a directional trading signal. Not the full
seed #100 claim (minutes vs. Fed speeches) — this project owns no Fed-speech-date dataset; that fuller
comparison remains a distinct, currently-blocked future candidate (RESEARCH_RULES.md 0.18), not attempted here. The
minutes-release dates used here are a **computed approximation** (spot-checked once, not individually verified
across the full 2011-2024 history) — if this hypothesis is later revisited, individually verifying each
computed date against the Fed's own published minutes pages would be a legitimate strengthening step.
