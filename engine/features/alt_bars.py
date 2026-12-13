"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.306+) --
Alternative-sampling directional discovery track for MNQ (owner-directed,
2026-09-10): does fixed 1-minute clock-time sampling hide directional OHLC
information that becomes visible when the market is sampled by activity
instead of time (Lopez de Prado's own information-arrival-rate argument,
AFML Ch. 2)?

DATA-SCOPE DISCLOSURE, checked before writing any bar-construction code
(Part II Sec II.3's own "verify data quality first" discipline): the
project's own canonical MNQ corpus (`data/ohlcv-1m/`, loaded via
`engine.corpus.load_continuous_front_month`) provides ONLY
open/high/low/close/volume per 1-minute bar -- there is no trade-count
("number of ticks") field, and MBO/order-book data (which WOULD carry a
genuine per-trade tick count) is explicitly excluded from this track's
own scope by the owner's own standing instruction. This means:

- VOLUME BARS: genuinely constructible from OHLCV alone (accumulate
  1-minute bars' own volume until a threshold is crossed) -- IMPLEMENTED.
- DOLLAR BARS: genuinely constructible the same way, using dollar volume
  (typical price x volume) -- IMPLEMENTED.
- TICK BARS (a bar closes after N individual trades): NOT genuinely
  constructible without a trade-count field -- doing so would require
  either (a) MBO data (out of scope) or (b) treating "N underlying
  1-minute bars" as a fake tick-bar, which is actually just a coarser
  TIME bar in disguise and would misrepresent the sampling scheme to
  anyone reading the results. Per Part I Sec 23, this is disclosed and
  classified BLOCKED for this environment, not forced into a misleading
  approximation.
- TICK-IMBALANCE BARS: the genuine AFML construction needs a signed
  trade-by-trade classification (Lee-Ready or similar, again MBO-tier).
  As a disclosed, reasonable proxy using only already-validated
  OHLC+volume-native infrastructure (Part II Sec II.8 reuse discipline),
  this module reuses the Bulk Volume Classification (BVC) approach
  already validated for VPIN (v22.160) -- each 1-minute bar's own volume
  is split into buy/sell via Phi(delta_price / sigma) -- and accumulates
  the resulting SIGNED VOLUME (not raw tick count) until the cumulative
  absolute imbalance crosses a threshold. This is explicitly labeled a
  "BVC-based volume-imbalance bar," not a literal tick-imbalance bar.

Causality discipline (Part II Sec II.10), applied throughout:
- Bars never span across an RTH day boundary (matches this program's own
  established RTH-day convention and keeps results compatible with the
  intraday-only final-deployment requirement, Part I Sec 2).
- Each constructed bar's own index/timestamp is the CLOSE time of its
  OWN LAST constituent 1-minute bar -- the earliest moment the bar is
  genuinely fully known.
- Every threshold (volume-bar size, dollar-bar size, imbalance-bar size)
  is computed from a TRAILING, already-known window only (a rolling
  causal average of recent daily activity) -- never calibrated using
  future information, and explicitly allowed to drift over time as
  MNQ's own traded volume has grown 2020-2025 (already documented via
  the clustering-ratio classifier, v22.1).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import norm


def _bvc_signed_volume(rth: pd.DataFrame) -> pd.Series:
    """Bulk Volume Classification signed volume per 1-minute bar, reused
    verbatim from the VPIN construction (v22.160): each bar's own volume
    is split into buy/sell via Phi(delta_close / sigma), sigma estimated
    from a trailing 20-bar rolling std of 1-minute close changes, causal
    (shifted by 1 so the current bar's own change never contaminates its
    own sigma estimate)."""
    d_close = rth["close"].diff()
    sigma = d_close.rolling(20, min_periods=20).std().shift(1)
    z = (d_close / sigma).clip(-8, 8)
    buy_frac = norm.cdf(z.fillna(0))
    signed_vol = rth["volume"] * (2 * buy_frac - 1)
    signed_vol[sigma.isna()] = np.nan
    return signed_vol


