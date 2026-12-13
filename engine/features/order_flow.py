"""Order-flow sign and imbalance (RESEARCH_RULES.md Phase 3; hypothesis register
ideas #10, #15, #18 -- the order-flow-imbalance baseline, best-level net
flow, and signed-flow persistence).

Aggressor-side convention, verified empirically against the owned corpus
(see `engine/adapters/databento_pre.py`'s docstring and
`reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md` for the traced example): a
Databento MBO TRADE record's `side` field is the side of the RESTING
(passive) order that was hit, not the aggressor. Traced concretely: a
TRADE with side=BID paired with a FILL against an order whose own
tracked resting side (via `order_index`, confirmed by its later CANCEL)
was also BID. A resting BID order being filled means an incoming SELL
crossed it -- so the aggressor was on the ASK side. Aggressor side is
therefore always the *opposite* of the TRADE record's `side`.
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass

from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation


def aggressor_side(trade_side: CanonicalSide) -> CanonicalSide:
    """The side of the order that CROSSED the market, given the resting
    side recorded on the paired TRADE/FILL record."""
    if trade_side == CanonicalSide.BID:
        return CanonicalSide.ASK
    if trade_side == CanonicalSide.ASK:
        return CanonicalSide.BID
    return CanonicalSide.UNKNOWN


def signed_trade_size(mutation: Mutation) -> int | None:
    """+size for an aggressive buy, -size for an aggressive sell, from a
    TRADE mutation. None if the mutation isn't a priced/sized TRADE."""
    if mutation.action != CanonicalAction.TRADE or mutation.size is None:
        return None
    side = aggressor_side(mutation.side)
    if side == CanonicalSide.BID:
        return mutation.size
    if side == CanonicalSide.ASK:
        return -mutation.size
    return None


@dataclass
class ImbalanceSnapshot:
    ts_event: int
    signed_volume: int      # sum of signed sizes in the current window
    total_volume: int       # sum of absolute sizes in the current window
    n_trades: int

    @property
    def participation_rate(self) -> float | None:
        """Idea #18's definition: signed aggressor volume / total volume,
        in [-1, 1]. None if the window has no trades yet (warm-up)."""
        if self.total_volume == 0:
            return None
        return self.signed_volume / self.total_volume


class RollingSignedFlow:
    """Streaming, bounded, forward-only rolling window of signed trade
    flow for one instrument (RESEARCH_RULES.md 0.18: bounded forward-only windows,
    explicit warm-up). Windowed by elapsed event time (nanoseconds), not
    by trade count, so the window means the same thing across different
    liquidity regimes.

    Feed it every canonical event via `on_event`; read `snapshot()` after
    each call for the current window state. Not yet warmed up (fewer than
    one full window of history) is visible via `is_warm`, per RESEARCH_RULES.md
    Phase 7's requirement that the engine not trade before warm-up
    completes -- this class only tracks the flag; refusing to act on it is
    the caller's responsibility.
    """

    def __init__(self, instrument_id: int, window_ns: int) -> None:
        self.instrument_id = instrument_id
        self.window_ns = window_ns
        self._trades: deque[tuple[int, int]] = deque()  # (ts_event, signed_size)
        self._signed_sum = 0
        self._abs_sum = 0
        self._first_trade_ts: int | None = None
        self._last_ts_event: int = 0

    @property
    def is_warm(self) -> bool:
        return self._first_trade_ts is not None and (
            self._last_ts_event - self._first_trade_ts >= self.window_ns
        )

    def _evict_stale(self, now: int) -> None:
        cutoff = now - self.window_ns
        while self._trades and self._trades[0][0] < cutoff:
            _, signed = self._trades.popleft()
            self._signed_sum -= signed
            self._abs_sum -= abs(signed)

    def on_event(self, event: CanonicalEvent) -> ImbalanceSnapshot:
        """Same calling convention as `BookBuilder.apply_event` /
        `MarkoutTracker.on_event`: pass the whole complete `CanonicalEvent`
        (RESEARCH_RULES.md 0.18 -- features are computed at event boundaries, not
        from an arbitrary sub-slice of one), not decomposed fields."""
        self._last_ts_event = event.ts_event
        for m in event.mutations:
            if m.instrument_id != self.instrument_id:
                continue
            signed = signed_trade_size(m)
            if signed is None:
                continue
            if self._first_trade_ts is None:
                self._first_trade_ts = m.ts_event
            self._trades.append((m.ts_event, signed))
            self._signed_sum += signed
            self._abs_sum += abs(signed)
        self._evict_stale(event.ts_event)
        return ImbalanceSnapshot(
            ts_event=event.ts_event,
            signed_volume=self._signed_sum,
            total_volume=self._abs_sum,
            n_trades=len(self._trades),
        )
