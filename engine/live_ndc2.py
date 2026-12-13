"""NDC2 live decision function (MARGINAL candidate, v22.491, paper-only): after a completed RTH day that closed below the previous RTH close AND whose RTH range >= 1.2 x the mean of the
last 20 RTH daily ranges (including that day), go long at the 10:00 ET bar close of the NEXT RTH session and exit at that session's last RTH close. No stop (stops hurt, v22.491). Cost 1.5pt.
Status: NOT registered, no variant budget; frozen definition; decision layer only."""
from __future__ import annotations
from typing import Sequence
RANGE_MULT = 1.2
ATR_DAYS = 20
COST_POINTS = 1.5
POINT_VALUE_USD = 2.0


def ndc2_signal(closes: Sequence[float], ranges: Sequence[float]) -> bool:
    """`closes`, `ranges`: RTH daily close and (high-low) series ending with the just-completed day (oldest first, >= 21 closes / 20 ranges needed)."""
    if len(closes) < 2 or len(ranges) < ATR_DAYS:
        return False
    atr = sum(ranges[-ATR_DAYS:]) / ATR_DAYS
    return bool(closes[-1] < closes[-2] and ranges[-1] >= RANGE_MULT * atr)


def net_usd(entry: float, exit_: float, contracts: int = 1) -> float:
    return ((exit_ - entry) - COST_POINTS) * POINT_VALUE_USD * contracts
