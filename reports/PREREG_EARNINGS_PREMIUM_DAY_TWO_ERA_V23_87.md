# PRE-REGISTRATION v23.87: mega-cap earnings-announcement premium -> the RTH session BEFORE the release, two-era

Written 2026-10-02 BEFORE computing. Literature: Frazzini & Lamont (2007), Savor & Wilson (2016): returns are higher ahead of / on scheduled earnings announcements, and the aggregate market earns more on heavy-announcement days. Staleness gate flagged (published effect). Novelty: earlier MNQ earnings tests (v22.510, v23.30) measured only the post-release reaction; the pre-release RTH session was never tested.

**Events.** SEC EDGAR 8-K item 2.02 acceptance times (owned, `data/sec_earnings_8k/`) for the SAME five names in both eras: AAPL, MSFT, AMZN, GOOGL, META. Event session = the last RTH session that closes before the acceptance time (AMC filing -> same day; BMO -> previous session). All releases are scheduled and announced weeks in advance, so the date is known before the session (PIT).

**Data.** S3 2012-19 Dukascopy USATECH CFD (broker quotes) and MNQ 2020-25. 2026 not loaded. S3 spent for this family.

**Tests.**
- E1 (primary): long RTH open -> 15:59 on event sessions, net (1.5 MNQ pt; 0.942 bp CFD) > 0.
- E2: event-session RTH return minus non-event sessions > 0.

**Pass (two-era):** E1 net > 0 in all four sub-periods (2012-15, 2016-19, 2020-22, 2023-25) and pooled one-sided p < .05 after Holm over E1 and E2.
