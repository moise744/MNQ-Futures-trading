"""MNQ_MDEHV1 live decision engine (causal version, verified v22.479): multi-day extreme-move reversal, HIGH-volume conditioned, 3-session hold.

Once per completed RTH day t, `on_daily_bar(day, rth_close, rth_volume)`:
  window_sum = 3-day sum of daily log returns; z = window_sum / trailing-60-day std of window_sum (shifted 1, ddof=1);
  EXTREME if z <= q10 or z >= q90 of the EXPANDING history of z through t-1 (min 250 z values);
  HIGH-VOLUME if vol_z_t >= the 2/3-quantile of vol_z among PAST extreme events only (min 15 past events),
    vol_z = (3-day volume sum - trailing-60 mean) / trailing-60 std of that sum (both shifted 1);
  signal = FADE the move: direction = -sign(z), entry at today's RTH close, exit at the RTH close 3 sessions later, no stop (v22.321: none helps), cost 1.5pt.
No look-ahead: every threshold uses data through t-1 (verified against the research script `mnq_mdehv1_causal_threshold_verification.py`).
STATUS: PROMISING/EXPLORATORY (Trial #3), causal expectation ~ +92pt/trade (pooled p .09), no live/paper record; Stage 3 is the owner's call."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Optional

import numpy as np
import pandas as pd

WINDOW = 3
ZWIN = 60
ZMIN_HIST = 250
MIN_PAST_EVENTS = 15
HOLD_SESSIONS = 3
COST_POINTS = 1.5
POINT_VALUE_USD = 2.0


@dataclass
class Signal:
    day: date
    direction: int          # +1 long, -1 short (the FADE direction)
    z: float
    vol_z: float
    entry_ref: float        # RTH close of the signal day
    exit_after_sessions: int = HOLD_SESSIONS


class MDEHV1Engine:
    def __init__(self):
        self.days: list = []
        self.close: list = []
        self.vol: list = []
        self.past_vz: list = []
        self._z_hist: list = []          # non-NaN z values BEFORE the current bar

    def on_daily_bar(self, day, rth_close: float, rth_volume: float) -> Optional[Signal]:
        self.days.append(day)
        self.close.append(float(rth_close))
        self.vol.append(float(rth_volume))
        c = pd.Series(self.close)
        lr = np.log(c).diff()
        ws = lr.rolling(WINDOW).sum()
        std = ws.rolling(ZWIN, min_periods=ZWIN).std().shift(1)
        z_all = ws / std
        v = pd.Series(self.vol)
        wv = v.rolling(WINDOW).sum()
        vz_all = (wv - wv.rolling(ZWIN, min_periods=ZWIN).mean().shift(1)) / wv.rolling(ZWIN, min_periods=ZWIN).std().shift(1)
        zt, vzt = z_all.iloc[-1], vz_all.iloc[-1]
        hist = self._z_hist
        sig = None
        if pd.notna(zt) and len(hist) >= ZMIN_HIST and pd.notna(vzt):
            q10, q90 = np.quantile(hist, 0.10), np.quantile(hist, 0.90)
            if zt <= q10 or zt >= q90:
                if len(self.past_vz) >= MIN_PAST_EVENTS and vzt >= np.quantile(self.past_vz, 2 / 3):
                    sig = Signal(day, int(-np.sign(zt)), float(zt), float(vzt), float(rth_close))
                self.past_vz.append(float(vzt))     # appended AFTER the decision
        if pd.notna(zt):
            self._z_hist.append(float(zt))          # the current z informs only FUTURE thresholds
        return sig


def net_usd(entry: float, exit_: float, direction: int, contracts: int = 1) -> float:
    return ((exit_ - entry) * direction - COST_POINTS) * POINT_VALUE_USD * contracts
