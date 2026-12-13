"""Live, causally-implementable decision engine for H_S (Value-Area Breakdown Reversion)
under the CALIBRATED HYBRID risk design adopted at RESEARCH_RULES.md v22.423-426:

  entry signal   : unchanged H_S -- a completed trading day CLOSES below the PRIOR day's value-area
                   low (VAL), at least MIN_GAP trading days after the previous raw signal.
  skip rule      : skip the signal if causal_vol >= FROZEN_EXTREME_THRESHOLD (90th percentile of
                   causal_vol among 2020's own signals, frozen; never re-estimated).
  sizing         : size multiplier = FROZEN_MEAN_VOL / causal_vol (continuous inverse-vol).
  initial stop   : entry close - 2.0 x ATR(14).
  trailing stop  : once running favorable excursion >= 1.0 x ATR, stop = max(stop, entry_close,
                   running_peak_high - 1.0 x ATR); never loosens.
  time exit      : close of the 5th trading day after entry.

ONE decision function (Part II Sec II.10): `HSHybridEngine.on_daily_bar` is what a live loop calls
once per COMPLETED trading day; `tests/test_live_hs_hybrid_parity.py` feeds it the identical daily
rows the research scripts use and asserts it reproduces the research trade list EXACTLY (dates,
prices, P&L).  Daily rows come from `minute_to_daily_rows`, a thin wrapper over the research
construction `build_corrected_ohlc_profile` (single source of truth for the CME trading-date
rollover, holiday merging and value-area computation).

DISCLOSED LIMITS (engineering judgment, not evidence):
  * FROZEN_MEAN_VOL only rescales position size uniformly (mean of causal_vol over all research
    signals through 2025-12); it is a size constant, not an edge parameter.  Live sizing must round
    to whole contracts (`contracts_for`), which the fractional backtest does not.
  * The research simulation fills the stop exactly at the stop price and the entry/exit exactly at
    the daily close.  Live fills will differ (gap through stop, close-auction slippage, costs).
  * This module does not model costs or slippage; it is the DECISION layer only.
  * H_S is a legacy live strategy; the hybrid risk design is recommended, not owner-adopted, and
    has not been formally pre-registered (no variant-budget ledger applies).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import List, Optional

import numpy as np

# --- frozen research constants (verified equal to the research scripts by the parity tests) ---
MIN_GAP = 5
ATR_PERIOD = 14
ATR_MULTIPLE = 2.0
VOL_WINDOW = 20
VOL_ROLL_QUANTILE_WINDOW = 120
HOLD_BARS = 5
ARM_THRESHOLD = 1.0
TRAIL_DIST = 1.0
POINT_VALUE_USD = 2.0            # MNQ: $2 per index point per contract
FROZEN_EXTREME_THRESHOLD = 227.2644471663717   # 90th pct of causal_vol among 2020-only signals
FROZEN_MEAN_VOL = 200.0024199371005            # mean causal_vol over all research signals 2020-2025
# first index at which the research pipeline has every required feature (20 diffs + 120-day median window)
WARMUP_IDX = VOL_WINDOW + 1 + VOL_ROLL_QUANTILE_WINDOW


@dataclass(frozen=True)
class DailyBar:
    date: date
    val: float      # value-area low of this trading day (from its own completed session)
    close: float
    high: float
    low: float


@dataclass(frozen=True)
class Action:
    kind: str                 # "ENTER" | "STOP_UPDATE" | "EXIT"
    date: date
    price: float              # ENTER: entry close; EXIT: exit price; STOP_UPDATE: new stop level
    stop: Optional[float] = None
    size_mult: Optional[float] = None
    reason: str = ""          # EXIT: "stop" | "time"
    entry_date: Optional[date] = None


@dataclass
class _Position:
    entry_idx: int
    entry_date: date
    entry_close: float
    atr: float
    stop: float
    size_mult: float
    peak_high: float
    armed: bool = False


def contracts_for(size_mult: float, base_contracts: int) -> int:
    """Whole-contract sizing for live use (the research simulation is fractional)."""
    return max(0, int(round(base_contracts * size_mult)))


class HSHybridEngine:
    """Feed COMPLETED trading-day bars in chronological order via `on_daily_bar`.
    Returns the actions to take at that day's close (exits are emitted before entries)."""

    def __init__(self, extreme_threshold: float = FROZEN_EXTREME_THRESHOLD,
                 mean_vol: float = FROZEN_MEAN_VOL, first_trade_date: Optional[date] = None):
        self.extreme_threshold = extreme_threshold
        self.mean_vol = mean_vol
        self.first_trade_date = first_trade_date   # research backtest: 2021-01-01 (calibration year); live: None
        self.dates: List[date] = []
        self.vals: List[float] = []
        self.closes: List[float] = []
        self.highs: List[float] = []
        self.lows: List[float] = []
        self._tr: List[float] = []
        self._atr: List[float] = []
        self._last_raw_idx = -np.inf
        self.positions: List[_Position] = []

    # ---- features (incremental, causal) ----
    def _push(self, bar: DailyBar):
        i = len(self.closes)
        self.dates.append(bar.date); self.vals.append(bar.val)
        self.closes.append(bar.close); self.highs.append(bar.high); self.lows.append(bar.low)
        if i == 0:
            tr = bar.high - bar.low
        else:
            pc = self.closes[i - 1]
            tr = max(bar.high - bar.low, abs(bar.high - pc), abs(bar.low - pc))
        self._tr.append(tr)
        if i == ATR_PERIOD - 1:
            a = float(np.mean(self._tr[:ATR_PERIOD]))
        elif i >= ATR_PERIOD:
            a = (self._atr[i - 1] * (ATR_PERIOD - 1) + tr) / ATR_PERIOD
        else:
            a = float("nan")
        self._atr.append(a)
        return i

    def _causal_vol(self, i: int) -> float:
        """Sample std (ddof=1) of the VOL_WINDOW daily close changes ending at day i-1 (excludes today)."""
        j = i - 1
        if j < VOL_WINDOW:
            return float("nan")
        c = np.asarray(self.closes[j - VOL_WINDOW: j + 1])
        return float(np.std(np.diff(c), ddof=1))

    # ---- main entry point ----
    def on_daily_bar(self, bar: DailyBar) -> List[Action]:
        i = self._push(bar)
        actions: List[Action] = []
        # 1) manage open positions (research order: stop check against the ALREADY-FIXED stop first)
        still_open: List[_Position] = []
        for p in self.positions:
            offset = i - p.entry_idx
            if bar.low <= p.stop:
                actions.append(Action("EXIT", bar.date, p.stop, size_mult=p.size_mult, reason="stop", entry_date=p.entry_date))
                continue
            p.peak_high = max(p.peak_high, bar.high)
            if not p.armed and (p.peak_high - p.entry_close) >= ARM_THRESHOLD * p.atr:
                p.armed = True
            if offset >= HOLD_BARS:
                actions.append(Action("EXIT", bar.date, bar.close, size_mult=p.size_mult, reason="time", entry_date=p.entry_date))
                continue
            if p.armed:
                new_stop = max(p.stop, p.entry_close, p.peak_high - TRAIL_DIST * p.atr)
                if new_stop != p.stop:
                    p.stop = new_stop
                    actions.append(Action("STOP_UPDATE", bar.date, new_stop, stop=new_stop, entry_date=p.entry_date))
            still_open.append(p)
        self.positions = still_open
        # 2) raw H_S signal (MIN_GAP spacing consumed by every raw signal, exactly as the research selection does)
        if i >= 1 and bar.close < self.vals[i - 1] and (i - self._last_raw_idx) >= MIN_GAP:
            self._last_raw_idx = i
            atr = self._atr[i]
            cv = self._causal_vol(i)
            warmed = i >= WARMUP_IDX and not np.isnan(atr) and not np.isnan(cv)
            allowed = self.first_trade_date is None or bar.date >= self.first_trade_date
            if warmed and allowed and cv < self.extreme_threshold:
                mult = self.mean_vol / cv
                stop = bar.close - ATR_MULTIPLE * atr
                self.positions.append(_Position(i, bar.date, bar.close, atr, stop, mult, bar.close))
                actions.append(Action("ENTER", bar.date, bar.close, stop=stop, size_mult=mult))
        return actions


def minute_to_daily_rows(minute):
    """Completed-day rows (date, val, close, high, low) from 1-minute continuous front-month bars,
    via the research construction (single source of truth).  Pass only COMPLETED trading days."""
    from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
    prof = build_corrected_ohlc_profile(minute)
    return [DailyBar(r.date_only, float(r.val), float(r.close), float(r.high), float(r.low)) for r in prof.itertuples()]


def realized_pnl_usd(entry_close: float, exit_price: float, size_mult: float, contracts: Optional[int] = None) -> float:
    """P&L for one trade: fractional research units if contracts is None, else whole-contract live sizing."""
    q = size_mult if contracts is None else contracts
    return (exit_price - entry_close) * POINT_VALUE_USD * q
