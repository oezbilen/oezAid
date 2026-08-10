"""Points in time as domain value objects."""

from dataclasses import dataclass
from datetime import UTC, datetime


class MissingTimeZoneError(ValueError):
    """Raised when a moment carries no time zone and therefore no offset."""

    def __init__(self, moment: datetime) -> None:
        super().__init__(
            "A moment must carry a time zone to identify a point in time, "
            f"got {moment.isoformat()}."
        )


@dataclass(frozen=True, order=True, slots=True)
class Instant:
    """A single point in time, held in UTC.

    A moment is accepted with any offset and stored as the same point in time
    expressed in UTC, so that two records of one moment written under
    different offsets compare equal. A moment without a time zone is rejected
    rather than assumed to be local time: that assumption would quietly make
    the value depend on the machine that reads it.

    Instants compare by the moment they denote. Because that moment is held in
    UTC, the comparison answers which point in time came first and not which
    wall clock showed the smaller number.

    The current time is never read here. A domain value receives the moment it
    describes; asking a clock belongs outside the domain.
    """

    moment: datetime

    def __post_init__(self) -> None:
        # A value is aware exactly when utcoffset() yields an offset. It
        # returns None both when no time zone is set and when the one that is
        # set declares no offset, so this single call covers both.
        if self.moment.utcoffset() is None:
            raise MissingTimeZoneError(self.moment)
        object.__setattr__(self, "moment", self.moment.astimezone(UTC))
