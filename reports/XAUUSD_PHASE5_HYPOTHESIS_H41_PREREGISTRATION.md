# XAU/USD Phase 5 — Hypothesis H41 Pre-Registration: Extreme Producer/Merchant (Commercial) Positioning vs. Forward Gold Returns

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/xauusd_phase5_h41_commercial_positioning.py` is run.

## 1. Novelty check

Full-text search confirms genuinely untested: H26/H34 both used the CFTC Disaggregated COT report's **Managed
Money** category exclusively (extreme level, H26; extreme week-over-week change, H34 — both FALSIFIED). The
**Producer/Merchant/Processor/User** category ("commercial hedgers" — primarily gold miners hedging future
production and bullion dealers hedging physical inventory) has never been isolated, despite being available in
the same already-downloaded raw CFTC archives (`data/cot_gold/fut_disagg_txt_*.zip`) — this requires re-parsing
those archives for a different column set, not a new data acquisition (RESEARCH_RULES.md 0.18 does not apply; no new
source needed).

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6) — no direction presupposed

Two genuinely competing, well-established framings in the futures-positioning literature, stated honestly
rather than picking one: (a) **informed/contrarian framing** — commercials are argued to be the "smart money,"
economically motivated to hedge more heavily (net short) when prices are elevated and less when depressed;
extreme commercial net-short positioning at price highs is sometimes read as a bearish signal presaging
reversion, extreme net-long as bullish; (b) **pure-hedging-pressure framing** (Keynes/Hicks normal
backwardation theory) — commercial positioning simply reflects physical hedging need, uncorrelated with any
forward-looking market view, and should show no predictive relationship at all. Because these frameworks
predict opposite outcomes (a real relationship vs. none), this hypothesis is genuinely undirected — matching the
same discipline already applied to H41's sibling candidates this session (Hypothesis DDD/EEE for MNQ). Named
loser, under framing (a): momentum-chasing speculative flow on the opposite side of informed commercial hedging.

## 3. Construction, fixed in advance

- **Data extraction**: extends `scripts/build_gold_cot_dataset.py`'s own proven parsing logic (same raw
  archives, same market-name matching, same date-column handling) to additionally keep
  `Prod_Merc_Positions_Long_All` / `Prod_Merc_Positions_Short_All`. Output: a new file,
  `data/cot_gold/gold_cot_commercial_2010_2018.csv` (does not modify or overwrite H26/H34's own existing
  output).
- **`net_commercial[t]`** = `Prod_Merc_Positions_Long_All − Prod_Merc_Positions_Short_All`.
- **`extreme_pctile[t]`** = the percentile rank of `net_commercial[t]` within a trailing **104-week** (2-year)
  rolling window — reusing H26's own exact, already-established convention verbatim, not a new parameter.
- **Event**: weeks where `extreme_pctile` is **≥80th or ≤20th percentile** (H26's own exact threshold), tested
  as two separate groups (matching H26/H34's own two-sided convention).
- **Target**: gold's close at the *immediately following* COT report date minus its close at the extreme week's
  own report date — H26's own exact one-week-forward convention, reused verbatim for direct comparability.

## 4. Statistical test

- `block_bootstrap_mean` on forward returns within each extreme group (top-decile net-short, top-decile
  net-long), block_size sized to the report's own weekly cadence, n_bootstrap=5000, seed=0.
- **Decision rule, fixed, undirected**: each group independently assessed; SUPPORTED for a given group iff
  `p < 0.05` (in whichever direction that group's own data shows) — reported honestly regardless of which
  framing (informed-contrarian vs. no-relationship) the result matches.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Positioning/institutional-execution mechanism, weekly report cadence, monthly-scale forward horizon — matches
RESEARCH_RULES.md 0.16's own "institutional execution" row, identical justification to H26/H34.

## 6. Variant budget

XAU/USD trial 41 of the 50-trial budget (10 remaining before this trial; 9 after). Logged via `log_trial()`
regardless of outcome.
