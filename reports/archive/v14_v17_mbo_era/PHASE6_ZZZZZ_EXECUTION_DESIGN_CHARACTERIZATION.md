# Phase 6 — H_ZZZZZ Execution-Design Characterization (Magnitude Filter + Event-Day Proximity)

**Status:** Budget-free characterization (RESEARCH_RULES.md 0.14/0.20). NOT a new hypothesis test. NOT logged
against the MNQ variant budget (155/155 used, 0 remaining, unaffected). Does not modify H_ZZZZZ's own
frozen pre-registration. No threshold is being proposed as final — this document exists to make the
*next* formal trial well-motivated instead of guessed.

**Scope, directly per the owner's own instruction:** characterize (1) the magnitude-filtered top
tercile's own execution requirements (entry/stop/target/time-limit inputs) and (2) the event-day-
proximity angle, to determine whether either filter makes ZZZZZ's directional effect more reliable
and more useful for a genuine intraday MNQ scalp/execution strategy.

## A disclosed correction, made before trusting any number in this document

The first draft of both scripts in this round (`characterize_directional_candidates_part5_...py`,
`_part6_event_proximity.py`) accidentally ran their analysis on the **full** 1,269-day merged panel
(both low- *and* high-relative-volume days), not on H_ZZZZZ's own actual qualifying subset — the
low-volume-filtered ~618 days the hypothesis itself fires on. This inflated the apparent "worst-days-
cluster-near-events" pattern in the first (wrong) run of Part 6. Caught by noticing the sample size
(n=1269) didn't match Part 4's own already-established n=618/n=205-tercile figures, and fixed by
reproducing Part 4's exact convention (freeze the volume-ratio threshold from the dev block only,
filter the full sample to `volume_ratio < threshold`, *then* proceed). The corrected re-runs below
reproduce Part 4's own n=618/n≈205-per-tercile figures almost exactly (n=618, top tercile n=207 vs.
Part 4's n=205 — the small residual difference is an immaterial `qcut`-vs-manual-threshold boundary
convention, not a bug). Everything below is from the corrected runs only.

## 1. Event-day proximity — corrected result: NOT a well-motivated filter for ZZZZZ

| Bucket | n | mean | win% |
|---|---|---|---|
| ON the event day itself | 60 | +7.02pt | 61.7% |
| 1 day from an event | 107 | +22.40pt | 55.1% |
| 2-3 days from an event | 150 | +2.77pt | 50.0% |
| 4-7 days from an event | 183 | +20.23pt | 56.8% |
| 8+ days (far) | 118 | +20.82pt | 59.3% |

Simple near(≤1d)/far(≥2d) split: **near = +16.87pt (57.5% win) vs. far = +14.58pt (55.2% win)** — near
is *slightly better*, the opposite of the uncorrected run's apparent pattern. Worst-20-days
concentration near an event: 35% vs. a 27.0% base rate — modestly elevated, not a clean signal.

