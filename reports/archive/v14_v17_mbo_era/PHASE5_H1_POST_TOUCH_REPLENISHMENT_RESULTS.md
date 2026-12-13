# Phase 5 — H1-Refined: Post-Touch Replenishment Character of a Touched Thick Level — Results

Pre-registration: `reports/PHASE5_H1_POST_TOUCH_REPLENISHMENT_PREREGISTRATION.md`, written and committed
before any number below was computed. Tooling: `engine/features/thin_book_impact.py::ThinBookImpactClassifier`'s
new opt-in `post_touch_window_ns` extension (session 24), reusing the identical fill/cancel accounting logic
already validated in `engine.features.queue_promotion.QueuePromotionClassifier`. Run via
`scripts/test_h1_post_touch_replenishment.py`. Same four 2020 days, same `thin_threshold=5`,
`thick_threshold=15`, `trade_size_filter=1` as session 18's original H1 test; `post_touch_window_ns=2s`,
unchanged from every classification window used this cycle; first 300,000 events each (discovery/
falsification only, RESEARCH_RULES.md 0.20).

## Headline result

**The pre-registered prediction (pulled > held, i.e. post-touch cancellation predicts MORE continuation) is
REJECTED — cleanly, robustly, and in the exactly opposite direction, on the one reliable day.**

| Day | n_thick | held / pulled / ambiguous | Usable? |
|---|---|---|---|
| 2020-01-02 | 84 | 43 / 22 / 19 | **Yes — the only reliable day** |
| 2020-03-13 | 10 | 1 / 5 / 4 | Discounted (held n=1) |
| 2020-06-15 | 2 | 0 / 0 / 2 | Discounted (held, pulled both n=0) |
| 2020-03-20 | 5 | 0 / 4 / 1 | Discounted (held n=0) |

Per the pre-registration's own stated reliability floor (n≤2 discounted; here extended in the same spirit to
require both sub-cohorts to have n≥3 to be usable at all), **only 2020-01-02 produced a testable split.** The
other three days' thick populations were too small to begin with (session 18 already flagged this) and
splitting them further by post-touch behavior leaves at most one non-trivial sub-cohort — not a fair
comparison. This was anticipated and stated in advance (§5 of the pre-registration).

## 2020-01-02 results (the one usable day)

| Horizon | held (n=43) mean | pulled (n=22) mean | diff (pulled−held) | p | Direction |
|---|---|---|---|---|---|
| 100ms | +0.0552 | −0.3125 | −0.3677 | 0.0000 | **SIGNIFICANT, opposite of prediction** |
| 500ms | +0.0552 | −0.3125 | −0.3677 | 0.0000 | **SIGNIFICANT, opposite of prediction** |
| 1s | +0.0552 | −0.3125 | −0.3677 | 0.0000 | **SIGNIFICANT, opposite of prediction** |
| 5s | +0.0174 | −0.4375 | −0.4549 | 0.0000 | **SIGNIFICANT, opposite of prediction** |
| 30s | −0.1628 | −0.5682 | −0.4054 | 0.0280 | **SIGNIFICANT, opposite of prediction** |

**Every horizon agrees, and every one is statistically significant** — this is not an ambiguous or borderline
result. The pre-registered prediction was that a thick level getting *pulled* (net-cancelled) after being
touched would show *more continuation-favoring* (more positive) forward response than one that *holds*
(absorbs). **The data show the opposite, consistently and with a large effect size:** `held` touches sit
close to flat (mildly favorable to the aggressor at short horizons, drifting slightly negative by 30s — a
level that gets defended looks like a stalemate, price doesn't move much either way), while `pulled` touches
show a **large, robust, and *widening* reversion** against the aggressor's own trade direction (from −0.31 at
100ms to −0.57 at 30s).

## Interpretation

**H1-refined, as pre-registered, is REJECTED — the predicted sign is wrong.** But the disaggregation itself
was still informative, just not in the direction hypothesized: **splitting the thick cohort by post-touch
fill/cancel behavior does separate two very different forward-response regimes, cleanly and with a large
effect** — it is the *sign* of the prediction that was wrong, not the underlying premise that post-touch
replenishment character carries information the original session-18 static-depth test missed.

