"""Group A master-switch regime estimators (hypothesis register ideas
#13, #19; supporting hypotheses H15, H23).

The hypothesis register (`books/market microstructure in practice second
edition/MNQ-MES_Microstructure_Testing_Framework_TWO-BOOK_FINAL.md`,
Section 2) is explicit that these govern everything else: "Read Section 2
first. If the regime switch (Idea #13) cannot be estimated with useful
lead time, the conditional structure of everything else weakens." Four
convergent estimators are named; this module implements all four.

| Estimator | What it measures | Fade signal | Follow signal |
|---|---|---|---|
| R(h)-decay | the propagator G directly | R(h) decays to 0 | R(h) flat/rising |
| Kyle's λ | impact per unit signed flow (info-content) | low λ | high λ |
| η continuation-ratio | continuations / alternations of trade direction | η < 0.5 | η > 0.5 |
| Variance ratio | how variance scales with horizon | VR < 1 | VR >= 1 |

All four are, by construction, forward-only streaming estimators fed one
canonical event at a time (RESEARCH_RULES.md 0.13/0.18) -- none of them look ahead
of the current replay position. They are regime *diagnostics*, not
entries; nothing here decides to trade.
"""
from __future__ import annotations

import statistics
from collections import deque
from dataclasses import dataclass

from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide
from engine.features.markout import MarkoutTracker, mean_by_horizon
from engine.features.order_flow import aggressor_side


class PriceResponseEstimator:
    """R(h) (idea #19): the rolling price-response curve -- average signed
    price move at horizon h after an aggressor trade. This is literally a
    markout, but measured from the *aggressor's* side on *every* trade
    (not just a hypothetical passive fill of our own) -- R(h) decaying to
    0 means the market absorbs and reverts pure execution pressure (fade
    regime, resiliency present); flat or rising R(h) means the move
    persists (follow regime, informed/persistent flow).

    Deliberately built on top of `MarkoutTracker` rather than
    reimplementing the same forward-only horizon-resolution logic a
    second time (RESEARCH_RULES.md's "avoid unnecessary complexity" and the
    general one-feature-library principle, 0.13) -- R(h) and a post-fill
    markout are the same computation with a different choice of whose
    fill is being measured.
    """

    def __init__(self, instrument_id: int, horizons_ns: dict[str, int] | None = None) -> None:
        self.instrument_id = instrument_id
        self._tracker = MarkoutTracker(horizons_ns=horizons_ns)

    def on_event(self, book_builder: BookBuilder, event: CanonicalEvent) -> None:
        for m in event.mutations:
            if m.action == CanonicalAction.TRADE and m.instrument_id == self.instrument_id and m.price is not None:
                side = aggressor_side(m.side)
                if side in (CanonicalSide.BID, CanonicalSide.ASK):
                    self._tracker.record_fill(
                        ts_event=m.ts_event, price=m.price, side=side, instrument_id=m.instrument_id
                    )
        self._tracker.on_event(book_builder, event)

    def flush(self) -> None:
        self._tracker.flush()

    def curve(self, last_n: int | None = None) -> dict[str, float | None]:
        """Mean R(h) per horizon over the most recent `last_n` resolved
        trades (None = all resolved so far). This is the regime read: a
        curve that decays toward 0 as h grows is the fade signature; one
        that stays flat or grows is the follow signature (Section 2)."""
        return mean_by_horizon(self._tracker.completed, self._tracker.horizons_ns, last_n)

    @property
    def n_observations(self) -> int:
        return len(self._tracker.completed)


class ContinuationRatioEstimator:
    """η (idea #19's table / H15): fraction of consecutive trade pairs
    whose aggressor sign is the same as the previous trade's, over a
    rolling window of the last `window_trades` trades. η < 0.5 => signs
    alternate more than chance => fade signal; η > 0.5 => signs persist
    => follow signal; η ~= 0.5 => no directional persistence (a fair-coin
    sign sequence).
    """

    def __init__(self, instrument_id: int, window_trades: int) -> None:
        self.instrument_id = instrument_id
        self.window_trades = window_trades
        self._signs: deque[int] = deque(maxlen=window_trades)
        self._continuations: deque[bool] = deque(maxlen=window_trades - 1 if window_trades > 1 else 1)

    def on_event(self, event: CanonicalEvent) -> None:
        for m in event.mutations:
            if m.action != CanonicalAction.TRADE or m.instrument_id != self.instrument_id:
                continue
            side = aggressor_side(m.side)
            if side == CanonicalSide.BID:
                sign = 1
            elif side == CanonicalSide.ASK:
                sign = -1
            else:
                continue
            if self._signs:
                self._continuations.append(sign == self._signs[-1])
            self._signs.append(sign)

    @property
    def is_warm(self) -> bool:
        return len(self._signs) >= self.window_trades

    @property
    def eta(self) -> float | None:
        if not self._continuations:
            return None
        return sum(self._continuations) / len(self._continuations)


@dataclass
class VarianceRatioResult:
    vr: float | None
    n_returns: int