def _accumulate_bars(rth: pd.DataFrame, metric: pd.Series, threshold: pd.Series,
                      signed: bool = False) -> pd.DataFrame:
    """Generic causal accumulator: walks 1-minute bars in order, resets at
    each RTH-day boundary, and closes a new alt-bar whenever the running
    cumulative |metric| (or metric, if not signed) meets or exceeds that
    day's own trailing threshold. threshold is a per-bar Series (already
    causal, e.g. a daily value broadcast to every bar of that day).

    Vectorized with numpy arrays per day (not per-row pandas .loc lookups)
    for tractable runtime over the full ~880k-RTH-bar corpus."""
    trade_dates = rth.index.date
    opens = rth["open"].to_numpy()
    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    closes = rth["close"].to_numpy()
    vols = rth["volume"].to_numpy()
    m = metric.to_numpy()
    thr = threshold.to_numpy()
    ts = rth.index.to_numpy()

    out_start, out_end, out_o, out_h, out_l, out_c, out_v, out_n = ([] for _ in range(8))

    day_boundaries = np.flatnonzero(np.r_[True, trade_dates[1:] != trade_dates[:-1], True])
    for d0, d1 in zip(day_boundaries[:-1], day_boundaries[1:]):
        cum = 0.0
        o = h = l = c = None
        vol_sum = 0.0
        start_ts = None
        n_bars = 0
        for i in range(d0, d1):
            mv = m[i]
            th = thr[i]
            if np.isnan(mv) or np.isnan(th) or th <= 0:
                continue
            if o is None:
                o = opens[i]
                h = highs[i]
                l = lows[i]
                start_ts = ts[i]
            else:
                if highs[i] > h:
                    h = highs[i]
                if lows[i] < l:
                    l = lows[i]
            c = closes[i]
            vol_sum += vols[i]
            n_bars += 1
            cum += abs(mv) if signed else mv
            if cum >= th:
                out_start.append(start_ts)
                out_end.append(ts[i])
                out_o.append(o)
                out_h.append(h)
                out_l.append(l)
                out_c.append(c)
                out_v.append(vol_sum)
                out_n.append(n_bars)
                cum = 0.0
                o = h = l = c = None
                vol_sum = 0.0
                n_bars = 0
        # any partial bar at day-end is discarded (never carried across days --
        # this is a deliberate, disclosed choice: a genuinely partial bar at
        # session close reflects the day simply running out of activity before
        # reaching threshold, not a real event, and carrying it forward would
        # violate the no-cross-day-contamination convention)

    df = pd.DataFrame({"start": out_start, "end": out_end, "open": out_o, "high": out_h,
                        "low": out_l, "close": out_c, "volume": out_v, "n_source_bars": out_n})
    if len(df):
        df = df.set_index(pd.DatetimeIndex(df["end"], name="ts_event"))
    return df


def _causal_daily_threshold(rth: pd.DataFrame, daily_metric_sum: pd.Series,
                             window_days: int, target_bars_per_day: float) -> pd.Series:
    """Trailing rolling average of a daily total (volume, dollar volume,
    or absolute BVC imbalance), shifted by 1 day so today's own threshold
    never uses today's own not-yet-known activity, divided by the target
    bar count to give a per-bar accumulation threshold. Broadcast back to
    every 1-minute bar of the corresponding day for use by the accumulator."""
    trailing = daily_metric_sum.rolling(window_days, min_periods=window_days).mean().shift(1)
    per_bar_threshold = trailing / target_bars_per_day
    day_index = rth.index.normalize() if rth.index.tz is None else pd.Series(rth.index.date, index=rth.index)
    trade_dates = pd.Series(rth.index.date, index=rth.index)
    thr_by_date = per_bar_threshold.reindex(trade_dates.unique())
    return trade_dates.map(thr_by_date)


def build_volume_bars(rth: pd.DataFrame, window_days: int = 20, target_bars_per_day: float = 60.0) -> pd.DataFrame:
    """Causal volume bars: threshold = trailing `window_days`-day average
    total daily RTH volume / target_bars_per_day, broadcast per-day."""
    daily_vol = rth.groupby(rth.index.date)["volume"].sum()
    daily_vol.index = pd.to_datetime(daily_vol.index)
    threshold = _causal_daily_threshold(rth, daily_vol, window_days, target_bars_per_day)
    return _accumulate_bars(rth, rth["volume"], threshold, signed=False)


def build_dollar_bars(rth: pd.DataFrame, window_days: int = 20, target_bars_per_day: float = 60.0) -> pd.DataFrame:
    """Causal dollar bars: threshold = trailing average total daily dollar
    volume (typical price x volume) / target_bars_per_day."""
    typical = (rth["high"] + rth["low"] + rth["close"]) / 3
    dollar_vol = typical * rth["volume"]
    daily_dollar = dollar_vol.groupby(rth.index.date).sum()
    daily_dollar.index = pd.to_datetime(daily_dollar.index)
    threshold = _causal_daily_threshold(rth, daily_dollar, window_days, target_bars_per_day)
    return _accumulate_bars(rth, dollar_vol, threshold, signed=False)


def build_bvc_imbalance_bars(rth: pd.DataFrame, window_days: int = 20, target_bars_per_day: float = 60.0) -> pd.DataFrame:
    """Causal BVC-based volume-imbalance bars (disclosed proxy for a
    genuine tick-imbalance bar, see module docstring): threshold = trailing
    average total daily absolute BVC-signed-volume imbalance /
    target_bars_per_day; a bar closes when cumulative |signed volume|
    crosses that threshold."""
    signed_vol = _bvc_signed_volume(rth)
    daily_abs_imb = signed_vol.abs().groupby(rth.index.date).sum()
    daily_abs_imb.index = pd.to_datetime(daily_abs_imb.index)
    threshold = _causal_daily_threshold(rth, daily_abs_imb, window_days, target_bars_per_day)
    bars = _accumulate_bars(rth, signed_vol, threshold, signed=True)
    return bars
