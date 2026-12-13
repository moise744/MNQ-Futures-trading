# Phase 10 — H_FFFFFF Replay Validation — CRITICAL FINDING: the strategy's entire measured edge is an overnight-gap execution-realism artifact, not a genuine intraday continuation effect

**Status: this is a correction to an already-deployed strategy's own reported result, not a new hypothesis test.
Not logged against the (already exhausted) MNQ variant budget — budget-free Stage 2/Phase 10 diagnostic/
correction work on an already-validated mechanism (RESEARCH_RULES.md 0.14/0.20), matching the established precedent
for this project's own JJJ and XAU/USD H47 corrections.**

## 1. Why this exists

Following the owner's own request to fully close out H_FFFFFF's own verification work before spending any of
the remaining 10 MNQ variant-budget trials — and directly building on the same-day stop-integrity check
(§7a of `STRATEGY_DETAILS.md`) — this project's first-ever formal Replay Validation for H_FFFFFF was built,
matching the established methodology already used for Monday-RTH and H_S (both of which found real bugs). The
deployed Pine Script's own header (lines 84-123) qualitatively discloses that a touch on the day's very first
RTH bar "may be filled one minute late" and calls a same-bar entry-and-stop scenario "an extremely rare event"
— neither claim had ever been quantified against the real 1,198-trade population. This report does that
quantification, and finds something far more consequential than a timing nuance.

## 2. Method

`scripts/ffffff_replay_validation.py`. Reuses the already-verified signal population, ATR series, and window-
building machinery from `scripts/characterize_decision_common.py` unchanged for the "documented" (Python
research) convention. Independently implements a second, "pine_emulated" convention reproducing Pine's own
genuine order-fill semantics:

- A resting order submitted fresh on a given bar cannot fill until the *following* bar at the earliest.
- Since the entry order is resubmitted every eligible RTH bar (keeping one pending order alive, not creating a
  fresh one each time), a touch on any bar *after* the day's first RTH bar behaves identically to the
  documented convention — the order was already resting before that bar began.
- A touch on the day's very *first* RTH bar (09:30) is different: the order only becomes pending during that
  bar's own script execution, so the earliest possible fill is the *second* RTH bar (09:31) — at that bar's
  own open if the market has already gapped through the level by then, or at the exact level if it is crossed
  intrabar on a later bar.
- The protective stop is submitted reactively on the entry-fill bar and is subject to the identical one-bar
  delay before it can act.
- The time exit fires exactly `HOLD_MINUTES` bars after the (possibly shifted) entry-fill bar, at that bar's
  own close.

Verified via 4 synthetic boundary-case tests before touching real data: (A) an ordinary touch (not on bar 0,
no same-bar stop) — documented and pine-emulated must match exactly; (B) a touch on bar 0 — pine-emulated must
fill one bar late; (C) a genuine same-bar entry-and-stop (mirroring the real 2024-09-18 FOMC-day case found
during the §7a stop-integrity check) — documented stops out immediately, pine-emulated does not, since its own
stop cannot act until the following bar; (D) an overnight gap-through on bar 0 — pine-emulated fills at the
following bar's own open, not the exact level. All four passed on the first run.

## 3. Result — the deployed script's own honest execution collapses the mean edge from +30.52pt to +0.43pt/trade

| Convention | n | Mean/trade | Total | Exit reasons |
|---|---|---|---|---|
| Documented (Python research, already published) | 1,198 | +30.5229pt | +36,566.38pt | time 1,195 / stop 3 |
| **Pine-emulated (this replay, genuine order-fill timing)** | 1,196 (2 unresolvable at window edge) | **+0.4273pt** | **+511.04pt** | time 1,181 / stop 15 |

