"""Estimated population figures as a domain value object."""

from dataclasses import dataclass

from oez_aid.domain.population.population_count import PopulationCount


class UnorderedEstimateError(ValueError):
    """Raised when the values of an estimate do not ascend."""

    def __init__(
        self, lowest: PopulationCount, likely: PopulationCount, highest: PopulationCount
    ) -> None:
        super().__init__(
            "An estimate must run from its lowest through its likely to its highest "
            f"value, got {lowest.value}, {likely.value} and {highest.value}."
        )


@dataclass(frozen=True, slots=True)
class PopulationEstimate:
    """A likely number of people bracketed by a lowest and a highest one.

    An estimate is a type of its own so that an inferred figure cannot be
    mistaken for an observed one. Equal values in all three positions describe
    a precisely known figure, which is a legitimate estimate rather than a
    missing spread.

    Both bounds are part of what the estimate asserts and therefore lie inside
    it. An estimate carries neither a confidence level nor its provenance yet;
    both are separate concerns and will get their own types.
    """

    lowest: PopulationCount
    likely: PopulationCount
    highest: PopulationCount

    def __post_init__(self) -> None:
        if not self.lowest <= self.likely <= self.highest:
            raise UnorderedEstimateError(self.lowest, self.likely, self.highest)

    def contains(self, count: PopulationCount) -> bool:
        """Report whether a count lies within the estimate; both bounds are included."""
        return self.lowest <= count <= self.highest
