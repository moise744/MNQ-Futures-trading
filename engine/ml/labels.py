"""Dollar-risk triple-barrier labels (RESEARCH_RULES.md §36.6).

All prices are mirrored so every trade is a long. Entry at the OPEN of bar `e` (the bar after
the decision bar). Stop = entry * (1 - stop_bp/1e4); target = entry * (1 + k*stop_bp/1e4);
time barrier = close of bar `end`. Barriers are checked from bar e onward on each bar's low/high;
if one bar touches both, the STOP counts first (conservative). A bar that opens beyond a barrier
fills at its open (gap-through). Net R = (exit - entry)/(entry*stop_bp/1e4) - cost_bp/stop_bp.
"""
from __future__ import annotations

import numpy as np
from numba import njit

STOP, TARGET, TIME = 0, 1, 2


@njit(cache=True)
def _label_one(o, h, l, c, e, side, stop_bp, k, end):
    if side > 0:
        O, H, L = o, h, l
        cl = c
    else:
        O, H, L = -o, -l, -h
        cl = -c
    entry = O[e]
    risk = abs(entry) * stop_bp / 1e4
    stop = entry - risk
    tgt = entry + k * risk
    for j in range(e, end + 1):
        if L[j] <= stop:
            px = O[j] if (j > e and O[j] < stop) else stop
            return (px - entry) / risk, j, STOP
        if H[j] >= tgt:
            px = O[j] if (j > e and O[j] > tgt) else tgt
            return (px - entry) / risk, j, TARGET
    return (cl[end] - entry) / risk, end, TIME


def label_events(sessions: dict, events, stop_bp: float, k: float, cost_bp: float, end: int = 389):
    """events: iterable of (day, entry_bar, side). Returns arrays gross_R, net_R, exit_bar, reason."""
    n = len(events)
    gR = np.empty(n); xb = np.empty(n, np.int64); why = np.empty(n, np.int64)
    for i, (d, e, s) in enumerate(events):
        o, h, l, c = sessions[d]
        gR[i], xb[i], why[i] = _label_one(o, h, l, c, int(e), float(s), stop_bp, k, end)
    return gR, gR - cost_bp / stop_bp, xb, why
