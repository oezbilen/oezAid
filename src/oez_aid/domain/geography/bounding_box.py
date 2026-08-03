"""Geographic areas as domain value objects."""

from dataclasses import dataclass

from oez_aid.domain.geography.coordinate import Coordinate


class InvertedBoundingBoxError(ValueError):
    """Raised when the corners of an area are not in south-west to north-east order."""

    def __init__(self, south_west: Coordinate, north_east: Coordinate) -> None:
        super().__init__(
            "A bounding box must run from its south-west to its north-east corner, "
            f"got {south_west} and {north_east}."
        )


@dataclass(frozen=True, slots=True)
class BoundingBox:
    """An axis-aligned geographic area in WGS 84 decimal degrees (EPSG:4326).

    The area is defined by its south-west and its north-east corner and
    includes its own edges. Equal corners describe a point-sized area, which
    is a valid selection rather than an error.

    An area crossing the antimeridian cannot be expressed yet: its west edge
    would lie east of its east edge, which this type rejects. Representing
    such areas requires a deliberate decision and is deferred until a data
    source needs one.
    """

    south_west: Coordinate
    north_east: Coordinate

    def __post_init__(self) -> None:
        latitudes_ordered = self.south_west.latitude_degrees <= self.north_east.latitude_degrees
        longitudes_ordered = self.south_west.longitude_degrees <= self.north_east.longitude_degrees
        if not (latitudes_ordered and longitudes_ordered):
            raise InvertedBoundingBoxError(self.south_west, self.north_east)

    def contains(self, coordinate: Coordinate) -> bool:
        """Report whether a coordinate lies inside the area, edges included."""
        within_latitudes = (
            self.south_west.latitude_degrees
            <= coordinate.latitude_degrees
            <= self.north_east.latitude_degrees
        )
        within_longitudes = (
            self.south_west.longitude_degrees
            <= coordinate.longitude_degrees
            <= self.north_east.longitude_degrees
        )
        return within_latitudes and within_longitudes
