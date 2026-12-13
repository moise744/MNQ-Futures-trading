# Evidence-Gathering: "Rocket"/"Dumpster Fire" Multi-Timeframe Trend Filter + Breakout Trigger — Clean Null

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `reports/
FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` (Boris Schlossberg, demonstrated live on NASDAQ specifically,
RESEARCH_RULES.md §0.25-authorized source). Confirmed genuinely distinct from every already-closed construction in
this project's own history (Bollinger-band family, the slope/acceleration family/Hypothesis UUUU, the
efficiency-ratio family/Hypotheses OOOO/PPPP) — the defining feature here is a genuine multi-timeframe trend
filter (hourly-chart trend gates a 1-minute breakout trigger), which none of those already-closed
constructions used.

## Construction (precisely as stated in the source)

Hourly trend filter: most recently completed hourly bar's close vs. its own trailing 8-period hourly SMA
(the exact hourly-trend rule is not stated in the source; using the same 8-period-SMA convention as the
1-minute trigger, rather than an unrelated invented parameter, is the disclosed, non-tuned interpretive
choice). 1-minute trigger ("rocket"=bullish, "dumpster fire"=bearish): a bar closing ≥7 basis points from its
own trailing 8-period 1-minute SMA — the source's own explicit, stated-with-rationale threshold. Only
trigger bars aligned with the current hourly trend are traded; entry at the trigger bar's own close
(closed-candle confirmation). Stop/target (NASDAQ-specific, the source's own more precisely-quantified
telling): 15-point target, 20-point stop (breakeven win rate 57.1%).

## Result

`scripts/rocket_dumpster_fire_evidence_gathering.py`, self-tested (a real bug in the self-test's own synthetic
hourly-lookup timestamp was caught and fixed before trusting anything — the production `build_trades` logic
was correct throughout). Dev block 2020-2023, genuinely sequential trade construction: **n=20,037 trades**,
mean P&L=+0.0098pt (essentially exactly zero), **win rate=56.8%** — landing almost exactly at the
reward:risk-implied breakeven of 57.1%, the textbook signature of a construction with no genuine directional
edge once its own stated risk parameters are applied. t-test p=0.936. Consistent null across both directions
(rocket +0.036pt/56.8%, dumpster fire -0.011pt/56.8%) and all four dev years (none individually significant,
p ranging 0.36-0.99).

## Disposition

A clean, decisive, well-powered null (n=20,037, the largest sample of any construction checked this session).
Not escalated to a formal trial — no reasonable expectation validation would differ. Closes this candidate
from the Kathy Lien corpus. **MNQ variant budget unaffected: 190 of 205 used, 15 remaining.**
