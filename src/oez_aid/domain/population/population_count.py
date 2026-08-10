"""Population figures as a domain value object."""

from dataclasses import dataclass


class NegativePopulationCountError(ValueError):
    """Raised when a population count is built from a negative number."""

    def __init__(self, value: int) -> None:
        super().__init__(f"A population count must not be negative, got {value}.")


@dataclass(frozen=True, order=True, slots=True)
class PopulationCount:
    """A non-negative whole number of people.

    Zero is a legitimate count: an evacuated sector holds no people, which is
    a fact rather than missing information. Absence of knowledge is expressed
    by the absence of a PopulationCount, never by a sentinel value.

    Counts compare by their value, so a count can be placed in relation to
    other counts without being unwrapped first.
    """

    value: int

    def __post_init__(self) -> None:
        if self.value < 0:
            raise NegativePopulationCountError(self.value)
