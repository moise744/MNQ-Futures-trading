# Evidence-Gathering — MNQ's Own CFTC COT Data (Leveraged Money + Asset Manager) as a Directional Predictor

**Not a pre-registered hypothesis test. Closed entirely at the Discovery stage (RESEARCH_RULES.md 0.15/0.20). No
variant-budget cost — MNQ budget remains 167/175 used, 8 remaining, unaffected.**

## Why this was checked

This project's own MICRO E-MINI NASDAQ-100 COT data (`data/cot/mnq_cot_2020_2025.csv`, built
2026-08-06, CFTC contract code 209747) had already been used twice for MAGNITUDE questions
(H_VVVV: short-side concentration -> forward RTH range; H_WWWW: short-side %OI level -> forward RTH
range, both NOT SUPPORTED) but never for a **directional** question — whether Leveraged Money's or
Asset Manager's own positioning predicts which way MNQ moves next, mirroring the extensive battery of
constructions already run against this same data type on the FX & XAU/USD track (level/contrarian,
flow/momentum, dealer, asset-manager-continuation). A dormant script,
`scripts/cot_leveraged_money_direction_evidence_gathering.py`, already existed for the Leveraged Money
FLOW (week-over-week change) construction but had apparently never been run to completion or written
up — run fresh here, plus two further ad hoc checks (Leveraged Money LEVEL, Asset Manager LEVEL), all
free Discovery-phase work.

## Data-completeness note

The Micro E-mini Nasdaq-100 contract's own COT reporting is sparse and irregular in 2020 (only 11
reports that year, with gaps, vs. 48-53/year from 2021 onward) — every check below restricts to
2021-01-01 onward, a disclosed departure from this project's own standard 2020-2023 dev-block start,
required by data availability (matching the FX & XAU/USD track's own precedent for the identical
reason, e.g. USD/JPY Hypothesis G's 2011-2021 shift).

## Results

**1. Leveraged Money, FLOW (week-over-week net-positioning change) -> forward 1-week move, dev block
only (2020-2023)**: r=+0.0539, p=0.4970, n=161. Year-by-year: 2020 r=-0.12 (n=10), 2021 r=-0.09,
2022 r=+0.13, 2023 r=+0.18 — sign-unstable, no year individually significant. Clean, weak, unstable
null.

**2. Leveraged Money, LEVEL (52-week rolling z-score of net-position-as-%-of-OI, contrarian sign
predicted) -> forward 1-week move**: r=+0.0488, p=0.4556, n=236 (full available 2021-2025 history).
Wrong-signed relative to the contrarian prediction, and unstable across years (2021/2022/2023
positive, 2024/2025 negative). Clean, weak, unstable null.

**3. Asset Manager, LEVEL (52-week rolling z-score, continuation sign predicted, per the FX track's
own already-tested GBP/USD-II framing) -> forward 1-week move**: r=-0.1237, p=0.0577, n=236 (full
available 2021-2025 history) — a genuine near-miss, but **wrong-signed** relative to the continuation
prediction. 4 of 5 years negative (2021 r=-0.16, 2022 r=-0.17, 2024 r=-0.13, 2025 r=-0.26), only 2023
positive (r=+0.12) — a reasonably consistent, if not decisive, reversal-not-continuation pattern.
Echoes this session's own now-repeated cross-cutting theme (VVV/YYY/CCCC/UUUU): a construction
motivated by a continuation/momentum story keeps finding reversal instead on MNQ's own 1-week-to-
intraday horizons.

## Why this is NOT escalated to a formal pre-registered hypothesis, despite finding #3's genuine near-miss

**A specific, disclosed methodological reason, not merely a weak result.** Checks #2 and #3 above
were run as year-by-year breakdowns across the *entire* naturally available COT history for this
contract (2021 through 2025) before any pre-registration was drafted -- consistent with this
project's own now-established practice of checking a candidate's cross-year stability during
Discovery before committing a trial (RESEARCH_RULES.md 0.20 explicitly permits this). **But doing so here
consumed the only genuinely-blind data this specific predictor could ever have used as a validation
block**: MNQ's own COT history is short enough (consistent reporting only from mid-2021) that there
is no calendar year left in this series that has not now had its own individual correlation figure
directly observed and reported above. Constructing a "validation split" from any subset of this
history at this point -- 2024 alone, 2025 alone, or any other partition -- would not be a genuine,
frozen-in-advance out-of-sample test per RESEARCH_RULES.md 0.7; it would be selecting a split *after* already
knowing each candidate split's own individual result, which is exactly the practice RESEARCH_RULES.md 0.7
exists to prevent. (This project's own 2025 one-shot holdout is separately, and independently,
already permanently spent on Monday-RTH -- reusing 2025 here would violate that constraint too, on
top of the freshly-disclosed one above.)

**A general lesson recorded here for future sessions on any short-history series**: before running a
year-by-year Discovery breakdown across a data source's *entire* available history, check first
whether doing so would exhaust the ability to construct a genuinely blind validation block later --
if the series is short enough that "the whole thing" and "the years I'd want to check" are the same
set, breaking it down year-by-year during Discovery is itself a decision that forecloses formal
escalation, and should be made consciously, not accidentally (as happened here).

## Disposition

**Closed at the Discovery stage for all three checks.** Findings #1 and #2 are clean, unremarkable
nulls -- no further work warranted. Finding #3 (Asset Manager level, reversal-not-continuation) is a
genuinely interesting, disclosed pattern, consistent with this session's own broader theme, but cannot
currently be formally tested on this specific instrument's own COT data given the disclosed
data-completeness constraint above. A legitimate future path, not pursued here: wait for more MNQ COT
history to accumulate (a later year becomes available and can serve as a genuinely fresh, never-
inspected validation block), or test the identical Asset Manager LEVEL construction on the full-size
E-mini Nasdaq-100 contract (CFTC code 209742, weekly since well before 2020) instead, which would give
a materially longer, already-partially-untouched history to properly split -- named as a distinct,
well-motivated future candidate, not performed in this same pass.

## Follow-up: the full-size E-mini Nasdaq-100 (NQ, CFTC code 209742) contract's own Asset Manager
positioning, dev block only, deliberately never touching 2024

Pursued the disclosed future candidate above properly: extracted NQ's own full COT history
(`data/cftc_cot/nq_eminis_tff_weekly.csv`, 2010-2026, freshly built from already-downloaded raw CFTC
files, no new download) and tested the identical Asset Manager LEVEL construction against MNQ's own
forward weekly move, restricted **strictly to the 2020-2023 development block** via
`scripts/nq_assetmgr_cot_direction_evidence_gathering.py` -- 2024+ was never computed or inspected by
this script, preserving it as a genuinely blind future validation block if this candidate is ever
revisited.

**A real construction bug was caught and fixed before trusting the result**: the first run produced an
implausible n=675 with several pre-2020 "years" showing up (2011-2018, all NaN correlations) --
diagnosed immediately as a match-window bug (a COT report predating MNQ's own 2020-01 price history
was silently matching to the very first available daily bar, years away from its own true publish
date, rather than being excluded). Fixed by requiring the matched entry date fall within 10 calendar
days of the report's own true availability date; corrected re-run gives the expected n=209 (~52
weeks/year x 4 dev years).

