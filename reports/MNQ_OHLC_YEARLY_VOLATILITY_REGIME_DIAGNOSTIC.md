# OHLC-Based Technical Edge Discovery Program — Direct Diagnostic: Yearly Volatility Regime Characterization

**RESEARCH_RULES.md v19.21. Diagnostic work, not a directional-edge screen — a Question A (magnitude, Part I §6)
characterization, never treated as direction evidence on its own.** After six independent incidental findings
this session all pointed toward "2020 (or the broader 2020-2022 window) is an unusually volatile regime
responsible for this program's scattered development-block results," this diagnostic tests that claim directly
— computing each year's own realized volatility rather than continuing to re-discover the pattern incidentally.

## Construction

`scripts/mnq_yearly_volatility_regime_diagnostic.py`. RTH-only, pure OHLC. Four independent volatility measures
per year: daily RTH return standard deviation, mean daily high-low range as a percentage of the open, 1-minute
bar return standard deviation, and the single largest absolute daily move.

## Result — a real, but more complicated, picture than the working narrative suggested

| Year | N days | Daily ret std (bp) | Mean daily range % | 1-min bar ret std (bp) | Max \|daily ret\| % |
|---|---|---|---|---|---|
| 2020 | 259 | 104.3 | 1.583 | 8.17 | 4.18 |
| 2021 | 258 | 75.6 | 1.120 | 4.66 | 2.45 |
| 2022 | 258 | **136.5** | **1.947** | 7.75 | **5.36** |
| 2023 | 257 | 80.2 | 1.204 | 4.79 | 2.74 |
| 2024 | 259 | 82.4 | 1.181 | 5.19 | 3.52 |
| 2025 | 257 | 121.6 | 1.431 | **7.07** | **11.18** |

**Year-to-year volatility genuinely varies substantially** — roughly a 1.8x range in daily-return standard
deviation between the calmest year (2021, 75.6bp) and the most volatile (2022, 136.5bp) — confirming that real,
material regime differences exist across this sample, not merely apparent ones.

**But the specific pattern does not map cleanly onto the working narrative.** 2020 is indeed elevated relative
to 2021/2023/2024 across every measure, consistent with the six prior incidental findings that repeatedly
implicated 2020 specifically. **However, 2022 is more volatile than 2020 by every measure here** (daily std
136.5 vs. 104.3bp; mean range 1.947% vs. 1.583%; max daily move 5.36% vs. 4.18%) — yet none of this session's
six incidental year-by-year replications found 2022 to be the year individually carrying their own effect (the
swing-structure candidate and the overnight-return candidate both implicated 2020 specifically, not 2022; the
day-of-week Monday candidate implicated 2023). **2025 also shows a strikingly large single-day move (11.18%,
the largest in the entire sample)**, alongside elevated average volatility second only to 2022 — yet 2025 was
also not the year individually implicated in any of the six prior findings.

## Honest interpretation (Part VI communication standards)

**Established fact**: real, material year-to-year volatility differences exist in this sample — general
volatility level is not constant across 2020-2025. **What this diagnostic does NOT establish**: that volatility
level alone explains which specific year drives each individual incidental finding. If the working hypothesis
were simply "the single most volatile year each period carries the effect," 2022 (the single most volatile year
in the entire sample by three of four measures) should have shown up as the year individually driving
significance somewhere in this session's own six replications — it did not. **A more honest, refined working
hypothesis**: what may matter is not volatility *level* alone but the specific *character* of 2020's own price
action — a sharp, V-shaped crash-and-recovery (the COVID crash and its unusually fast rebound) — which is
qualitatively different from 2022's own slower, sustained bear-market grind or 2025's own apparent single-day
shock event, even though both of the latter register as "more volatile" by simple realized-volatility measures.
A crash-and-V-shaped-recovery is plausibly more likely to generate genuine short-term reversal/exhaustion
patterns (the specific mechanism named across most of this session's own screens) than a grinding decline or an
isolated single-day spike would.

## What this adds to the program's own record

This diagnostic partially confirms and partially complicates six prior incidental findings — a genuinely
valuable, honest scientific result in its own right. It moves the working account from an underspecified "2020
was unusually volatile" to a more precise, falsifiable, and appropriately humbler claim: **2020's own specific
crash-and-recovery price-action shape, not simply its volatility level, is the more likely candidate mechanism**
— a hypothesis that itself remains untested and would require its own purpose-built, pre-specified construction
(e.g. explicitly conditioning on realized skewness or a crash-then-recovery pattern classifier, not volatility
magnitude alone) to investigate further, rather than being assumed from this diagnostic alone.

## Next steps

- This diagnostic is not a directional-edge screen and consumes no further action on its own.
- A well-motivated next step, if pursued: a purpose-built test of the "crash-and-V-shaped-recovery" hypothesis
  specifically (e.g. a realized-skewness or drawdown-and-recovery-speed classifier), rather than continuing to
  condition on volatility magnitude alone, which this diagnostic shows is an incomplete explanation on its own.
