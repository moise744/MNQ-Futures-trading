# XAU/USD Phase 5 — Hypothesis H61 Pre-Registration: Treasury Note Auction Demand (Bid-to-Cover Ratio) vs. Gold's Own Forward Return

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** A genuinely new mechanism
family — sovereign-bond-auction demand as a fiscal-risk/safe-haven-rotation signal — never before tested on
this track.

## 1. Novelty check (RESEARCH_RULES.md 0.22)

Searched every prior XAU/USD hypothesis's own results/pre-registration file (H1-H60) for "treasury auction,"
"bid-to-cover," or "auction" — no match anywhere. Genuinely new for this track.

**RESEARCH_RULES.md 0.11/0.12 disclosure**: this data-access METHOD (the Treasury's own public Fiscal Data API) was
already established and verified on the MNQ track (`scripts/treasury_auction_evidence_gathering.py`,
Hypothesis OOO — a discount-rate/funding-stress channel for MNQ, NOT SUPPORTED there). **Only the download
method is reused, per 0.11 — the mechanism, predicted sign, and construction below are entirely fresh for
gold, per 0.12's non-transfer principle**, and are genuinely different from Hypothesis OOO's own claim (see
§2). The MNQ track's own existing cached auction data (`data/treasury_auctions/notes_raw.json`) covers only
2019-2024 — insufficient for this track's own 2003-2018 dev block, so a fresh download spanning 2003-2022 was
built (`scripts/download_treasury_auctions_xauusd.py`, `data/treasury_auctions/notes_raw_2003_2022.json`),
boundary-checked (285 records, bid-to-cover ratios span a plausible [1.22, 3.24] historical range).

## 2. Mechanism (RESEARCH_RULES.md 0.6)

A weak Treasury Note auction (a low bid-to-cover ratio, indicating reduced investor demand to hold US
government duration risk at the offered yield) is proposed to signal either (a) reduced confidence in US
Treasuries as the world's benchmark safe-haven/reserve asset — a sovereign-debt-risk/fiscal-sustainability
concern, a mechanism this track's own Kathy Lien Research Foundation study has already logged as a real,
independently-discussed gold driver during 2022-2024's own fiscal-stress period — or (b) reduced dealer/
investor appetite for holding duration broadly, prompting rotation toward alternative, non-sovereign stores of
value, of which gold is the canonical example. **This is a genuinely different mechanism and predicted sign
from the already-closed MNQ Hypothesis OOO**, which tested whether weak Treasury demand predicts a
*funding-stress spillover into equity risk-taking* (a discount-rate/liquidity-constraint channel, tested on
MNQ and found NOT SUPPORTED there) — this trial's own mechanism is a fiscal-risk/safe-haven-rotation channel
specific to gold's own role as a non-sovereign store of value, not an equity-market funding-stress claim.

**Predicted sign: NEGATIVE** — a lower (weaker) bid-to-cover ratio predicts a HIGHER subsequent gold return
(weak demand for government debt → gold strength).

**Named loser**: an investor who continues to treat Treasuries as an unconditionally safe, always-in-demand
asset without adjusting for a specific auction's own revealed weak demand — a signal genuinely distinct from
already-tested yield-LEVEL or yield-CHANGE predictors (H5, H6), since bid-to-cover measures the *demand*
alongside a given yield, not the yield itself.

## 3. Construction

- **Predictor**: the bid-to-cover ratio for 7-Year and 10-Year Note auctions (combined, matching the MNQ
  track's own already-established convention of pooling these two closely-related, long-duration maturities
  for statistical power, RESEARCH_RULES.md 0.11 — the maturities pooled, not the conclusion, is what's reused), sign
  FLIPPED (`-bid_to_cover_ratio`) so that a positive value of the predictor represents weaker demand, z-scored
  using dev-block mean/std (frozen, applied unchanged to validation).
- **Target**: gold's own return from the auction date's own close to the immediately following trading day's
  own close (from the canonical Dukascopy M1 corpus, resampled to daily) — a genuinely forward-looking window,
  since the auction's own bid-to-cover result becomes public knowledge on the auction date itself (typically
  early-to-mid afternoon ET), and this construction requires the reaction to persist into or through the
  NEXT trading day's own close, not merely the same-day close (which could partly reflect a pre-auction, not
  post-result, price level).
- **Non-overlap check**: verified before running the real test that no two qualifying auction dates in either
  block are separated by fewer than 2 calendar days (7-Year and 10-Year auctions occur on different days
  within the same refunding week, but never the same day).
- **Test**: `block_bootstrap_correlation`.

## 4. Decision rule (frozen, two-gate)

- **Gate 1 (dev, 2003-05-05 → 2018-12-31)**: correlation must be positive (i.e., weaker demand → higher
  return, given the sign-flipped predictor) AND p < 0.05.
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind)**: correlation must be positive AND p < 0.05.
- Both gates required for SUPPORTED. Holdout (2023-01-01 → 2026-08-07) untouched.

## 5. Self-test plan

A synthetic panel with a known exact bid-to-cover(auction date) → gold-return(next trading day close)
relationship, verifying the auction-date-to-next-trading-day-close window is applied correctly (including a
weekend/holiday-skip boundary case) before touching real data.