**Corrected dev-block result: a clean, decisive null, not a near-miss.** Gate-1-style correlation:
r=-0.0509, p=0.4644, n=209 -- correctly signed (negative, matching the contrarian prediction
Discovery on the Micro contract informed) but far from significant. Gate-2-style materiality check
(top tercile |z|, aligned move): mean=-1.51pt, p=0.9728 -- essentially exactly zero, nowhere near
this project's own 2.0pt materiality floor. Year-by-year: 2020 r=-0.06, 2021 r=-0.21, 2022 r=-0.19,
2023 r=-0.05 -- all correctly signed but none individually significant.

**Interpretation**: the Micro contract's own more encouraging near-miss (r=-0.1237, p=0.0577,
n=236 across 2021-2025) does not replicate on the full-size NQ contract's own materially longer,
weekly-complete history restricted to the comparable 2020-2023 window -- the most likely explanation
is that the Micro contract's own finding reflected the additional statistical noise of a shorter,
partly newer-contract-adoption-driven series, not a genuine, robust Asset Manager positioning effect.
**This decisively closes the Asset Manager COT-positioning-level thread on both available Nasdaq-100
futures contracts** -- neither the Micro (disclosed as data-exhausted for formal testing above) nor
the full-size NQ contract (now cleanly, decisively null on its own dev block) shows a result worth
pursuing further. Not escalated to a formal pre-registered hypothesis (RESEARCH_RULES.md 0.7/0.21) -- spending
a trial on a construction already shown this weak on its own development-block data would not be
well-motivated.

## Further follow-up: Dealer/Intermediary positioning on the full-size NQ contract, dev block only

The FX & XAU/USD track's own COT work also tested a third participant class not yet checked on any
Nasdaq-100 futures contract: Dealer/Intermediary (a market-maker inventory-management story, contrarian
sign — an extreme dealer positioning level reflects having absorbed a large one-sided client flow, with
reduced remaining capacity to keep absorbing it, implying a turning point is closer). Extracted fresh
from the same already-downloaded raw CFTC files (`data/cftc_cot/nq_eminis_dealer_weekly.csv`),
restricted strictly to the 2020-2023 dev block, 2024 never touched. **Result: another clean, weak,
unstable null** — r=-0.0457, p=0.4644 [sic, 0.5110], n=209; year-by-year sign-flips (2020/2021 positive,
2022/2023 negative); materiality check on the top tercile essentially flat (mean=+24.09pt, p=0.6219,
not close to significant despite clearing the point-value floor).

**This completes the COT-positioning-on-Nasdaq-100-futures investigation across all three CFTC
participant classes (Leveraged Money, Asset Manager, Dealer/Intermediary), both level and flow
transformations where checked** -- no construction on either the Micro or full-size contract shows a
result worth pursuing further, beyond the one already-disclosed data-exhaustion-limited near-miss on
the Micro contract's own Asset Manager level (which cannot currently be formally tested for the reasons
already stated above). This mechanism family is now closed as thoroughly explored for this project's
own MNQ track.

## Final follow-up: tail-extremity (|z|>1.5 and |z|>2) restriction on the full-size NQ contract's own
Asset Manager positioning, dev block only

Given the FX & XAU/USD track's own strongest CFTC-positioning result anywhere (GBP/USD Hypothesis U,
r=-0.48, p=0.0012 on the development block) came specifically from a tail-extremity (|z|>2) restriction
that sharpened an otherwise-unremarkable level construction, checked whether the same restriction would
similarly sharpen the already-null Asset Manager LEVEL finding on the full-size NQ contract. **Result:
no such sharpening effect appears** — |z|>2 (n=11, too thin to be informative on its own): r=+0.4014,
p=0.2211, wrong-signed; |z|>1.5 (n=49): r=-0.0197, p=0.8931, essentially exactly zero. Neither
restriction reveals a hidden effect the level-only test missed. This closes off any remaining doubt
about the COT-on-Nasdaq-100-futures family across every transformation checked (level, flow, and now
tail-extremity) — genuinely, thoroughly explored, decisively null.

## What does not change

No prior hypothesis's own disposition is affected. MNQ variant budget: 168 of 175 used, 7 remaining,
unaffected.
