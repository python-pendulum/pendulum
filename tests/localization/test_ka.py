from __future__ import annotations

import pendulum


locale = "ka"


def test_diff_for_humans():
    with pendulum.travel_to(pendulum.datetime(2025, 6, 4), freeze=True):
        diff_for_humans()


def diff_for_humans():
    d = pendulum.now().subtract(seconds=1)
    assert d.diff_for_humans(locale=locale) == "1 წამის წინ"
    d = pendulum.now().subtract(seconds=2)
    assert d.diff_for_humans(locale=locale) == "2 წამის წინ"
    d = pendulum.now().subtract(seconds=21)
    assert d.diff_for_humans(locale=locale) == "21 წამის წინ"
    d = pendulum.now().subtract(minutes=1)
    assert d.diff_for_humans(locale=locale) == "1 წუთის წინ"
    d = pendulum.now().subtract(minutes=2)
    assert d.diff_for_humans(locale=locale) == "2 წუთის წინ"
    d = pendulum.now().subtract(hours=1)
    assert d.diff_for_humans(locale=locale) == "1 საათის წინ"
    d = pendulum.now().subtract(days=1)
    assert d.diff_for_humans(locale=locale) == "1 დღის წინ"
    d = pendulum.now().subtract(weeks=2)
    assert d.diff_for_humans(locale=locale) == "2 კვირის წინ"
    d = pendulum.now().subtract(months=1)
    assert d.diff_for_humans(locale=locale) == "1 თვის წინ"
    d = pendulum.now().subtract(years=1)
    assert d.diff_for_humans(locale=locale) == "1 წლის წინ"
    d = pendulum.now().add(seconds=1)
    assert d.diff_for_humans(locale=locale) == "1 წამში"
    d = pendulum.now().add(seconds=1)
    d2 = pendulum.now()
    assert d.diff_for_humans(d2, locale=locale) == "1 წამით გვიან"
    assert d2.diff_for_humans(d, locale=locale) == "1 წამით ადრე"
    assert d.diff_for_humans(d2, True, locale=locale) == "1 წამი"
    assert d2.diff_for_humans(d.add(seconds=1), True, locale=locale) == "2 წამი"


def test_format():
    d = pendulum.datetime(2016, 8, 29, 7, 3, 6, 123456)
    assert d.format("dddd", locale=locale) == "ორშაბათი"
    assert d.format("ddd", locale=locale) == "ორშ"
    assert d.format("dd", locale=locale) == "ორ"


def test_date_formats():
    d = pendulum.datetime(2026, 12, 25, 22, 39, 41)
    assert d.format("L", locale=locale) == "25.12.2026"
