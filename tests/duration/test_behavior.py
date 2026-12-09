from __future__ import annotations

import pickle

from copy import deepcopy
from datetime import timedelta

import pytest

import pendulum

from tests.conftest import assert_duration


def test_pickle() -> None:
    it = pendulum.duration(days=3, seconds=2456, microseconds=123456)
    s = pickle.dumps(it)
    it2 = pickle.loads(s)

    assert it == it2


def test_comparison_to_timedelta() -> None:
    duration = pendulum.duration(days=3)

    assert duration < timedelta(days=4)


@pytest.mark.parametrize(
    "duration, expected",
    [
        (pendulum.duration(months=1), {"months": 1}),
        (pendulum.Duration(days=9), {"weeks": 1, "days": 2}),
    ],
)
def test_deepcopy(duration, expected) -> None:
    copied_duration = deepcopy(duration)

    assert copied_duration == duration
    assert_duration(copied_duration, **expected)


@pytest.mark.parametrize(
    "duration",
    [
        pendulum.duration(milliseconds=-200),
        -pendulum.duration(milliseconds=200),
        -pendulum.duration(days=1, hours=3),
        -pendulum.duration(weeks=2, seconds=5),
        pendulum.duration(days=2, minutes=7),
        pendulum.duration(years=1, months=2, days=3),
    ],
)
def test_days_property_is_consistent_with_seconds_and_microseconds(
    duration: pendulum.Duration,
) -> None:
    # Regression test for https://github.com/sdispater/pendulum/issues/602
    # days, seconds and microseconds must describe the same duration as
    # total_seconds(), including for negative durations, so that consumers
    # that rebuild a delta from the three attributes (like pandas) get the
    # correct value.
    total = duration.days * 86400 + duration.seconds + duration.microseconds / 1e6

    assert total == duration.total_seconds()
