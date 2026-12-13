# D2N — Is an Intraday Stop Even Needed? (Descriptive Check)

**Status: descriptive finding, not a formal test — a fixed-point intraday stop would have hurt D2N's own net outcome at every level checked, reusing the already-collected MAE/MFE data, no new pull.** This is not a stop-design exercise (no parameter search, nothing adopted) — it answers a narrower, prior question: given D2N currently trades with no intraday stop at all (a single fixed-session hold, entry ~10:00 ET, exit at that same session's own RTH close), is that an obvious gap worth filling, or does the data already on hand suggest a naive stop would not have helped?

Data: `reports/_mbo_cache/d2n_mae_mfe.csv` (the same 36-trade MAE/MFE dataset from `reports/MBO_D2N_MAE_MFE_EVIDENCE_GATHERING.md`). No new MBO extraction — a reuse, computed directly from already-collected per-minute high/low excursion data.

## 1. The question

D2N's own MFE/MAE ratio (1.317 pooled, already reported) is favorable — winners tend to run further than losers dip. That alone doesn't answer whether a stop would help: a favorable *ratio* is consistent with either (a) a stop cutting losses on doomed trades before they got worse, or (b) a stop locking in losses on trades that were about to recover, exactly the failure mode already documented for `MNQ_CAA1` and `MNQ_SMBR1`'s own tested stop designs in this project's history. The only way to tell which applies to D2N is to look at what actually happened to the specific trades with a large adverse excursion.

## 2. What the largest-MAE trades actually did

Of the 36 trades, 6 experienced an adverse excursion (MAE) greater than 250 points — a large move relative to the pooled mean MAE of ~125pt (std ~99pt):

| entry_date | period | MAE (pt) | MFE (pt) | actual close-of-session outcome (pt) |
|---|---|---|---|---|
| 2020-02-25 | 2020 | 318.25 | 19.50 | −289.00 |
| 2020-09-18 | 2020 | 316.25 | 47.75 | −141.00 |
| 2026-03-20 | 2026 | 314.75 | 73.50 | −171.25 |
| 2026-03-23 | 2026 | 295.00 | 90.00 | −201.25 |
| 2026-01-30 | 2026 | 258.25 | 107.25 | −152.00 |
| 2020-03-10 | 2020 | 256.75 | 179.25 | **+177.50** |

**5 of these 6 trades finished the session as a loser** (only 2020-03-10 recovered all the way from a 256.75pt drawdown to close at +177.50pt) — a large adverse excursion is, descriptively, usually a leading indicator of an eventual loss for D2N, not a temporary dip that typically resolves. That alone would suggest a stop *could* help. But it does not, on its own, establish that a *specific stop level* would have improved the outcome — a stop only helps if it cuts the loss *before* it gets as bad as the trade's own actual close, and it only hurts on the trades (like 2020-03-10) that recover past whatever level the stop sits at.

## 3. What a stop would actually have done, level by level

For each candidate fixed-point stop level, every trade whose own MAE exceeded that level is assumed stopped out at exactly `−level` points; every other trade is left exactly as it actually closed. The comparison is `(outcome with the stop) − (actual outcome)` per triggered trade, summed:

| stop (pt) | trades triggered | % of all 36 | net effect of adding the stop |
|---:|---:|---:|---:|
| 100 | 18 | 50.0% | **−1,336.75pt** |
| 150 | 12 | 33.3% | **−847.25pt** |
| 200 | 9 | 25.0% | **−680.50pt** |
| 250 | 6 | 16.7% | **−723.00pt** |
| 300 | 3 | 8.3% | **−298.75pt** |

Every single level tested — from an aggressive 100pt stop (triggering on half the trades) to a conservative 300pt stop (triggering on less than 1 in 10) — makes D2N's own total outcome **worse**, not better. The 200pt-stop breakdown illustrates why: of the 9 trades it would have triggered on, it helps in exactly 1 case (2020-02-25, saving ~89pt on a trade that finished −289) and hurts in the rest — most dramatically 2020-03-10, where locking in a −200pt loss on a trade that was headed to +177.50pt at the close costs 377.5pt on that trade alone, more than wiping out every benefit the stop produced anywhere else.

D2N's own baseline (no stop) total across these 36 trades is +2,477.50pt (mean +68.82pt/trade). No stop level tested comes close to improving on that.

## 4. Interpretation

This is the **opposite of what section 2 alone would have suggested** — a large MAE is a real, descriptive warning sign for an eventual loss, but that does not translate into a level at which cutting the trade short actually helps, because the handful of trades that recover from a large drawdown (like 2020-03-10) recover by *enough* to swing the net outcome further than the trades a stop successfully protects. This is exactly the same shape already documented for `MNQ_CAA1` (v22.15–22.16) and `MNQ_SMBR1` (Stage 2 work) — this project's own repeated finding that a favorable-MFE/MAE-shaped candidate's own worst trades are disproportionately the ones that would otherwise have recovered, so a naive fixed-point stop removes more value than it protects. D2N follows the established pattern, not the exception.

**This is a descriptive check, not a stop-design search.** No level was chosen or recommended; every level from 100–300pt was reported, and every one is negative. Consistent with Part I §12's own anti-post-hoc-rescue discipline, this does not become a hunt for a level that *would* help — none of the reasonable levels tested does, and that negative finding is itself the useful result: D2N's current no-stop, single-session design is not an obvious gap. If a stop is wanted for tail-risk control specifically (bounding the worst single-trade loss, a different objective from maximizing expectancy — the same distinction already drawn for `MNQ_CAA1`'s own catastrophic-stop design, v22.33), that is a separate, deliberate design question this check does not answer either way.

## 5. Limitations, disclosed

- n=36 total, and only 6 trades exceed the 250pt MAE threshold — any conclusion here rests on a genuinely small sample; the *direction* is consistent across every level tested (a form of robustness), but the exact magnitude of "how much worse" at each level should not be treated as precise.
- Only a fixed-point stop was tested (the simplest, most directly comparable design to what MNQ_CAA1/MNQ_SMBR1 already tried). A volatility-scaled or catastrophic-only stop (the kind that eventually helped `MNQ_CAA1`, v22.33) was not tested here — that would be a genuine Stage-2 design exercise, out of scope for what was asked (a "simple descriptive check").
- The MAE data itself is per-minute, not tick-level — a stop could in principle trigger and recover within the same minute in a way this granularity would not distinguish; not expected to change the sign of the result given the size of the effects, but disclosed for completeness.

## 6. Classification

**Descriptive, not a hypothesis test.** Does not change D2N's own classification (PROMISING/EXPLORATORY). Answers the specific question asked: D2N's current no-stop design is not an obvious deficiency — a naive fixed-point stop would have hurt, not helped, at every level checked.
