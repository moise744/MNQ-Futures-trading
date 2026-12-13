# Treasury auction demand strength → MNQ afternoon (pre-registered 2026-09-30, BEFORE fetching or computing)

**Why (§29 information value; layers K/J, PIT surprise values).**
- The Null Ledger lists scheduled events as exhausted for the OHLC reaction only; "PIT surprise values (K)" is the named revival path.
- The earlier weak-auction screen (v22.163, `MNQ_TREASURY_AUCTION_WEAK_DEMAND_EVIDENCE_GATHERING.md`) was BLOCKED. It was multi-day, bottom-decile only, and had n=19. That report itself named this refinement *before* any result: a continuous strength measure over every auction.
- Here the natural horizon is intraday. Results are public at the 1:00 PM ET close of competitive bidding (within about a minute).
- Mechanism: strong duration demand → lower long yields → support for long-duration growth equities, and the reverse for weak demand. The losers are participants slow to reprice equities on bond-market information.

**Data.**
- TreasuryDirect securities API: Notes and Bonds with terms 5, 7, 10, 20 and 30 years, including reopenings.
- Excluded: TIPS, FRNs, and any auction whose competitive close is not 01:00 PM.
- First-known = auction date 13:00 ET. The decision uses the 13:01 ET bar close (one minute of latency).

**Definitions (fixed now).**
- **Primary strength s:** z-score of bidToCoverRatio vs the same tenor's previous 8 auctions (causal; at least 6 required).
- **Secondary s2:** the same z-score for the indirect-bidder accepted share (indirectBidderAccepted / competitiveAccepted).
- **Outcomes** (MNQ OHLCV bars, roll-adjusted RTH cache):
  - ret = close(15:59) − close(13:01), in points;
  - rng = (high − low over 13:02-15:59) / causal 20-day mean of the same window's range.
  - Days with more than one qualifying auction: average s.

**Family (4 tests; Holm for reporting).**
- A1: Spearman(s, ret), predicted > 0.
- A2: Spearman(|s|, rng), predicted > 0.
- A3: Spearman(s2, ret), predicted > 0.
- A4: Spearman(|s2|, rng), predicted > 0.
- Descriptive only: the 13:00→13:01 reaction vs s (is it priced in the first minute?).

**Samples.**
- Discovery = MNQ 2020-2025. S2 (2026) is not computed on.
- **S3 (Dukascopy USATECH CFD 2012-2019, RTH, price only) is reserved** for a one-shot confirmation of a selected direction test (in bp, cost 0.942 bp).

**Selection bar:**
- same sign in both halves (2020-22, 2023-25);
- years not dominated by a single year;
- for a trade version (long if s > 0, short if s < 0, 13:01→15:59), mean net > 0 in both halves.

A power check against the expected S3 event count is done before spending S3.


## RESULT (2026-09-30; `scripts/fetch_treasury_auctions.py`, `scripts/treasury_auction_strength_mnq.py`): NULL for the afternoon; information priced within the first minute
- Data: 1,150 TreasuryDirect Note/Bond auctions 2011-2025 (`data/treasury_auctions/coupon_auctions_2011_2025.csv`). Reopenings were mapped to their tenor (e.g. 9y10m -> 10y); 11:30 closes were excluded.
- 346 auction days in 2020-2025.
- **A1** bid-to-cover strength -> 13:01-15:59 return: rho +0.040 (p .46). Halves +0.03 / +0.04, same sign but tiny; years mixed -> NULL.
- **A2** |s| -> range: +0.069 (p .20) -> NULL.
- **A3** indirect-share strength -> return: -0.039 (p .47) -> NULL.
- **A4** |s2| -> range: +0.068 (p .21) -> NULL.
- Holm .81-.92.
- Trade sign(s), 13:01->15:59: net +6.8 pt (p .35), halves -2.4 / +15.7 -> fails the selection bar (negative in 2020-22). Tercile means (weak/mid/strong): -21.6/-20.2/-3.1 (2020-22) and -9.4/+8.3/+45.3 (2023-25). Suggestive ordering, but not significant.
- **Descriptive, and the real finding:** strength vs the 12:59->13:01 MNQ move rho **+0.149 (p .006)**. MNQ does respond to auction demand in the direction the mechanism predicts, but within the first minute; nothing measurable is left for the afternoon.
- Classification:
  - afternoon trade: NULL;
  - immediate reaction: real but EXECUTION-LIMITED / DATA-LIMITED. Capturing it needs sub-minute (tick) execution at 13:00:0x, and a 1-minute bar cannot show whether any of it is catchable after a realistic latency.
- S3 not spent (nothing selected).
