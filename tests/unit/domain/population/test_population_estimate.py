from typing import Final

import pytest

from oez_aid.domain.population import PopulationCount, PopulationEstimate, UnorderedEstimateError

LOWEST: Final = PopulationCount(1_200)
LIKELY: Final = PopulationCount(1_800)
HIGHEST: Final = PopulationCount(2_500)


def test_population_estimate_exposes_its_values() -> None:
    estimate = PopulationEstimate(LOWEST, LIKELY, HIGHEST)

    assert estimate.lowest == LOWEST
    assert estimate.likely == LIKELY
    assert estimate.highest == HIGHEST


def test_population_estimate_accepts_a_precisely_known_value() -> None:
    estimate = PopulationEstimate(LIKELY, LIKELY, LIKELY)

    assert estimate.contains(LIKELY)


@pytest.mark.parametrize(
    ("lowest", "likely", "highest"),
    [
        (LIKELY, LOWEST, HIGHEST),
        (LOWEST, HIGHEST, LIKELY),
        (HIGHEST, LIKELY, LOWEST),
    ],
)
def test_population_estimate_rejects_values_out_of_order(
    lowest: PopulationCount, likely: PopulationCount, highest: PopulationCount
) -> None:
    with pytest.raises(UnorderedEstimateError):
        PopulationEstimate(lowest, likely, highest)


def test_population_estimate_contains_a_count_inside_its_bounds() -> None:
    assert PopulationEstimate(LOWEST, LIKELY, HIGHEST).contains(PopulationCount(2_000))


@pytest.mark.parametrize("count", [LOWEST, HIGHEST])
def test_population_estimate_contains_its_bounds(count: PopulationCount) -> None:
    assert PopulationEstimate(LOWEST, LIKELY, HIGHEST).contains(count)


@pytest.mark.parametrize("count", [PopulationCount(1_199), PopulationCount(2_501)])
def test_population_estimate_excludes_a_count_outside_its_bounds(count: PopulationCount) -> None:
    assert not PopulationEstimate(LOWEST, LIKELY, HIGHEST).contains(count)
