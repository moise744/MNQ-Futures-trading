# MNQ Phase 5 — Hypothesis PPP: Weekly Initial Jobless Claims Surprise as a "Bad-News-Is-Good-News" Discount-Rate Signal for MNQ

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

FRED's `ICSA` series (initial unemployment claims, seasonally adjusted, weekly, since 1967 — a genuine primary
government source, Federal Reserve-published per RESEARCH_RULES.md 0.15) is one of the most closely-watched
high-frequency US macro releases, published every Thursday morning for the week ending the prior Saturday.
Unlike this session's already-tested rates-channel family (FFF/GGG/HHH/OOO, all testing whether market-based
yield/auction signals predict MNQ via a discount-rate channel), this is the first test this session of a
**scheduled recurring macro data release**, and the first specifically targeting the modern "bad-news-is-good-
news" dynamic: in a market attentive to Fed policy expectations, a **weakening** labor market (rising claims)
can be interpreted as **increasing the odds of easier monetary policy**, which — via the same discount-rate
channel already found suggestively real in the FFF/GGG/HHH family (each individually NOT SUPPORTED, but
consistently correctly-signed on their own dev blocks) — would be **positive**, not negative, for a
rate-sensitive, growth/tech-heavy index like MNQ. **Predicted direction: POSITIVE** (rising claims → higher
MNQ forward return), the "Fed put" framing, not the naive "bad economic news is bad for stocks" framing.

**Named loser**: market participants anchored to the naive "bad news is bad for stocks" heuristic, slow to
reprice for the more specific, Fed-policy-mediated channel this project's own rates-channel family has
repeatedly (if not yet decisively) suggested is operative for this specific instrument.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "bad news is good news" is itself a very well-known market
adage, especially since 2020 — tested here with full rigor, not assumed, and predicted in the LESS obvious of
the two possible directions (most naive retail framing would predict the opposite sign).

**Explicitly disclosed**: this connects to, but is a genuinely different construction from, the FFF/GGG/HHH/OOO
rates-channel family — those tested market-based yield/auction signals; this tests a scheduled real-economy
data release. If this also fails, it adds a fifth, differently-constructed data point to that broader pattern.

## 2. Data and construction, fixed in advance

- **Signal**: week-over-week change in `ICSA` (`data/external_macro/fred_icsa.csv`, freely fetched fresh this
  session from FRED, weekly, dated by week-ending Saturday). **No-lookahead construction, conservative**: DOL
  publishes each week's claims figure the following Thursday (5 calendar days after the Saturday week-ending
  date) — the signal is used to predict MNQ's return over the full trading week starting the **Monday after
  that Thursday release** (a full 4-day buffer past the actual publication, on top of the already-conservative
  release-day estimate itself), entry at that Monday's open, exit at that week's Friday close — identical
  buffer philosophy to this session's own MMM (AAII) and NNN (Google Trends) weekly-signal designs.
- **Extreme-subset threshold**: top-quartile of the week-over-week claims INCREASE (positive changes only,
  since the mechanism specifically concerns rising claims) on the **dev block only** (2020-2023), frozen before
  validation is touched.
- **Direction**: long MNQ (unconditional direction, matching the predicted-positive mechanism) on qualifying
  (top-quartile claims-increase) weeks only.
- **Bet construction**: naturally sequential and non-overlapping by construction (weekly signal, weekly hold,
  identical structural immunity to the pooled-vs-sequential P&L bug as MMM/NNN — verified, not assumed).
- **Split**: dev block 2020-2023, validation block 2024. **The 2025 one-shot holdout remains permanently
  spent** (Monday-RTH) and is not touched here.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(claims_change, forward 1-week MNQ return) on the qualifying
(top-quartile increase) subset — must be POSITIVE and p<0.05.

**Gate 2 (dev block)**: mean edge on the same (sequential) qualifying trades, reported against the 2.0pt
materiality floor.

**Gate 3 (validation block, 2024)**: same construction (frozen threshold), tested fresh on 2024.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 3 remaining. MNQ track: 92/95 before this trial, 93/95 after.
