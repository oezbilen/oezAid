"""Periods in time as domain value objects."""

from dataclasses import dataclass

from oez_aid.domain.chronology.instant import Instant


class EmptyTimeWindowError(ValueError):
    """Raised when a time window holds no moment at all."""

    def __init__(self, start: Instant, end: Instant) -> None:
        super().__init__(
            "A time window must start before it ends to hold any moment, "
            f"got {start.moment.isoformat()} to {end.moment.isoformat()}."
        )


@dataclass(frozen=True, slots=True)
class TimeWindow:
    """A period between two instants, half-open from its start to its end.

    The start belongs to the period and the end does not. Consecutive windows
    therefore tile a timeline without a gap and without counting a moment
    twice, which a period holding both of its bounds could not do.

    Under that rule a window starting when it ends holds no moment. Such a
    window is rejected rather than kept as an empty period, as is one whose
    end lies before its start.
    """

    start: Instant
    end: Instant

    def __post_init__(self) -> None:
        if self.end <= self.start:
            raise EmptyTimeWindowError(self.start, self.end)

    def contains(self, instant: Instant) -> bool:
        """Report whether a moment lies in the period; the start counts, the end does not."""
        return self.start <= instant < self.end
