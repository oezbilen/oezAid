"""Geographic positions as domain value objects."""

from dataclasses import dataclass
from typing import Final

MINIMUM_LATITUDE_DEGREES: Final = -90.0
MAXIMUM_LATITUDE_DEGREES: Final = 90.0
MINIMUM_LONGITUDE_DEGREES: Final = -180.0
MAXIMUM_LONGITUDE_DEGREES: Final = 180.0


class LatitudeOutOfRangeError(ValueError):
    """Raised when a latitude is not a valid number of WGS 84 degrees."""

    def __init__(self, degrees: float) -> None:
        super().__init__(
            "A latitude must be a finite number of degrees between "
            f"{MINIMUM_LATITUDE_DEGREES} and {MAXIMUM_LATITUDE_DEGREES}, got {degrees}."
        )


class LongitudeOutOfRangeError(ValueError):
    """Raised when a longitude is not a valid number of WGS 84 degrees."""

    def __init__(self, degrees: float) -> None:
        super().__init__(
            "A longitude must be a finite number of degrees between "
            f"{MINIMUM_LONGITUDE_DEGREES} and {MAXIMUM_LONGITUDE_DEGREES}, got {degrees}."
        )


@dataclass(frozen=True, slots=True)
class Coordinate:
    """A geographic position in WGS 84 decimal degrees (EPSG:4326).

    The poles and the antimeridian are legitimate positions and therefore lie
    inside the valid ranges. A position is either fully known or absent:
    partial knowledge is expressed by the absence of a Coordinate, never by a
    placeholder degree value.
    """

    latitude_degrees: float
    longitude_degrees: float

    def __post_init__(self) -> None:
        # The bounds are checked as inclusive chained comparisons instead of a
        # separate finiteness test: every comparison against NaN is false, so
        # NaN and both infinities fail the range check as well.
        if not MINIMUM_LATITUDE_DEGREES <= self.latitude_degrees <= MAXIMUM_LATITUDE_DEGREES:
            raise LatitudeOutOfRangeError(self.latitude_degrees)
        if not MINIMUM_LONGITUDE_DEGREES <= self.longitude_degrees <= MAXIMUM_LONGITUDE_DEGREES:
            raise LongitudeOutOfRangeError(self.longitude_degrees)
