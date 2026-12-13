# Phase 6 — Comprehensive Budget-Free Characterization of the Four Established MNQ Directional Candidates

**Owner-directed characterization pass (2026-08-24), covering effect size, frequency, economic significance,
distribution shape, time structure, failure conditions, overlap, and practical tradability for H_UUUUU,
H_XXXXX, H_YYYYY, and H_ZZZZZ. Entirely budget-free (RESEARCH_RULES.md 0.14/0.20) — no hypothesis was modified, no
threshold was optimized, no new trial was logged. MNQ variant budget remains fully exhausted (155/155). None
of this analysis upgrades any candidate's own frozen NOT SUPPORTED disposition — TTTTT remains the only
SUPPORTED finding this session's search has produced.**

Scripts: `characterize_directional_candidates_part1_effect_size.py` (effect size/frequency/distribution/cost),
`_part2_overlap.py` (overlap), `_part3_time_structure.py` (time structure), `_part4_failure_conditions.py`
(failure conditions). All use the full 2020–2024 sample for maximum descriptive power (not a fresh statistical
test), reusing each candidate's own already-frozen construction (predictor, threshold, target) byte-for-byte.

**A methodological correction made before trusting any of these numbers, disclosed here rather than silently
fixed**: the first draft of the effect-size script used each candidate's own *raw, unconditioned* outcome
(`rest_move`) rather than the outcome *aligned to the predictor's own sign* (i.e. `sign(predictor) × outcome`,
matching H_XXXXX's own already-established `aligned_move` convention). The raw version conflates "signal
pointed up" days with "signal pointed down" days into one average, hiding the true tradable effect — the
first (wrong) run showed near-zero or even negative "effect sizes" for candidates already known to be
correctly signed; fixed before any of these numbers were reported. A second, related bug was caught and fixed
in the same pass: H_XXXXX's own `aligned_move` is oriented so *negative* means "the reversal happened" (a
predicted-negative test) — the opposite orientation from the other three candidates. The actual TRADE (betting
against the streak) has P&L `= −aligned_move`; this was corrected before reporting XXXXX's own numbers below.

---

## 1. Effect size (points/ticks) and 2. Frequency

| Candidate | Qualifying days | Frequency | Mean trade P&L (aligned) | Median | Win rate |
|---|---|---|---|---|---|
| H_UUUUU | 618 / 5 yrs | ~2.4/week | **+13.89pt** | +10.88pt | 55.5% |
| H_XXXXX | 300 / 5 yrs | ~1.15/week | **+18.10pt** | +9.00pt | 53.0% |
| H_YYYYY | 1,288 / 5 yrs | ~5.0/week (nearly every day) | **+4.37pt** | +8.25pt | 53.9% |
| H_ZZZZZ | 618 / 5 yrs | ~2.4/week | **+15.20pt** | +12.13pt | 55.8% |

**H_ZZZZZ has both the largest mean effect size and the highest win rate of the four**, consistent with it
being the most refined synthesis of the other candidates' own component insights. H_YYYYY trades far more
often (nearly every day, since it has no subsetting condition) but at roughly a third of the per-trade effect
size — a materially different risk/frequency profile from the other three.

## 3. Economic significance after realistic MNQ costs

Using this project's own already-established MNQ round-trip cost tiers (RESEARCH_RULES.md 0.4; LOW=0.5pt/MEDIUM=1.0pt/
HIGH=2.0pt round-trip, $2/point contract multiplier — reused verbatim from Monday-RTH's and H_S's own
cost-viability work, not a new assumption):

| Candidate | Net at LOW (0.5pt) | Net at MEDIUM (1.0pt) | Net at HIGH (2.0pt) |
|---|---|---|---|
| H_UUUUU | +13.39pt ($26.79) | +12.89pt ($25.79) | +11.89pt ($23.79) |
| H_XXXXX | +17.60pt ($35.20) | +17.10pt ($34.20) | +16.10pt ($32.20) |
| H_YYYYY | +3.87pt ($7.74) | +3.37pt ($6.74) | +2.37pt ($4.74) |
| H_ZZZZZ | **+14.70pt ($29.40)** | **+14.20pt ($28.40)** | **+13.20pt ($26.40)** |

**All four candidates clear even the HIGH cost tier comfortably on a per-trade basis.** This is genuinely
encouraging on its own terms — but per the owner's own explicit framing, clearing a per-trade cost estimate is
necessary, not sufficient: none of these effect sizes have been statistically CONFIRMED (all four remain NOT
SUPPORTED under their own frozen validation-block decision rule), so this table describes what the historical
sample *would have* paid out on average, not a validated expectancy.

## 4. Distribution — is the average a few huge winners, or reasonably consistent?

| Candidate | Skew | Trimmed mean (middle 80%) vs. raw mean | Best 10% share of total | Median vs. mean |
|---|---|---|---|---|
| H_UUUUU | −0.08 (near-symmetric) | +12.12 vs +13.89pt (similar) | 189.5% | consistent |
| H_XXXXX | +0.83 (right-skewed) | +11.37 vs +18.10pt (meaningfully different) | 185.9% | consistent |
| H_YYYYY | −0.32 | +7.15 vs +4.37pt (meaningfully different — **median is actually stronger than the mean**) | 586.2% | typical day looks better than average |
| H_ZZZZZ | −0.07 (near-symmetric) | +13.16 vs +15.20pt (similar) | 173.0% | consistent |

