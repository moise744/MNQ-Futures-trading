# Evidence-Gathering: Entering AT the Breakout-Confirmation Moment (Not the Day Open) — A Fourth, Decisive Reason TTTTTT's Edge Resists a Confirmation-Based Scalp

**Not a pre-registered hypothesis test — Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20), budget-free,
dev block only.** Direct follow-up to `TTTTTT_CONFIRMATION_ENTRY_EVIDENCE_GATHERING.md`, which found the
"confirmed" subset's own same-day (open-to-close) return is strong and significant (mean +53.59pt, p=0.0000,
n=332, win rate 71.7%). This checks the natural next question: is that edge still there if the trade is
actually entered **at the breakout-confirmation moment itself** — the only entry point a genuine
confirmation-based design could use — rather than at the day's open (which requires knowing in advance that
the day will confirm, which a real confirmation filter cannot do)?

## Construction

Reuses TTTTTT's own exact frozen "go-day" definition (252-day trailing causal median threshold, mapped to the
next MNQ trading day — RESEARCH_RULES.md 0.11) and the same 15-minute opening-range/breakout-confirmation logic
already used in the prior check. For each qualifying day, entry price is now the **open of the bar immediately
after the confirmation bar**, not the day's own open; MAE/MFE and the trade return are measured from that
entry price to the RTH close.

## Result

n=331 confirmed-breakout trades (dev block, 2020-2023).

**Unstopped baseline**: mean **+7.37pt**, p=0.3153, win rate 59.2% — a materially weaker, non-significant
result compared to the +53.59pt figure measured from the day's open.

**Stops derived from this population's own measured MAE (5th/10th/25th percentile)**: none help — mean stays
in the +9pt range regardless of stop width (265pt/217pt/136pt), and significance does not improve (p=0.17–0.20
throughout). Tightening the stop trims a little variance but there is no underlying edge of a size worth
protecting.

## Interpretation — the edge is front-loaded, before any observable confirmation fires

The gap between the two measurements (+53.59pt open-to-close vs. +7.37pt confirmation-to-close) is not a
discrepancy — it is the finding. **Most of the "confirmed" subset's own real edge is captured simply by being
long from the day's open, before the opening range even finishes forming, let alone before price breaks out of
it.** By the time an intraday confirmation criterion can fire, the edge has already largely played out; what
remains afterward is statistical noise. A confirmation-based entry does not merely fail to help here — it
structurally *cannot* help, because confirmation is definitionally too late.

## Conclusion — the fourth independent, mechanistically distinct reason TTTTTT resists a scalp-with-stop design

| # | Design tried | Result | Why it fails |
|---|---|---|---|
| 1 | Full-hold 1.5×ATR(20) stop (`PHASE7_HYPOTHESIS_TTTTTT_ATR_STOP_DESIGN`) | Downgrade | Stops out drawdowns that later recover |
| 2 | Day-1-only 85pt (measured-MAE) stop (`_DAY1_ENTRY_FILTER`) | Decisive downgrade | Same mechanism, worse (kills most winners too) |
| 3 | Skip unconfirmed days, hold 10 days on confirmed only | Removes the best-performing subset | Unconfirmed (dip) days show the *larger* 10-day forward return |
| 4 | Enter only at confirmation, same-day hold (this report) | No edge left to protect | The edge is front-loaded before confirmation is even observable |

**All four are structurally distinct research designs (protective full-hold stop, protective early-window stop,
selective multi-day entry, selective same-day entry) converging on the identical underlying cause.** This is no
longer four unlucky attempts — it is a well-understood, mechanism-level property of TTTTTT's own signal:
its real information content resolves overnight/at the open, not during the RTH session, and any risk control
or entry-timing device operating within the session either cuts off the recovery that makes the edge real, or
arrives after the edge has already been realized. Further stop or entry-timing variants on TTTTTT specifically
are not a good use of the now critically scarce MNQ trial budget (RESEARCH_RULES.md 0.21) — this specific translation
line is closed.

## What does not change

TTTTTT's own frozen ★ SUPPORTED ★ Discovery-phase disposition (the raw daily-level correlation, entirely a
next-day-and-beyond phenomenon) is entirely unaffected — this concerns only downstream, same-session
execution-layer translation. Not a hypothesis test; no variant-budget cost. **MNQ variant budget unchanged:
180 of 185 used, 5 remaining.**
