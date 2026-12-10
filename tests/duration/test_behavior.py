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


def test_negative_subday_duration_days_consistent_with_components() -> None:
    d = -pendulum.duration(milliseconds=200)

    assert d.days == 0
    assert d.seconds == 0
    assert d.microseconds == -200000
    assert d.days * 86400 + d.seconds + d.microseconds / 1e6 == pytest.approx(
        d.total_seconds()
    )
