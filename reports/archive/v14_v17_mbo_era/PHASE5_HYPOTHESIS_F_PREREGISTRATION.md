# Phase 5 — Hypothesis F: Mechanism Development + Pre-Registration
## Pre-FOMC Announcement Drift on MNQ

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Not
from the original Phase 1 catalog — a genuinely new candidate, motivated directly by Entry #9's own
methodological caution (`PHASE1_ENTRYEXIT_NOTES.md`: never discover a calendar effect by scanning weekdays;
require a stated, scheduled, causal reason first — his own example was "trading around the Wednesday EIA
weekly energy report"). All five hypotheses tested so far (A–E) were technical/price-pattern-based; this is
a deliberately different category: a scheduled, mechanism-grounded macro event.

## 0. Data verification (done before any design work, not assumed from memory)

FOMC meeting dates are public record. Verified directly against the Federal Reserve's own published
calendars (federalreserve.gov/monetarypolicy/fomccalendars.htm and fomchistorical2020.htm), not recalled
from memory, given the explicit risk of misremembering specific calendar dates. **31 regularly-scheduled
FOMC announcement dates, 2020–2023** (the announcement/second day of each two-day meeting; 2020's March
meeting was replaced by unscheduled emergency actions during the COVID crash and is excluded, since the
mechanism below specifically requires the market to know the date *in advance* — an emergency, unscheduled
action cannot produce anticipatory drift):

- 2020 (7): Jan 29, Apr 29, Jun 10, Jul 29, Sep 16, Nov 5, Dec 16
- 2021 (8): Jan 27, Mar 17, Apr 28, Jun 16, Jul 28, Sep 22, Nov 3, Dec 15
- 2022 (8): Jan 26, Mar 16, May 4, Jun 15, Jul 27, Sep 21, Nov 2, Dec 14
- 2023 (8): Feb 1, Mar 22, May 3, Jun 14, Jul 26, Sep 20, Nov 1, Dec 13

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

**Pre-FOMC announcement drift** is a documented finding in the academic literature (Lucca & Moench 2015,
*Journal of Finance*): equity index returns are abnormally positive in the roughly 24 hours preceding
scheduled FOMC announcements, relative to other days. The proposed mechanism is compensation for
event-risk exposure: genuine uncertainty about monetary policy resolution constitutes a real risk that
someone must bear across the announcement; participants who reduce or hedge their exposure ahead of a
known, scheduled resolution of that uncertainty are, in effect, paying away expected return in exchange for
avoiding event risk. **Named loser**: risk-averse participants who systematically de-risk ahead of scheduled
macro announcements, forgoing the compensation collected by those willing to hold through the event. This is
a risk-premium/compensation mechanism rather than a behavioral-error one, but it is still a stated,
falsifiable economic story with an identified counterparty, per §0.6.

**Staleness gate, stated plainly (§0.7)**: this is a *published, academic* finding, not an obscure one — by
construction, testing it on 2020–2023 data means testing it well after its original discovery and
publication. Some follow-up literature reports the effect weakening in more recent samples. This elevates,
not reduces, the bar for trusting a positive result here.

## 2. Signal definition (fixed, not tuned)

- **Data**: daily bars, front-month continuous, roll-adjusted, 2020–2023 development block only.
- **Signal**: LONG, entered at the close of the trading day immediately preceding each verified FOMC
  announcement date (T−1). This is a one-directional hypothesis by construction — the academic finding is
  specifically that returns are abnormally *positive* pre-announcement, not merely more volatile in either
  direction, so no short-side arm is tested.
- **Horizons**: 1, 2, 3, 5 trading days forward from T−1's close. Horizon 1 (T−1 close to T close) is the
  core prediction — the specific pre-announcement window. Horizons 2/3/5 are a **mechanism-consistency
  check**, not additional chances to find significance: the mechanism specifically predicts the effect is
  concentrated in the pre-announcement window, not a general drift that keeps building afterward, so a
  result where horizon 1 is unremarkable but horizon 5 is large would be evidence *against* this specific
  mechanism (some other effect), not for it.

## 3. Baseline this must beat

Unconditional mean forward return at each horizon across every day in the 2020–2023 window (same
convention as Hypotheses B and E) — generic drift a constant-long exposure would capture. The FOMC-specific
arm must exceed this, not merely be positive in isolation.

## 4. Significance testing

`block_bootstrap_mean`, block size = 2 trading days (not the 10-day convention used for A/B/D — stated
reason: FOMC meetings are spaced roughly 6–8 weeks apart, so distinct events are not meaningfully
autocorrelated with each other, unlike the technical signals tested earlier, which can cluster within the
same trend/volatility burst; a much smaller block is the appropriate, honestly-reasoned choice for this
specific signal's structure, not an arbitrary change). Two-sided test, α = 0.05.

**Power limitation, stated in advance**: only 31 events exist in the entire development block — a much
smaller sample than any prior Phase 5 hypothesis (159–352 signals). This test will have limited statistical
power, and a null result here is correspondingly less informative than a null from a larger-sample test.
This is stated now, not discovered after seeing wide confidence intervals in the results.

## 5. Decision rule, fixed in advance

**H_F (pre-FOMC drift) is supported if:**
1. Horizon 1 is statistically significant (α=0.05), positive, and exceeds the baseline by the materiality
   floor below.
2. **Economic materiality**: excess over baseline at horizon 1 ≥ **2.0 MNQ points** — the same floor used
   throughout this project's Phase 5 hypotheses.
3. **Mechanism-consistency check, precisely defined**: none of horizons 2/3/5's excess over baseline may
   "dwarf" horizon 1's — defined precisely as: a later horizon's excess exceeding horizon 1's excess by more
   than 2× **and** itself being at least the materiality floor (2.0 points). (Both conditions are required so
   a later horizon's excess isn't flagged as "dwarfing" merely for exceeding a very small or noisy horizon-1
   excess by ratio alone, which would be a meaningless trigger given how small some excess values may be.)
   If any of horizons 2/3/5 dwarfs horizon 1 by this definition, H_F is not supported even if horizon 1 alone
   is nominally significant — that pattern would indicate some other, more general effect, not specifically
   the pre-announcement mechanism tested here.

**This decision rule intentionally differs in structure from Hypotheses A–E's "≥2 of 4 horizons" rule** —
stated explicitly, before any result exists: this mechanism makes a single, specific, concentrated-effect
prediction rather than a general continuation prediction, so requiring multiple horizons to independently
qualify would be an ill-fitting evaluation criterion for what this mechanism actually claims, not a
loosening of the bar.

If not met, **H_F is falsified at this specification** — closed, not queued for a different window
definition or event-date filter after seeing results.

## 6. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 8/45 once run.
