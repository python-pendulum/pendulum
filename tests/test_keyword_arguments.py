from __future__ import annotations

from datetime import date
from datetime import datetime

import pytest

from pendulum.helpers import local_time
from pendulum.helpers import precise_diff
from pendulum.parsing import parse_iso8601


def test_precise_diff_keywords() -> None:
    start = datetime(2024, 1, 1)
    end = datetime(2024, 3, 1)

    assert precise_diff(d1=start, d2=end).months == 2
    assert precise_diff(d1=start, d2=start).total_days == 0


def test_parse_iso8601_keywords() -> None:
    assert parse_iso8601(text="2024-01-01") == date(2024, 1, 1)

    with pytest.raises(ValueError):
        parse_iso8601(text="")


def test_local_time_keywords() -> None:
    assert local_time(0, 0, microseconds=0) == (1970, 1, 1, 0, 0, 0, 0)
    assert local_time(unix_time=0, utc_offset=3600, microseconds=123) == (
        1970,
        1,
        1,
        1,
        0,
        0,
        123,
    )


def test_native_keyword_compatibility() -> None:
    native = pytest.importorskip("pendulum._pendulum")
    start = datetime(2024, 1, 1)
    end = datetime(2024, 3, 1)

    assert native.precise_diff(dt1=start, dt2=end).months == 2
    assert native.parse_iso8601(input="2024-01-01") == date(2024, 1, 1)
    assert native.local_time(unix_time=0, utc_offset=0, microsecond=0) == (
        1970,
        1,
        1,
        0,
        0,
        0,
        0,
    )

    with pytest.raises(TypeError, match="missing required argument 'dt2'"):
        native.precise_diff(d1=start)

    with pytest.raises(TypeError, match="'input' and 'text' cannot both be supplied"):
        native.parse_iso8601("2024-01-01", text="2024-01-02")

    with pytest.raises(TypeError, match="missing required argument 'microsecond'"):
        native.local_time(unix_time=0, utc_offset=0)
