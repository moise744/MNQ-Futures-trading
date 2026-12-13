# Data-quality report (created v23.0, 2026-09-30): known facts and open checks

| Dataset | Verified | Known issues | Open checks |
|---|---|---|---|
| Databento MNQ 1-min 2020-2025 | Roll-adjusted continuity; RTH sessions ≥380 bars used; DST via tz library | Pre-mid-2021 CME 16:15-16:30 halt; early-close days excluded by the ≥380-bar rule | Formal duplicate/bad-tick scan per year |
| MNQ 2026 Jan-May (MBO-reconstructed) | Continuity vs 2025-12-31 close; volume level vs 2025 | Rolls not adjusted (5 days >1.5% gap excluded in replays); some timestamps may carry tz quirks (10:xx ET stamps seen inside an overnight window, v22.533) | Audit timezone of the `minute` field around DST changes |
| Dukascopy USA500 2020-26 | Level check (5,109.5 at 09:30 on 2024-03-05); 1-min corr with MNQ 0.925; no 1-min lead | ~22% zero-volume minutes (off-hours) | — |
| Dukascopy USATECH 2012-19 | 2,087 full RTH sessions | Flat after 16:00 (84.5% of minutes) | Compare RTH returns with the NDX cash index |
| Dukascopy stock CFDs | AAPL/GOOGL price scale (÷1000) verified on 2024-03-05 | Throttled downloads (503s); failed days not saved and are retried | Coverage count per year once complete |
| investing.com calendar | Time offset ET+5 inferred (13:30 = 08:30 ET) | Not point-in-time for values | Reconstruct first-print values before surprise studies |
| SEC 8-K | Acceptance hours cluster 16:00-16:35 for AMC | GOOGL pre-2015 under Google Inc. CIK 1288776 | — |
| GDPNow archive (2014-2026) | 1,871 nowcast rows, 49 BEA advance estimates; dates parsed | Archive holds update DATES not times (conservative next-session rule); the advance-estimate column is placed beside earlier rows (lookahead trap, handled by separate items) | Verify intraday posting times if a same-day use is ever needed |