**H_ZZZZZ and H_UUUUU show the healthiest distributions**: skew near zero, trimmed mean close to the raw mean
(not outlier-driven), and win rates (55.5–55.8%) that are themselves comfortably above 50% — meaning the edge
is not solely a story of a few enormous winning days offsetting many small losers; a genuine majority of
qualifying days individually resolve in the predicted direction. H_XXXXX and H_YYYYY are somewhat more
outlier-influenced (their own trimmed means differ more from their raw means), though neither is pathological
— "best 10% of days contribute ~180–190% of the total sum" is a real concentration (the worst 10% of days
substantially offset the best 10%'s own contribution — a normal feature of a positive-mean, positive-variance
series, not evidence the whole effect is illusory), consistent across all four candidates. **None of the four
shows a "a single day carries the entire result" pathology** — the worst individual day for any candidate
never exceeds roughly the same order of magnitude as several of the next-worst days (see §6).

## 5. Time structure — when does the move actually happen?

Average cumulative aligned move (points) at successive checkpoints, for the qualifying subset:

| Checkpoint | H_UUUUU | H_ZZZZZ | H_YYYYY | H_XXXXX (next-day, from 09:30 open) |
|---|---|---|---|---|
| +30min | +2.41 | +2.07 | +0.92 | 09:45: **−2.28** |
| +1hr | +4.82 | +4.49 | +2.36 | 10:00: **−2.72** |
| +1.5hr | +7.18 | +7.26 | +3.97 | 10:30: −0.15 |
| +2.5hr | +10.14 | +10.30 | +4.69 | 11:00: +1.63 |
| +3.5hr | +11.12 | +10.72 | +2.90 | 12:00: +5.08 |
| +4.5hr | +10.85 | +11.29 | +3.86 | 13:00: +9.25 |
| +5.5hr | +13.18 | +13.86 | +5.32 | 14:00: +14.05 |
| Close (16:00) | +13.89 | +15.20 | +4.37 | 15:00: +14.42 / 16:00: +18.10 |

**For H_UUUUU/H_ZZZZZ: a genuinely GRADUAL accumulation, not a fast scalp.** Roughly 30% of the eventual move
is captured within the first hour, roughly two-thirds by 2.5 hours in, then a plateau through early-mid
afternoon, with a further push into the close. **Capturing the full edge requires holding through most of the
trading day** — a 15–30 minute scalp would only realize a small fraction (~15–17%) of the total effect.

**For H_XXXXX: a materially different and important shape — the reversal trade starts UNDERWATER.** In the
first 30–70 minutes after the next day's own open, the aligned move is actually *negative* (−2.28 to −2.72pt)
— the streak's own momentum initially continues before the reversal takes hold around 10:30–11:00. **A naive
"short the streak at the open" execution would face a real, if modest, adverse excursion before the edge ever
shows up.** The reversal then builds steadily and does not plateau — nearly 80% of the total move accrues in
the second half of the day (11:00 onward).

## 6. Failure conditions (H_ZZZZZ, the leading candidate)

**The predictor's own magnitude is a strong, statistically real discriminator (r=+0.109, p=0.0066) — this is a
pre-specified, natural question, not a threshold search.** Splitting the qualifying subset into terciles by
`|total_early_move|`:

| Signal size | n | Mean aligned move | Win rate |
|---|---|---|---|
| Small | 209 | **−2.53pt** | 47.8% |
| Medium | 204 | +13.83pt | 55.4% |
| Large | 205 | **+34.63pt** | 64.4% |

**The entire edge is concentrated in the medium-to-large-magnitude signals — the smallest tercile shows no
edge at all (a small net loss, win rate below 50%).** This is a genuinely important, honest disclosure: the
pooled mean (+15.20pt) somewhat overstates what a "just barely qualifying" signal is worth.

**Day-of-week**: Monday is notably the weakest day (mean −1.18pt, win rate 52.0%); Thursday and Friday are the
strongest (+29.35pt/59.4%, +25.19pt/58.6%). Tuesday/Wednesday are intermediate. This is disclosed as an
observation, not a proposed filter.

**VIX regime**: reliability *increases* with broad-market implied volatility (low-VIX tercile +6.06pt/54.5%;
high-VIX tercile +25.32pt/58.2%) — consistent with the mechanism story (thin-volume continuation plausibly
means more when overall uncertainty, and therefore genuine information content, is elevated).

