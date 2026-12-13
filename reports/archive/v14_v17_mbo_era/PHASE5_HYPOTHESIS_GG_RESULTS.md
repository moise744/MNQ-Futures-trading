# Phase 5 — Hypothesis GG Results: Mega-Cap Earnings-Reaction Index Continuation — NOT SUPPORTED, BORDERLINE

## ⚠ UPDATE: this result did NOT replicate under a 5-constituent extension — read before citing

Per the owner's own direction, this candidate was extended to 3 more mega-cap constituents (GOOGL, AMZN, META)
in `PHASE5_HYPOTHESIS_HH_RESULTS.md`. **The extension dissolved this result entirely** — mean +166.36pt/p=0.0752
here became mean −5.53pt/p=0.9412 there. The most likely explanation: this result was disproportionately driven
by MSFT (14 of 21 events) and reflects MSFT-specific noise in this window, not a genuine, generalizable
mechanism. **This document's own "flagged prominently as the strongest near-miss... a legitimate candidate for
follow-up" characterization (§4 below) is retracted by that later result — read `PHASE5_HYPOTHESIS_HH_RESULTS.md`
for the full, corrected picture before treating anything below as still-standing.**

**Result: NOT SUPPORTED, the closest near-miss this session's continuation has produced.** Executed exactly as
pre-registered in `reports/PHASE5_HYPOTHESIS_GG_PREREGISTRATION.md` — no definition, threshold, or window was
changed after seeing output. Full console output and script:
`scripts/phase5_hypothesis_gg_megacap_earnings_continuation.py`.

## 1. What was tested

32 AAPL/MSFT earnings events (16 each, all confirmed after-market-close via SEC EDGAR's own filing timestamps),
reduced to 21 non-overlapping events after applying the pre-registered minimum-gap filter (11 dropped — AAPL
and MSFT frequently report within the same week each quarter, so their 5-day forward windows often overlap;
MSFT survives the chronological-first-event filter more often, 14 of 21 events, since it typically reports a
few days before AAPL in the same earnings season — a real, disclosed feature of the pooled sample, not a
cherry-pick). Primary test: does `sign(reaction-session return) × MNQ 5-day-forward return` average
significantly positive (continuation)?

## 2. Result

**Not significant under the frozen α=0.05 rule, but materially closer than every other candidate tested this
continuation.** n=21, mean **+166.36 pts**, p=**0.0752**, 95% CI **[−20.75, +338.47]** — the CI barely crosses
zero, unlike CC/DD/EE's much wider, more comfortably-zero-including intervals. Positive in a large majority of
individual events (16 of 21).

**Decision, applied exactly per the frozen rule: NOT SUPPORTED** (p=0.0752 ≥ 0.05).

## 3. Interpretation

**Established fact**: this is the strongest, closest-to-significant directional result this continuation has
produced (CC p=0.51, DD p=0.20, EE p=0.12, FF p=0.86, GG p=0.075) — a genuine near-miss, not another
comfortably-null result. The point estimate (+166pt) is also the largest of the continuation's four
directional candidates, well above the 2.0pt materiality floor.

**What this does and does not mean, stated at the confidence level RESEARCH_RULES.md §6 requires**: this does **not**
mean the mechanism is confirmed — p=0.0752 is, under this project's own pre-registered, unmodified decision
rule, a clean miss, and treating a near-miss as if it were a pass would be exactly the kind of standard-lowering
this project's own discipline exists to prevent. It also should **not** be dismissed as indistinguishable from
CC/DD/EE's much weaker results — the evidentiary gap between p=0.075 and p=0.51 is real and worth naming
honestly rather than flattening every non-significant result into one undifferentiated bucket. **The honest,
precise characterization**: directionally strong, borderline, right at this project's own evidentiary edge —
the same category this project has previously used for Hypothesis T (lunch-effect continuation, p=0.0504) and,
after correction, H_S itself (p=0.0560) — not a confirmed edge, not a comfortable null, a genuine borderline
case reported plainly.

**A real, honest limitation worth naming**: n=21 is a modest sample even by this continuation's own standards,
and the non-overlap filter's mechanical preference for MSFT (14 of 21 events) means this result leans more
heavily on one company's own earnings-reaction pattern than the pre-registration's "pooled across two
constituents" framing might suggest at first glance — disclosed here explicitly rather than left for a reader
to notice on their own.

## 4. Disposition

**Closed as NOT SUPPORTED under its own frozen rule (RESEARCH_RULES.md 0.17 Category A at this sample size)** — per
RESEARCH_RULES.md 0.22, this stays closed by default; reopening would require one of the six named reasons (e.g., a
genuinely larger sample from additional mega-cap constituents, independently pre-registered as its own
variant, not a post-hoc relaxation of this exact test). Flagged prominently, not buried, as the single most
promising near-miss this continuation has produced — a legitimate candidate for a follow-up variant (e.g.,
adding 1-2 more mega-cap names with their own SEC-EDGAR-sourced earnings dates, to genuinely increase n rather
than revisit this exact 21-event sample) if the owner wants to pursue it further, exactly the kind of
information RESEARCH_RULES.md 0.21's deprioritization-not-impossibility principle exists to preserve rather than
discard.

## 5. Variant budget

Trial logged: `hypothesis_id="H_GG_megacap_earnings_index_continuation"`, trial_id 61, phase 5. Genuine MNQ
trial count now **58 of 75, 17 remaining.**
