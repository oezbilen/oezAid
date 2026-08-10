"""Earthquake strength as a domain value object."""

from dataclasses import dataclass
from typing import Final

MINIMUM_MAGNITUDE: Final = -2.0
MAXIMUM_MAGNITUDE: Final = 10.0


class ImplausibleMagnitudeError(ValueError):
    """Raised when a magnitude lies outside the range instruments can record."""

    def __init__(self, value: float) -> None:
        super().__init__(
            "A magnitude must be a finite number between "
            f"{MINIMUM_MAGNITUDE} and {MAXIMUM_MAGNITUDE}, got {value}."
        )


@dataclass(frozen=True, slots=True)
class Magnitude:
    """The moment magnitude of a seismic event.

    The scale is logarithmic, so magnitudes must not be added, averaged, or
    scaled as if they were linear quantities. This type carries no arithmetic
    at all: a number that cannot be summed by accident is the reason the value
    exists as a type rather than as a plain float.

    Values below zero are legitimate. Sensitive local networks record
    microearthquakes down to roughly -2, and a rule demanding a positive
    strength would discard real measurements.

    The bounds are a plausibility check rather than a definition. No value
    ends this scale the way 90 degrees ends a latitude; the largest event ever
    recorded reached 9.5, and no known fault length could produce much beyond
    10. A reading outside these bounds describes a corrupt feed instead of an
    extreme earthquake and is rejected as one.
    """

    value: float

    def __post_init__(self) -> None:
        # The range check also rejects NaN and both infinities: no comparison
        # against NaN holds, and neither infinity lies between the bounds.
        if not MINIMUM_MAGNITUDE <= self.value <= MAXIMUM_MAGNITUDE:
            raise ImplausibleMagnitudeError(self.value)