Mean per-trade delta: **−30.28pt** (**−$60.57/contract**). 561 of 1,196 trades (46.9%) have their outcome
changed at all by Pine's own real semantics — a dramatically larger fraction than the Pine Script's own header
comment ("extremely rare event") anticipated for the same-bar-stop nuance specifically (only 1 of 1,198 trades
actually shows that exact scenario in the real data — the 2024-09-18 FOMC-day trade already found during §7a —
so nuance #2's own rarity claim is correct on its own narrow terms). **The dominant driver is nuance #1, not
nuance #2**, and it is far more consequential than "rare": **562 of 1,198 touches (46.9%) occur on the day's
very first RTH bar.**

## 4. Root cause, traced to source: 87% of first-bar touches are overnight gaps, not intraday events

Investigated directly why so many touches land on bar 0. `scripts/prior_day_high_low_reversion_evidence_
gathering.py::find_first_touches` searches **only within the already RTH-filtered dataset**
(`np.argmax(highs >= prior_high)`) — it has no visibility into the overnight/Globex session at all, because
`build_rth_bars` discards every non-RTH bar before the touch-detection logic ever runs. This means: if MNQ's
price already crossed yesterday's own RTH high or low at any point during the overnight session — a common
occurrence for an index-futures instrument with substantial Globex activity — the "touch" is recorded at bar 0
(09:30) purely because that is the first bar the detector can see, even though the actual crossing happened
hours earlier.

Verified directly on the dev block (n=1,009 touches): of the 477 touches recorded on bar 0, **414 (86.8%) have
the 09:30 bar's own OPEN already beyond the level** — a genuine overnight gap, not a first-minute intraday
move. Only 63 (13.2%) are genuine "crossed within the first RTH minute" events.

Splitting the full 1,198-trade population by this classification, using the exact same documented-convention
outcome already published:

| Population | n | % of total | Mean/trade | p | Win rate | Total P&L | % of total P&L |
|---|---|---|---|---|---|---|---|
| Overnight gap (bar-0 open already beyond level) | 489 | 40.8% | **+72.33pt** | **0.0000** | 79.6% | +35,369.25pt | **96.7%** |
| Genuine first-minute touch (bar 0, no gap) | 73 | 6.1% | −0.54pt | 0.90 | 47.9% | −39.68pt | −0.1% |
| Later intraday touch (touch_bar ≥ 1) | 636 | 53.1% | +1.94pt | 0.15 | 53.9% | +1,236.81pt | 3.4% |
| **Excluding overnight gaps entirely (the population the deployed Pine Script actually trades)** | **709** | **59.2%** | **+1.69pt** | **0.19** | 53.3% | +1,197.13pt | 3.3% |

**The overnight-gap subset — 40.8% of trades — accounts for 96.7% of the strategy's entire reported profit.**
Once that subset is removed, the remaining population (the ONLY population the deployed Pine Script can
actually trade, since it deliberately never pre-arms orders overnight) shows **no statistically significant
edge at all** (mean +1.69pt, p=0.19), and this holds in both sub-blocks individually (dev n=582, mean=+1.00pt,
p=0.48; validation n=127, mean=+4.86pt, p=0.13 — directionally positive in validation, but nowhere close to
significant on this much smaller sample).

**Internal-consistency check**: the weighted average of the three subset means (489×72.33 + 73×(−0.54) +
636×1.94)/1,198 = +30.52pt, exactly matching the already-published aggregate — confirming this decomposition
correctly accounts for the entire population, not a partial or cherry-picked slice.

**This is the same underlying failure mode already disclosed for H_HHHHHH/H_IIIIII in §5 of `STRATEGY_
DETAILS.md`** — an entry price the reported P&L assumes is achievable, that is not actually achievable in real
time — but hiding inside the specific candidate (FFFFFF) that was chosen *because* it was believed to be free
of exactly this problem ("This script's own signal... requires NO such confirmation delay — a resting stop
order at the level fires the instant price crosses it"). That statement is true for the ~59% of trades that
are genuine intraday touches; it does not hold for the 41% that are overnight gaps, where a resting order —
which the Pine Script correctly never arms overnight, by explicit design — could not have filled anywhere near
the theoretical level.

**Why CPCV/leave-one-month-out robustness (100%, `PHASE10_HYPOTHESIS_FFFFFF_CPCV_ROBUSTNESS.md`) did not catch
this**: those checks test for *temporal* concentration — whether the result depends on one unusual month or
sub-sample. Overnight gaps occur in every month of the sample roughly proportionally, not concentrated in any
one period, so a systematic execution-realism flaw uniformly present throughout the whole population is
exactly the kind of issue combinatorial/leave-one-out robustness checks are not designed to detect. 100%
temporal robustness and this finding are not in tension — they are answering different questions.

## 5. What this means for H_FFFFFF's own status

**H_FFFFFF, as specified and as it would actually be traded by the deployed Pine Script, does not have a
demonstrated statistically significant edge.** The published Gate 1/2/3 results (`PHASE5_HYPOTHESIS_FFFFFF_
RESULTS.md`, SUPPORTED) remain an accurate description of the *idealized, theoretical-touch-price* construction
exactly as it was pre-registered and tested — that test is not reopened or invalidated on its own frozen terms
(RESEARCH_RULES.md 0.7/0.20). What changes is the claim that this construction describes a **realistically executable**
strategy: it does not, for the same reason H_HHHHHH/H_IIIIII were already found not to.

**H_FFFFFF is downgraded from "research-validated, ready for paper/live trading" to "NOT VIABLE AS SPECIFIED
— withdrawn from active deployment consideration"**, matching this project's own established precedent for
JJJ (MNQ) and H47 (XAU/USD), both corrected the same way after a different class of execution-realism bug was
found. The Pine Script and STRATEGY_DETAILS.md are kept, not deleted, now carrying prominent corrections (per
this project's own standing disclosure convention) rather than being silently removed.

## 6. A genuine, well-motivated, NOT-yet-tested candidate this finding surfaces

The overnight-gap subset's own result (n=489, mean=+72.33pt, p=0.0000, 79.6% win rate) is the strongest,
cleanest signal found anywhere in this entire candidate family — and it corresponds to a well-documented,
mechanistically distinct, and separately plausible phenomenon: **opening-gap continuation** (MNQ continuing,
not reverting, after gapping beyond yesterday's own RTH high/low). This is **not the same claim H_FFFFFF makes**
(a first intraday test of yesterday's level) and would require a **genuinely fresh, separately pre-registered
hypothesis** using a realistically achievable entry (the actual 09:30 RTH open price, or the first tradeable
post-gap fill, not the theoretical level price) — not a re-labeling of this already-closed result, per RESEARCH_RULES.md
0.7's discipline against re-specifying a hypothesis after seeing its own result. Named here as a legitimate,
distinct, high-priority future candidate; not tested in this same report.

## 7. What does not change

Every validation standard (0.5, 0.7, 0.8, 0.19, 0.20, 0.22) is unaffected in substance. H_FFFFFF's own frozen
Phase 5 pre-registration and result are not reopened or altered — they remain an accurate record of what was
tested and found, on the idealized construction as specified. DDDDDD and EEEEEE (the 30-minute-hold siblings
sharing the identical underlying signal, confirmed to show the same ~+31pt/+30.7pt mean, i.e. the same
overnight-gap dependency) are not independently re-examined in full here, but are understood to carry the
identical issue by construction — noted for completeness, not separately corrected in this report. Not logged
against the MNQ variant budget (165/175 used, 10 remaining, unaffected) — this is correction/disclosure work
on an already-closed result, not a new trial.
