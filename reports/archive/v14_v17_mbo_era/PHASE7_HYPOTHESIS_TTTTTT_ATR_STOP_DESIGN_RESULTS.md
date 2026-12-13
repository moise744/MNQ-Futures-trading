# MNQ Phase 7 — Hypothesis TTTTTT ATR Stop-Loss Design: Results

**Genuine downgrade on BOTH blocks — the no-stop (fixed 10-day time exit) design remains the better one.**
Reported honestly, not softened, per the pre-registration's own explicit "could help, hurt, or make no
difference" framing.

## Result

| Block | Design | n | Win rate | Mean net (pt) | Sharpe-like | Max DD (pt) | Stop rate |
|---|---|---|---|---|---|---|---|
| Dev 2020-2023 | No stop | 57 | 66.7% | +125.32 | 0.218 | −3,224.00 | 0.0% |
| Dev 2020-2023 | 1.5×ATR(20) stop | 57 | 50.9% | +86.43 | 0.175 | −2,550.34 | 42.1% |
| Validation 2024 | No stop | 11 | 90.9% | +354.39 | 1.587 | −196.75 | 0.0% |
| Validation 2024 | 1.5×ATR(20) stop | 11 | 63.6% | +132.38 | 0.299 | −812.73 | 36.4% |

(MEDIUM cost tier shown; all three cost tiers move together, cost is not the driver of this result.)

**Dev block**: the stop does reduce max drawdown (−3,224 → −2,550, a real ~21% improvement) — but at the cost
of a much larger drop in win rate (66.7%→50.9%) and mean return (+125.32→+86.43, a ~31% reduction). The
stop-hit rate (42.1%) shows it triggers on nearly half of all trades.

**Validation block, the more decisive and surprising result**: the stop makes drawdown **worse**, not better
(−196.75 → −812.73, roughly 4× larger) — the opposite of what a protective stop is supposed to do — while
also cutting win rate (90.9%→63.6%) and mean return (+354.39→+132.38) sharply. This is not a "trim the tail,
keep the edge" pattern; it is a straightforward downgrade on every dimension that matters.

## Interpretation

The insider-flow signal's own edge appears to depend on riding out interim, mid-hold drawdowns rather than
being protected from them — trades that experience a temporary adverse move partway through the 10-day hold
frequently recover by day 10, and cutting them off early at a standard ATR-based stop gives up exactly the
recovery that makes the underlying signal work. This echoes a pattern already documented elsewhere in this
project for other MNQ signals (premature exits or early stops cutting off a thesis that needed the full
holding period to play out) — a genuinely informative, if negative, execution-layer finding, not merely an
absence of result.

**Practical conclusion**: for TTTTTT specifically, the already-published no-stop, fixed-time-exit design
remains the better-performing choice of the two tested. This does not mean no risk management is possible —
only that this specific, standard technique (a 1.5×ATR(20) hard stop) is the wrong tool for this signal. A
genuinely different risk-management idea (e.g., a wider stop, a partial-position scale-out, or a maximum
adverse-excursion cap rather than a hard stop) would be a legitimate, distinct future candidate — not pursued
in this same pass, per RESEARCH_RULES.md 0.7's discipline against tuning a parameter after seeing an unfavorable
result.

## What does not change

TTTTTT's own frozen ★ SUPPORTED ★ Discovery-phase disposition (the raw correlation finding) is entirely
unaffected — this tested only a downstream execution-layer overlay, never the underlying signal itself
(RESEARCH_RULES.md 0.20's Discovery/Validation separation). Not logged against the variant budget (Stage 2 execution
research, RESEARCH_RULES.md 0.14). **MNQ variant budget unchanged: 180 of 185 used, 5 remaining.**
