# Phase 5 — Hypothesis EE: Mechanism Development + Pre-Registration
## FOMC Statement Text Sentiment → Statement-to-Press-Conference Intraday Reaction

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed** — written
before the underlying FOMC statement text has even finished being acquired (a background data-fetch is in
progress as this is written), the cleanest possible pre-registration timing available. Third new MNQ hypothesis
under the v17.4-raised 75-trial budget, and the first to use statement **content** (not price action, not an
options-derived index) as its signal — a genuinely new signal *type* for this project's MNQ track.

## 0. Why this candidate, and why it is not a near-duplicate of anything already closed

Checked explicitly against the existing record:
- **Hypothesis F** (pre-FOMC drift, `PHASE5_HYPOTHESIS_F_RESULTS.md`): unconditional T-1-through-announcement
  drift, direction-agnostic — a risk-compensation story, not statement-content-based.
- **Post-FOMC drift** (`POST_FOMC_DRIFT_EVIDENCE_GATHERING.md`, Discovery-stage, not carried to pre-registration):
  conditions on the announcement day's **own price reaction direction** as the predictor of continuation — the
  predictor there is price action, never the statement's actual language.
- **Hypothesis V** (FOMC vol regime, `PHASE5_HYPOTHESIS_V_RESULTS.md`, SUPPORTED-descriptive): tests
  pre/post-14:00-ET realized-**volatility** compression-then-expansion — a magnitude question, not a directional
  sentiment question, and not content-based.
- None of these three, nor anything else in the ~57-candidate roster, uses the statement's own **text content**
  as a predictor. This is a genuinely new signal type, not a re-parameterization.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

FOMC statements are released at a fixed, well-known time (14:00 ET), followed by a live press conference
starting 14:30 ET on every meeting since 2019 (verified assumption for the 2020-2023 window — flagged for
direct confirmation once the acquired statement/press-conference metadata is in hand, not assumed blindly).
The statement's own carefully-drafted language (relative emphasis on tightening/inflation-concern vocabulary
vs. easing/growth-concern vocabulary) conveys forward-looking policy-stance information distinct from the
binary rate decision alone. A net-**hawkish** statement (more tightening/inflation-vigilance language) should
produce a **negative** MNQ reaction in the window between release and the press conference (equities price a
more restrictive forward path as a headwind); a net-**dovish** statement should produce a **positive** reaction.
**Named loser**: participants who react only to the binary rate decision, or who wait for the press conference,
missing information a careful (or automated) reading of the statement's own language already reveals within
this initial window.

## 2. Timeframe justification (RESEARCH_RULES.md 0.16 compatibility check) — genuinely intraday, genuinely mechanism-derived

**The 30-minute statement-to-press-conference window is not an arbitrary or convenience horizon** — it is the
actual, structural gap between two distinct information events (the statement's own text, and the press
conference's additional commentary/Q&A, which introduces separate information and its own reversal risk). Using
this exact window isolates the statement text's own effect from the press conference's — a textbook example of
RESEARCH_RULES.md 0.16's "choose the timeframe because the mechanism suggests the phenomenon should express itself
there," and a genuinely unconventional, non-round horizon (30 minutes tied to a specific clock-time
market-structure fact), matching the owner's own "be dynamic about timeframes" mandate.

## 3. Construction (frozen)

- **Statement corpus**: full verbatim text of every scheduled FOMC statement, 2020-01-01 through 2023-12-31
  (~32 meetings; unscheduled/emergency 2020 COVID-period announcements included separately if found, flagged
  and NOT pooled with scheduled meetings without a separate justification, since their information content and
  market context differ qualitatively).
- **Sentiment score** (frozen lexicon, chosen before any statement text was read by this process, to avoid any
  risk of tuning it to produce a favorable result):
  - **Hawkish terms** (case-insensitive substring match): "raise", "raising", "increase the target range",
    "additional firming", "further tightening", "restrictive", "elevated inflation", "persistently high",
    "vigilant", "upside risks to inflation", "firming", "hike", "hikes".
  - **Dovish terms**: "lower", "lowering", "decrease the target range", "accommodative", "patient", "gradual",
    "downside risks", "soften", "softening", "ample accommodation", "support the economy", "cut", "cuts".
  - **Score** = (hawkish term count − dovish term count) / total statement word count (normalized for statement
    length, which varies across meetings).
  - This lexicon is an **engineering-judgment construction** (RESEARCH_RULES.md §6, category 3) reflecting standard,
    widely-recognized FOMC communication vocabulary — not a verbatim reproduction of any single named academic
    paper's own word list (none is claimed), stated honestly rather than falsely attributed.
- **Reaction target**: MNQ's 1-minute close at the last bar strictly before 14:30 ET, minus MNQ's 1-minute close
  at the last bar strictly before 14:00 ET, on each statement's release date (using the now-canonical corrected
  trading-day/timezone-aware construction).
- **Direction-aligned test statistic**: `aligned(meeting) = sign(-sentiment_score(meeting)) * reaction(meeting)`
  — i.e., a "go long on net-dovish, go short on net-hawkish" rule's own realized point return. Zero-sentiment
  statements (exactly balanced or no matched terms) excluded from the primary test (a coin-flip case with no
  directional prediction), reported separately.
- **Materiality floor**: 2.0 MNQ points — the same established convention reused from every other MNQ hypothesis
  this session, for direct comparability, **explicitly disclosed as a proportionally stricter bar at this much
  shorter (30-minute vs. multi-day) horizon** than it was originally calibrated for, not a horizon-specific
  optimization.
- **Alpha**: 0.05.
- **Significance test**: `block_bootstrap_mean`, block_size=1, n_bootstrap=5000, seed=0 (FOMC meetings are
  well-separated in time — no overlap concern, consistent with H_F/H_V's own precedent at this same event
  frequency).

## 4. Decision rule (frozen)

**SUPPORTED** if `p < 0.05` AND `point_estimate > 0` AND `point_estimate > 2.0` on the primary
`aligned(meeting)` test. **NOT SUPPORTED** otherwise. No lexicon term, threshold, or window boundary will be
altered after the statement text or price reactions are seen — this pre-registration is committed to disk
before either has been computed.

## 5. What would make this genuinely interesting vs. genuinely uninteresting

A SUPPORTED result would be the first content-based (not price- or options-derived) signal this project's MNQ
track has ever validated — genuinely complementary to H_S (a level-based reversion mechanism) and any
correlation/momentum candidate, likely close to zero correlation with either's own signal calendar. A NOT
SUPPORTED result is still informative: it would suggest either that this simple lexicon fails to capture real
information content, or that the market prices statement language efficiently before this 30-minute window
closes (both honest, useful negative findings, reported plainly).

## 6. Variant budget

Third trial under the v17.4-raised 75-trial ceiling (54/75 used before this trial, 21 remaining). Logged as
`hypothesis_id="H_EE_fomc_statement_sentiment"`, phase 5, once results are computed.
