from datetime import UTC, datetime
from typing import Final

import pytest

from oez_aid.domain.chronology import EmptyTimeWindowError, Instant, TimeWindow

START: Final = Instant(datetime(2026, 3, 14, 9, 0, tzinfo=UTC))
END: Final = Instant(datetime(2026, 3, 14, 12, 0, tzinfo=UTC))


def test_time_window_exposes_its_bounds() -> None:
    window = TimeWindow(START, END)

    assert window.start == START
    assert window.end == END


def test_time_window_contains_a_moment_inside_it() -> None:
    moment = Instant(datetime(2026, 3, 14, 10, 30, tzinfo=UTC))

    assert TimeWindow(START, END).contains(moment)


def test_time_window_contains_its_start() -> None:
    assert TimeWindow(START, END).contains(START)


def test_time_window_excludes_its_end() -> None:
    assert not TimeWindow(START, END).contains(END)


@pytest.mark.parametrize(
    "moment",
    [
        Instant(datetime(2026, 3, 14, 8, 59, tzinfo=UTC)),
        Instant(datetime(2026, 3, 14, 12, 1, tzinfo=UTC)),
    ],
)
def test_time_window_excludes_a_moment_outside_it(moment: Instant) -> None:
    assert not TimeWindow(START, END).contains(moment)


def test_time_window_rejects_an_end_before_its_start() -> None:
    with pytest.raises(EmptyTimeWindowError):
        TimeWindow(END, START)


def test_time_window_rejects_a_start_equal_to_its_end() -> None:
    with pytest.raises(EmptyTimeWindowError):
        TimeWindow(START, START)