class VarianceRatioEstimator:
    """VR(k) = Var(k-period return) / (k * Var(1-period return)), over a
    trailing window of trade-time-sampled mid-price returns (tick-time
    sampling -- one "period" = one trade -- chosen because RESEARCH_RULES.md's
    system is explicitly event-driven with no timeframe; this avoids
    introducing an artificial bar/candle while still giving a well-defined
    "1-period return"). VR < 1 => mean-reverting (fade); VR >= 1 =>
    trending/persistent (follow); VR == 1 is the random-walk null.

    Sampled on TRADE events specifically (not every book-mutation event),
    matching "1-period" to "one trade" consistently with
    `ContinuationRatioEstimator` and `PriceResponseEstimator` above, so
    the three estimators are directly comparable/triangulable per the
    hypothesis register's own instruction (Section 2: "they should agree
    if the framework is right -- that agreement is itself a built-in
    consistency test").
    """

    def __init__(self, instrument_id: int, window_returns: int, k: int) -> None:
        if k < 2:
            raise ValueError("k must be >= 2 -- VR(1) is trivially 1.0 by definition")
        self.instrument_id = instrument_id
        self.window_returns = window_returns
        self.k = k
        # keep window_returns + k prices so we can form both 1-period and
        # k-period returns over a comparable trailing sample
        self._prices: deque[float] = deque(maxlen=window_returns + k)

    def on_event(self, event: CanonicalEvent) -> None:
        for m in event.mutations:
            if m.action == CanonicalAction.TRADE and m.instrument_id == self.instrument_id and m.price is not None:
                self._prices.append(m.price)

    @property
    def is_warm(self) -> bool:
        return len(self._prices) >= self.window_returns + self.k

    def compute(self) -> VarianceRatioResult:
        prices = list(self._prices)
        n = len(prices)
        if n < self.k + 2:
            return VarianceRatioResult(vr=None, n_returns=0)
        one_period = [prices[i] - prices[i - 1] for i in range(1, n)]
        k_period = [prices[i] - prices[i - self.k] for i in range(self.k, n)]
        if len(one_period) < 2 or len(k_period) < 2:
            return VarianceRatioResult(vr=None, n_returns=len(one_period))
        var_1 = statistics.variance(one_period)
        var_k = statistics.variance(k_period)
        if var_1 == 0:
            return VarianceRatioResult(vr=None, n_returns=len(one_period))
        vr = var_k / (self.k * var_1)
        return VarianceRatioResult(vr=vr, n_returns=len(one_period))


@dataclass
class KyleLambdaResult:
    lam: float | None
    n_observations: int


class KyleLambdaEstimator:
    """Kyle's λ: impact per unit of signed order flow -- the OLS slope of
    trade-to-trade price change on that trade's signed size, over a
    rolling window of trades. λ = Cov(Δp, x) / Var(x), the single-
    regressor OLS slope (no intercept: at trade-time granularity the
    price change *is* the impact being measured, not a drift to net out).
    Higher λ means the market absorbs the same signed flow with a larger
    price move -- interpreted as more information content in flow /
    thinner liquidity (H11's dealer-inventory-engine language); lower λ
    means flow is absorbed with little price impact.

    Unlike R(h)/η/VR (bounded, self-normalizing statistics with a
    universal reference point -- 0, 0.5, 1.0 respectively), λ's scale is
    instrument- and regime-specific with no such natural reference. This
    class deliberately does not attempt a fade/follow classification the
    way the other three estimators' modules do; a "high" or "low" λ can
    only be judged relative to MNQ's own empirically observed
    distribution, which is a calibration step for later, not something to
    invent a threshold for here.

    Same trade-time sampling convention as the other three estimators in
    this module (one period = one trade), for direct comparability.
    """

    def __init__(self, instrument_id: int, window_trades: int) -> None:
        self.instrument_id = instrument_id
        self.window_trades = window_trades
        self._prev_price: float | None = None
        # (signed_size, price_change) pairs
        self._pairs: deque[tuple[int, float]] = deque(maxlen=window_trades)

    def on_event(self, event: CanonicalEvent) -> None:
        for m in event.mutations:
            if m.action != CanonicalAction.TRADE or m.instrument_id != self.instrument_id or m.price is None:
                continue
            side = aggressor_side(m.side)
            if side == CanonicalSide.BID:
                signed = m.size or 0
            elif side == CanonicalSide.ASK:
                signed = -(m.size or 0)
            else:
                self._prev_price = m.price
                continue
            if self._prev_price is not None:
                self._pairs.append((signed, m.price - self._prev_price))
            self._prev_price = m.price

    @property
    def is_warm(self) -> bool:
        return len(self._pairs) >= self.window_trades

    def compute(self) -> KyleLambdaResult:
        pairs = list(self._pairs)
        n = len(pairs)
        if n < 2:
            return KyleLambdaResult(lam=None, n_observations=n)
        xs = [p[0] for p in pairs]
        ys = [p[1] for p in pairs]
        var_x = statistics.variance(xs)
        if var_x == 0:
            return KyleLambdaResult(lam=None, n_observations=n)
        mean_x, mean_y = statistics.mean(xs), statistics.mean(ys)
        cov_xy = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys)) / (n - 1)
        return KyleLambdaResult(lam=cov_xy / var_x, n_observations=n)