A plausible (not separately validated, exploratory-only) mechanistic reading, stated with the same honesty
discipline as session 18's own interpretation section: **a thick displayed level that gets pulled shortly
after being tapped, without having been meaningfully consumed by trading, looks like a level whose posted
size was never a genuine commitment** — consistent with Chapter 1's own "resting limit order as a free
option written to the market" theme and with the "spoofed/phantom depth (displayed depth ≠ real depth)"
confound Harris's own chapter explicitly flagged as an open question for this exact idea. If the size behind
a thick print gets withdrawn right after a trade touches it, the appearance of resistance was illusory, and
the very next thing that happens is the market reverting toward wherever it would have been without that
illusory wall — i.e., **the touch itself was noise relative to a level that was never really going to hold,
and cancellation is the tell that gets read (with a short lag) as a snap-back, not an acceleration.**
Conversely, a level that genuinely absorbs (held) behaves like real resistance: price mostly stalls rather
than continuing *or* reverting sharply. This is the opposite specific mechanism from what idea #1's own
"inventory-driven cancellation thins it further" text suggested (that cancellation would *amplify* the
move in the *same* direction as the touch), but it is fully consistent with this cycle's *other* two related
findings on the same theme (idea #11's finding that large absorbed volume can indicate an active metaorder
rather than defense, and idea #14/H22's general "pulled/reset → reversion is real" pattern *inverted here* —
worth noting §2 of `PHASE4_PROJECT_LEVEL_ASSESSMENT.md`'s self-correction discipline explicitly applies: this
result does NOT simply confirm idea #14/H22's sticky→reversion, pulled→continuation direction either — here
pulled produces MORE reversion, held produces closer-to-flat, which is a *third*, distinct pattern from
either of the two already-tested directions in this cycle, not a confirmation of an existing one).

## Reliability caveats

- **Single-day evidence.** Only 2020-01-02 is usable; the other three days are too small even after
  disaggregation. This is explicitly one day's worth of confirmation, not a cross-day replication — the same
  caution this cycle has applied consistently to single-day results (idea #15's "one strong day, three
  underpowered," idea #13's null result).
- `n_ambiguous=19` (23% of the thick cohort) is excluded from both buckets by design (matching
  `QueuePromotionClassifier`'s established ambiguous handling) — this is not a small fraction, and its
  forward response is unmeasured here (out of pre-registered scope, not overlooked).
- The `held` cohort's own point estimate crosses from mildly positive (+0.055) to mildly negative (−0.163)
  across horizons — itself close to a stalemate rather than a clean continuation signal, so "held" should be
  read as "did not move much, more resistant to reversion than pulled" rather than as its own tradable
  continuation edge.
- This remains a Group E structural/conditioning diagnostic (idea #1's own stated status), not a standalone
  signal — even if replicated, it would still need Phase 5 Steps 8-12 (passive realizability, live-
  observability, single-slot, window, evaluation-rule) before being anywhere near Phase 8. Given this
  cycle's cost-viability finding (H16/Q28, session 23: 0/40 combinations clear any illustrative cost level)
  and adverse-selection finding (idea #8, session 20), a thin, single-day, exploratory pattern like this one
  would face a very high bar to survive those tests even if it replicated.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- Not a validated mechanism — the pre-registered directional prediction failed; the opposite pattern
  reported above is exploratory and single-day, not itself pre-registered as the primary hypothesis, and
  would need its own fresh pre-registration and out-of-sample confirmation before being treated as a finding
  rather than an observation.
- No fill probability, queue position at entry, execution cost, or window constraint applied (RESEARCH_RULES.md
  0.16) — signal-level diagnostic only.
- Does not resolve idea #1's original reversed thin/thick puzzle in the way the pre-registration's own
  proposed mechanism suggested; it replaces one open question with a different, better-specified one.

## Classification

**H1-refined: REJECTED as pre-registered (wrong-signed prediction).** Reported alongside one genuine
secondary finding, held to the same "exploratory, single-day, not itself validated" standard applied
throughout this cycle: post-touch cancellation at a touched thick level is associated with large, robust,
*reversion* (not continuation) against the aggressor's own trade direction, on the one day with enough data
to test it. This is the cycle's **third** distinct sticky/pulled-type finding (after idea #11's rejection and
idea #14/H22's conditional support in the *other* direction), each pointing a different way — reinforcing
`PHASE4_PROJECT_LEVEL_ASSESSMENT.md` §2's explicit warning against assuming these superficially similar
setups share one underlying pattern. They do not.

## Variant-budget bookkeeping

**Trial 12 of 18.** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7 [H7a/H7b/H7c] = trial 3, idea #11 =
trial 4, idea #4 = trial 5, idea #13 = trial 6, idea #3 = trial 7, idea #15 = trial 8, idea #1 = trial 9,
idea #5/16 = trial 10, idea #10 = trial 11, **H1-refined (post-touch replenishment) = trial 12**.)
