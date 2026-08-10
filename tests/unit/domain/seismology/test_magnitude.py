import math

import pytest

from oez_aid.domain.seismology import ImplausibleMagnitudeError, Magnitude


def test_magnitude_exposes_its_value() -> None:
    assert Magnitude(7.8).value == 7.8


def test_magnitude_accepts_a_value_below_zero() -> None:
    assert Magnitude(-0.8).value == -0.8


@pytest.mark.parametrize("value", [-2.0, 10.0])
def test_magnitude_accepts_its_bounds(value: float) -> None:
    assert Magnitude(value).value == value


@pytest.mark.parametrize("value", [-2.1, 10.1])
def test_magnitude_rejects_a_value_outside_the_recordable_range(value: float) -> None:
    with pytest.raises(ImplausibleMagnitudeError):
        Magnitude(value)


@pytest.mark.parametrize("value", [math.nan, math.inf, -math.inf])
def test_magnitude_rejects_a_value_that_is_not_a_finite_number(value: float) -> None:
    with pytest.raises(ImplausibleMagnitudeError):
        Magnitude(value)