**Conclusion: a blanket FOMC/CPI/NFP exclusion filter is not supported by ZZZZZ's own qualifying
subset once correctly computed.** The one genuinely weak bucket ("2-3 days from an event," a
near-coinflip 50.0% win rate) is an odd middle dip, not part of a monotonic near-bad/far-good story,
and is not itself evidence for an exclusion rule. **This angle is not pursued further as a standalone
filter for ZZZZZ.** (H_XXXXX's own numbers are unaffected by the bug — see §3.)

## 2. Magnitude-tercile execution characterization — the core finding

Top-magnitude tercile (n=207, `|total_early_move| ≥ 47.50pt`, frozen from the full-sample
distribution): mean final aligned outcome **+33.26pt**, matching Part 4's already-reported +34.63pt.
Bottom tercile (n=203): essentially flat/negative throughout the session (no edge, confirmed again).

**Time structure (top tercile):** front-loads somewhat faster in *relative* terms than the full ZZZZZ
sample but is still a session-length phenomenon, not a scalp-length one — roughly 54% of the final
move is captured by +90 min (11:30am), ~70-73% by +150-180 min (12:30-1:00pm), the rest accrues into
the close.

**Max Adverse Excursion (MAE) — the decisive, sobering finding:**

| | Top tercile (n=207) | Full ZZZZZ (n=618) |
|---|---|---|
| Mean MAE | −81.13pt | −80.01pt |
| Median MAE | **−54.00pt** | **−55.62pt** |
| 25th pct MAE | −128.88pt | −121.88pt |
| Mean final outcome | +33.26pt | +15.20pt |

**The magnitude filter roughly doubles the edge's own size (+15.20 → +33.26pt) but does NOT reduce
its own intraday drawdown risk at all — the MAE profile is essentially identical in both
populations.** A hypothetical fixed stop shows exactly why a tight scalp-style stop cannot work here:

| Stop | Top tercile: % stopped out | Survivors' own mean final |
|---|---|---|
| 10pt | 79.2% | +124.57pt (n=43) |
| 25pt | 68.1% | +124.47pt (n=66) |
| 50pt | 51.7% | +109.08pt (n=100) |
| 75pt | 38.2% | +97.10pt (n=128) |
| 100pt | 30.4% | +85.12pt (n=144) |

A 10-25pt stop — the range a genuine intraday MNQ scalp would normally use — would be triggered on
roughly **70-80% of the qualifying top-tercile days**, well before the eventual favorable resolution.
The survivorship pattern (tighter stop → higher survivors'-own mean) is the expected artifact of
selecting only the cleanest, least-noisy trending days — it is not evidence a tight stop is viable,
it is evidence of exactly the opposite: most of the edge's own +33.26pt average is earned specifically
*by* the trades that experience a large drawdown first and recover, which a tight stop would exit.

## 3. H_XXXXX cross-check (kept as the independent alternative, not discarded)

Unaffected by the bug (XXXXX uses no volume filter). Event-proximity looks *favorable* for XXXXX, the
opposite pattern from ZZZZZ: near an event = +30.26pt (55.1% win, n=98) vs. far = +12.20pt (52.0% win,
n=202); only 10% of its worst 20 days are event-adjacent vs. a 32.7% base rate. This is a genuinely
different mechanism response to the same predictor (event days are natural inflection points for a
multi-day-streak reversal; they are disruptive noise for a same-day continuation) — consistent with,
not contradicting, the earlier overlap finding that XXXXX is a genuinely independent signal from
UUUUU/YYYYY/ZZZZZ.

## 4. What this means for the next formal trial

Neither candidate filter solves ZZZZZ's core execution problem on its own:
- **Event-day exclusion**: not supported — dropped as a standalone filter.
- **Magnitude filter**: genuinely strengthens the edge's *size* but does nothing for its *volatility* —
  a tight stop is incompatible with capturing it; a genuinely wide stop (order of magnitude 75-100pt+,
  or better, a mechanism-derived ATR-scaled stop rather than a fixed point value picked by eyeballing
  this MAE table, which would itself be an overfit, backward-derived threshold) is what the data
  actually implies.

**This creates an honest, disclosed tension with RESEARCH_RULES.md §0.25's own scalping-execution mandate**
("the final deployed mechanism must be scalping-style: short holding periods... same-day, intraday").
ZZZZZ, even at its strongest (magnitude-filtered) construction, behaves as a session-length position,
not a short scalp — consistent with, and now quantitatively confirming, the comprehensive
characterization report's own §8 conclusion ("as currently characterized, ZZZZZ is NOT naturally
scalp-shaped"). §0.25 point 5 explicitly permits the edge/signal-entry layers to be sourced from any
timeframe with only the *execution* layer constrained to scalping speed — but this MAE profile shows
that constraint cannot be satisfied via a tight stop on this specific signal without destroying most
of the edge (0.1's own "never tighten a stop to fit a target," restated at the execution-design stage).

**Draft specification for the next formal trial (NOT yet pre-registered, NOT yet run, presented for
authorization):**

- **Signal**: H_ZZZZZ's own frozen predictor (`total_early_move`, low-relative-opening-volume
  filtered), restricted to the top tercile of `|total_early_move|`, with the tercile threshold frozen
  from **dev-block-only** data (matching this project's own established WWW/XXX/KKK precedent) and
  applied unchanged to validation.
- **Entry**: at 10:00 ET (the window start), in the signaled direction — identical to ZZZZZ's own
  construction.
- **Stop**: an ATR-scaled stop (e.g., a multiple of ATR(20) on the daily bar, following the WWW→XXX
  precedent of moving from an arbitrary tight stop to a mechanism-derived one) rather than a fixed
  point value chosen from this MAE table directly — the exact multiple would be decided and frozen
  before seeing any dev-block result, not fit to it.
- **Target / exit**: given the time-structure finding that the edge does not clearly plateau before
  the close, the most defensible default is no separate fixed profit target — hold to the RTH close
  (16:00 ET), same-day only, satisfying 0.23's closeout requirement even though it is a session-length
  hold rather than a fast scalp (an honest disclosure, not a deployment claim).
- **Decision rule**: the same two-gate (dev correctly-signed-and-significant, validation independently
  confirming) structure this project uses throughout, reusing ZZZZZ's own already-established
  2020-2023/2024 split.

## 5. What does not change

H_ZZZZZ's, H_UUUUU's, H_XXXXX's, and H_YYYYY's own frozen dispositions are unaffected (RESEARCH_RULES.md
0.7/0.20 — this is characterization and design prep, not a re-test). No threshold has been optimized
or fit to a result. No formal hypothesis has been tested. The MNQ variant budget remains at 155/155
used, 0 remaining — this document's own proposed design is not run until the owner authorizes raising
the ceiling with a specific number.
