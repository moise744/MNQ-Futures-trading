# Evidence-Gathering: Kevin Davey's Entry #6 "Percent Ranker" — Decisive, Large-Sample Rejection

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `books/entry-and-exit-
confessions-of-a-champion-trader-...pdf`, Entry #6, extracted verbatim (p.35-36). TradeStation code:
`xbars=25; Value1=percentile(.25,close,xbars); Value2=percentile(.75,close,xbars); If ADX(14)>20 AND
ADX(14)<30 AND close<Value1 then sellshort next bar; If ADX(14)>20 AND ADX(14)<30 AND close>Value2 then buy
next bar.`

## Correction to this project's own prior characterization

`PHASE1_ENTRYEXIT_NOTES.md`'s original summary called this a "mean-reversion...fade extremes" entry — reading
the actual code shows the opposite: shorting when price is BELOW its own recent 25th percentile (already weak)
and buying when price is ABOVE its own recent 75th percentile (already strong) is a percentile-based
**breakout/momentum** construction, not a fade. The book's own "Plain English Code" confirms this exactly.
Corrected here rather than silently carried forward.

## Construction

Genuinely distinct from every already-tested MNQ breakout/momentum construction: a rolling PERCENTILE-of-close
threshold over a 25-bar window (not a simple N-bar high/low, unlike Rocket/Dumpster-Fire, ORB, and Entry #37),
restricted to a specific MIDDLE ADX band (20-30, excluding both flat/choppy and strongly-trending conditions —
distinct from every already-tested ADX filter, which used ADX>25 "trending" or ADX<20 "choppy" separately,
never a middle band excluding both extremes). Tested at 1-minute RTH resolution (no daily-only markers in the
source code, matching this session's own established convention for this book's other resolution-ambiguous
entries). Neutral bar-derived stop + symmetric 1:1 target, same convention as this round's other candidates.

## Result

`scripts/percent_ranker_evidence_gathering.py`, self-tested. Dev block 2020-2023: **n=29,976 trades — the
second-largest sample this session has produced** (after "Where You At?"'s 127,151). Mean=**-0.27pt**,
**p=0.0000**, win rate 45.1% — decisively WRONG-signed, consistent across both directions (long -0.18pt/45.7%,
short -0.38pt/44.4%) and 3 of 4 dev years individually significant (2020/2021/2022 all p<0.03, all negative;
2023 weaker but still negative, p=0.12).

## Interpretation

A fourth, large-sample confirmation this session of the same broad pattern: percentile/breakout-style momentum
constructions on MNQ's 1-minute data consistently fail, often decisively wrong-signed — joining Rocket/Dumpster
Fire (null, ≈breakeven), Rising-cross higher-low (null, below breakeven), and Entry #37's own momentum
direction (wrong-signed, p=0.0012). Combined with "Where You At?"'s own decisive rejection of the mirror-image
mean-reversion claim, MNQ's own 1-minute price action at this granularity appears to reward neither a pure
momentum/breakout read nor a pure mean-reversion read of short-term extremes — whatever genuine structure
exists is evidently more conditional/nuanced than either simple framing captures.

## Disposition

Closed, decisively. **MNQ variant budget unaffected: 190 of 205 used, 15 remaining.**