**The worst 20 individual days were inspected directly, not just summarized statistically.** A striking
pattern: several of the worst days correspond to identifiable, well-known major scheduled macro-event days —
**2024-12-18 (the December 2024 FOMC decision, a well-documented hawkish surprise), 2022-05-04 (a May 2022
FOMC reaction day), 2020-03-13 (COVID-crash volatility), 2022-06-09 (the day before the shocking June 2022 CPI
print)**. This is a genuine, checkable qualitative pattern (not a formal statistical test): **the signal's
worst failures plausibly cluster around major scheduled-event days, where the day's own outcome can violently
overwhelm a thin-volume-continuation thesis that has nothing to do with the event itself.**

## 7. Overlap — are these four genuinely different information, or the same phenomenon wearing different hats?

**H_UUUUU, H_YYYYY, and H_ZZZZZ are NOT independent — they are three refinements of essentially the SAME
underlying signal.** Checked directly: on H_UUUUU's own qualifying days, its predictor (`opening_move`)
correlates with H_YYYYY's own predictor (`total_early_move` = overnight_gap + opening_move) at **r=+0.988** —
the overnight-gap component adds very little independent variance on these specific low-volume days. H_ZZZZZ
is, **by explicit construction**, the intersection of H_UUUUU's own volume filter and H_YYYYY's own predictor
— its own volume-ratio threshold is *identical* to H_UUUUU's (r=+1.000, confirmed). **There are effectively
only two genuinely distinct pieces of information across these four candidates, not four:**

1. **"Early directional move, filtered by low relative volume"** — the shared core of H_UUUUU, H_YYYYY, and
   H_ZZZZZ, with H_ZZZZZ being the most refined/strongest expression of it (largest effect size, highest win
   rate, cleanest distribution) and H_YYYYY the least refined (unfiltered, weakest effect size, most
   frequent).
2. **"Multi-day streak exhaustion"** — H_XXXXX, genuinely independent. Checked directly: H_XXXXX's own
   qualifying days co-occur with H_UUUUU's own qualifying days almost exactly at the rate chance alone would
   predict (12.4% observed vs. 11.4% expected under independence), and H_XXXXX's own predictor (the prior
   streak's sign) correlates with H_UUUUU's own predictor (today's own opening move) at r=−0.009, p=0.75 —
   indistinguishable from zero, exactly as expected since one concerns the days *before* today and the other
   concerns today itself.

**Practical implication**: treating H_UUUUU/H_YYYYY/H_ZZZZZ as three separate, stackable "confirmations" of
the same edge would be double-counting — H_ZZZZZ already represents the best version of that single idea.
H_XXXXX is the one genuinely separate, complementary source of information among the four.

## 8. Practical tradability — can this become a real intraday scalp, or only a large-daily-move sign predictor?

**Taken together, §5 and §6 give an honest, direct answer: as characterized, H_ZZZZZ (and its close relative
H_UUUUU) are NOT naturally scalp-shaped.** The edge accrues gradually over hours, not minutes — a genuine
15–30-minute scalp captures only a small fraction of the total effect, and meaningfully capturing the bulk of
it (§5: ~68–73% by 2.5 hours in) requires a multi-hour hold, closer to a same-day swing position than a fast
scalp. This is disclosed honestly, not softened: **the current characterization describes a signal that
predicts the SIGN and rough SIZE of a slow, session-length continuation, not a fast, discrete intraday
trigger.**

That said, several elements point toward a genuinely tradable design being possible, none of them yet tested
as a formal hypothesis (per the owner's own explicit instruction, none of the following was implemented or
optimized — they are named as legitimate, distinct future candidates only):
- **Filtering for larger-magnitude signals** (§6) would concentrate exposure on the tercile showing the
  strongest, most reliable edge (+34.6pt, 64.4% win rate) — at the cost of frequency (roughly 1/3 of the
  current ~2.4/week rate).
- **A same-day-closeout design already fits this project's own MNQ-track intraday-only final-deployment
  requirement** (RESEARCH_RULES.md 0.23) — the signal already resolves within the same RTH session, no overnight
  exposure is inherent to the construction.
- **A stop/target structure has not yet been designed or tested** — every number in this report is a raw
  price-change outcome, not a trade simulated with a realistic stop, entry-fill assumption, or position-sizing
  rule (RESEARCH_RULES.md 0.2's EXECUTION layer). This is the natural next Stage-2 engineering question, not answered
  here.
- **Avoiding major scheduled-event days** (§6) is a plausible, checkable risk-management refinement, not yet
  tested.

## Bottom line, stated exactly as the owner framed the objective

**Stability alone is not enough, and none of this analysis changes that: TTTTT remains this session's only
CONFIRMED finding.** What this characterization adds, honestly: H_ZZZZZ is a real, economically-sized
(pre-cost, pre-validation), reasonably-distributed, but slow-moving and magnitude-dependent effect, genuinely
distinct from only one other candidate in this set (H_XXXXX), not four. It is closer to "predicts the
direction and rough size of a session-length move" than "a discrete intraday scalp trigger" as currently
characterized. Whether it can be engineered into a genuinely tradable execution — and whether it would survive
a properly-powered future statistical re-test — remain open, unanswered questions requiring, respectively,
further Stage-2 engineering work (budget-free, RESEARCH_RULES.md 0.14) and, eventually, the owner's own explicit
authorization to spend a new formal trial.
