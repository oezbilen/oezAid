import pytest

from oez_aid.domain.population import NegativePopulationCountError, PopulationCount


def test_population_count_exposes_its_value() -> None:
    assert PopulationCount(1_500).value == 1_500


def test_population_count_accepts_zero_as_a_legitimate_count() -> None:
    assert PopulationCount(0).value == 0


@pytest.mark.parametrize("value", [-1, -1_000])
def test_population_count_rejects_a_negative_value(value: int) -> None:
    with pytest.raises(NegativePopulationCountError):
        PopulationCount(value)


def test_population_count_orders_by_its_value() -> None:
    assert PopulationCount(1_200) < PopulationCount(1_800)
