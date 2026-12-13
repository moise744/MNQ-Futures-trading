# XAUUSD_ARLB1 on COMEX Gold Futures (GC=F) — Pilot Check, Not a Validation

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.165)
**Status:** Diagnostic pilot, explicitly NOT a hypothesis test and NOT logged against any variant budget. Does not alter `XAUUSD_ARLB1`'s own classification (PROMISING/EXPLORATORY, spot XAU/USD only).

## 1. Why this exists, and its real limitation stated up front

The Earn2Trade deployment deep-check (v22.158) found `XAUUSD_ARLB1` cannot be deployed as specified because Earn2Trade trades COMEX gold futures (GC/MGC) only, never spot/forex — and the mechanism was built entirely on spot XAU/USD (Dukascopy). A genuine, rigorous re-validation on GC/MGC futures — matching this program's own established bar (two-gate, multi-year replication, CPCV) — would require historical intraday futures data via Databento. **No Databento credentials are available in this environment** — a real, disclosed, standing limitation of this project (already noted repeatedly for MBO coverage extension, RESEARCH_RULES.md §3/§21.2). This is not a gap that can be closed with more effort right now; it requires external account access this environment does not have.

**What this pilot does instead**: Yahoo Finance's public chart API (no authentication required) serves `GC=F` (COMEX Gold futures, continuous front-month — verified via the response's own metadata: `symbol=GC=F`, `exchangeName=COMEX`, `instrumentType=FUTURE`) at 5-minute resolution, but only for the trailing ~60 calendar days. This is an order of magnitude too short for a real test (the original study used 982–952 events per 3-year block; this pilot has 49 total events) — but it costs nothing to check whether the sign and rough shape are even directionally consistent with the spot finding, before deciding whether a full re-validation is worth pursuing once better data access exists.

## 2. Result

`scripts/gc_futures_arlb1_pilot_check.py`. Identical frozen Asian-range/London-breakout-fade construction (v22.67-69) applied to 13,575 5-minute GC=F bars (2026-06-28 to 2026-09-04), 49 breakout events (24 up, 25 down).

| Horizon | n | mean fade return | p | Result |
|---|---|---|---|---|
| 15m | 49 | +0.000276 | 0.1257 | Fade loses (opposite sign) |
| 30m | 49 | −0.000563 | 0.2671 | Fade wins (matches spot finding) |
| 60m | 49 | −0.000464 | 0.4158 | Fade wins (matches spot finding) |

At the study's own primary horizon (60 minutes), the sign matches the spot XAU/USD finding (the fade is profitable, on average) — but nowhere close to significant on n=49, and the shorter 15-minute horizon shows the opposite sign. **This is mixed, inconclusive, and explicitly should not be read as either confirming or rejecting anything.**

## 3. Honest interpretation

A null, wrong-signed, or mixed result on a 49-event, 60-day pilot carries essentially no evidentiary weight either way — it is not a substitute for the real test. What this pilot does establish: (1) GC=F futures data is genuinely obtainable, free, without Databento, at least for a short recent window, confirming a full study is *possible* in principle if/when a longer history becomes accessible (via Databento credentials, a paid data vendor, or accumulating Yahoo Finance's own short window over time); (2) the primary 60-minute horizon's sign is directionally consistent with the spot finding, a mildly encouraging (not remotely conclusive) early read that does not rule out pursuing the real validation later.

**No classification change for `XAUUSD_ARLB1`. No new hypothesis registered. This does not resolve the Earn2Trade deployment blocker** — that requires the real multi-year study, which remains blocked on data access, not on effort or interest.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — a diagnostic pilot, not a hypothesis test.
