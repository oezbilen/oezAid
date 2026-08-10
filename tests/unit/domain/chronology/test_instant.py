from datetime import UTC, datetime, timedelta, timezone
from typing import Final

import pytest

from oez_aid.domain.chronology import Instant, MissingTimeZoneError

UTC_PLUS_TWO: Final = timezone(timedelta(hours=2))


def test_instant_exposes_its_moment() -> None:
    moment = datetime(2026, 3, 14, 9, 30, tzinfo=UTC)

    assert Instant(moment).moment == moment


def test_instant_normalizes_a_moment_to_utc() -> None:
    instant = Instant(datetime(2026, 3, 14, 11, 30, tzinfo=UTC_PLUS_TWO))

    assert instant.moment == datetime(2026, 3, 14, 9, 30, tzinfo=UTC)
    assert instant.moment.utcoffset() == timedelta(0)


def test_instant_equates_the_same_moment_across_offsets() -> None:
    written_in_berlin = Instant(datetime(2026, 3, 14, 11, 30, tzinfo=UTC_PLUS_TWO))
    written_in_utc = Instant(datetime(2026, 3, 14, 9, 30, tzinfo=UTC))

    assert written_in_berlin == written_in_utc


def test_instant_rejects_a_moment_without_a_time_zone() -> None:
    # A naive datetime is the deliberately invalid input under test.
    moment = datetime(2026, 3, 14, 9, 30)  # noqa: DTZ001

    with pytest.raises(MissingTimeZoneError):
        Instant(moment)


def test_instant_orders_moments_by_their_point_in_time() -> None:
    nine_utc = Instant(datetime(2026, 3, 14, 11, 0, tzinfo=UTC_PLUS_TWO))
    ten_utc = Instant(datetime(2026, 3, 14, 10, 0, tzinfo=UTC))

    assert nine_utc < ten_utc
