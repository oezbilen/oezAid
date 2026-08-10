from typing import Final

import pytest

from oez_aid.domain.geography import BoundingBox, Coordinate, InvertedBoundingBoxError

SOUTH_WEST: Final = Coordinate(52.3, 13.0)
NORTH_EAST: Final = Coordinate(52.7, 13.8)


def test_bounding_box_exposes_its_corners() -> None:
    box = BoundingBox(SOUTH_WEST, NORTH_EAST)

    assert box.south_west == SOUTH_WEST
    assert box.north_east == NORTH_EAST


def test_bounding_box_accepts_a_single_point() -> None:
    box = BoundingBox(SOUTH_WEST, SOUTH_WEST)

    assert box.contains(SOUTH_WEST)


def test_bounding_box_rejects_a_north_edge_below_its_south_edge() -> None:
    with pytest.raises(InvertedBoundingBoxError):
        BoundingBox(Coordinate(52.7, 13.0), Coordinate(52.3, 13.8))


def test_bounding_box_rejects_an_east_edge_west_of_its_west_edge() -> None:
    with pytest.raises(InvertedBoundingBoxError):
        BoundingBox(Coordinate(52.3, 13.8), Coordinate(52.7, 13.0))


def test_bounding_box_contains_a_coordinate_inside_it() -> None:
    assert BoundingBox(SOUTH_WEST, NORTH_EAST).contains(Coordinate(52.5, 13.4))


@pytest.mark.parametrize(
    "coordinate",
    [
        Coordinate(52.3, 13.4),
        Coordinate(52.7, 13.4),
        Coordinate(52.5, 13.0),
        Coordinate(52.5, 13.8),
        Coordinate(52.3, 13.0),
        Coordinate(52.7, 13.8),
    ],
)
def test_bounding_box_contains_its_own_edges(coordinate: Coordinate) -> None:
    assert BoundingBox(SOUTH_WEST, NORTH_EAST).contains(coordinate)


@pytest.mark.parametrize(
    "coordinate",
    [
        Coordinate(52.2, 13.4),
        Coordinate(52.8, 13.4),
        Coordinate(52.5, 12.9),
        Coordinate(52.5, 13.9),
    ],
)
def test_bounding_box_excludes_a_coordinate_outside_it(coordinate: Coordinate) -> None:
    assert not BoundingBox(SOUTH_WEST, NORTH_EAST).contains(coordinate)
