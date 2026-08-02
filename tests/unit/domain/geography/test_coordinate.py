import math

import pytest

from oez_aid.domain.geography import Coordinate, LatitudeOutOfRangeError, LongitudeOutOfRangeError


def test_coordinate_exposes_its_degrees() -> None:
    coordinate = Coordinate(latitude_degrees=52.52, longitude_degrees=13.405)

    assert coordinate.latitude_degrees == 52.52
    assert coordinate.longitude_degrees == 13.405


@pytest.mark.parametrize("latitude_degrees", [-90.0, 90.0])
def test_coordinate_accepts_the_poles(latitude_degrees: float) -> None:
    assert Coordinate(latitude_degrees, 0.0).latitude_degrees == latitude_degrees


@pytest.mark.parametrize("longitude_degrees", [-180.0, 180.0])
def test_coordinate_accepts_the_antimeridian(longitude_degrees: float) -> None:
    assert Coordinate(0.0, longitude_degrees).longitude_degrees == longitude_degrees


@pytest.mark.parametrize("latitude_degrees", [90.1, -90.1])
def test_coordinate_rejects_a_latitude_beyond_the_poles(latitude_degrees: float) -> None:
    with pytest.raises(LatitudeOutOfRangeError):
        Coordinate(latitude_degrees, 0.0)


@pytest.mark.parametrize("longitude_degrees", [180.1, -180.1])
def test_coordinate_rejects_a_longitude_beyond_the_antimeridian(longitude_degrees: float) -> None:
    with pytest.raises(LongitudeOutOfRangeError):
        Coordinate(0.0, longitude_degrees)


@pytest.mark.parametrize("latitude_degrees", [math.nan, math.inf, -math.inf])
def test_coordinate_rejects_a_latitude_that_is_not_a_finite_number(latitude_degrees: float) -> None:
    with pytest.raises(LatitudeOutOfRangeError):
        Coordinate(latitude_degrees, 0.0)


@pytest.mark.parametrize("longitude_degrees", [math.nan, math.inf, -math.inf])
def test_coordinate_rejects_a_longitude_that_is_not_a_finite_number(
    longitude_degrees: float,
) -> None:
    with pytest.raises(LongitudeOutOfRangeError):
        Coordinate(0.0, longitude_degrees)
