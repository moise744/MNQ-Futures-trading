"""Fixed-Width Window Fractional Differencing (FFD), AFML Ch.5.

Standard returns (d=1) achieve stationarity but destroy nearly all memory
(correlation with the original price level collapses toward 0); raw prices
(d=0) preserve all memory but are non-stationary. FFD finds the minimum
differencing order d in (0,1) that achieves stationarity while preserving
as much memory (correlation with the original series) as possible.

Uses the FIXED-width window variant, not the expanding-window version --
AFML's own documented negative-drift artifact in the expanding-window
implementation is avoided by truncating weights once they fall below a
threshold and convolving with that fixed window throughout
(`PHASE1_KNOWLEDGE_MAP.md` candidate #13).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from numpy.lib.stride_tricks import sliding_window_view


def ffd_weights(d: float, threshold: float = 1e-5) -> np.ndarray:
    """w[0], w[1], ..., w[K] where w[0]=1 applies to the most recent
    observation and each subsequent weight applies to one step further in
    the past, truncated once |w[k]| < threshold."""
    w = [1.0]
    k = 1
    while True:
        w_k = -w[-1] * (d - k + 1) / k
        if abs(w_k) < threshold:
            break
        w.append(w_k)
        k += 1
    return np.array(w)


def frac_diff_ffd(series: pd.Series, d: float, threshold: float = 1e-5) -> pd.Series:
    """Apply FFD at order d to `series` (expected to be log prices, per
    AFML's own convention -- differencing log prices approximates
    differencing returns while keeping the operation well-defined for
    d values that don't correspond to a simple percent-change). Returns a
    series the same length as the input, with the first `width-1` entries
    NaN (insufficient history for the fixed window)."""
    weights = ffd_weights(d, threshold)
    width = len(weights)
    values = series.to_numpy(dtype=float)
    output = np.full(len(values), np.nan)
    if len(values) >= width:
        windows = sliding_window_view(values, width)  # row i = values[i : i+width]
        # output[i+width-1] = sum_k w[k] * values[i+width-1-k] = dot(window, weights[::-1])
        output[width - 1:] = windows @ weights[::-1]
    return pd.Series(output, index=series.index)
