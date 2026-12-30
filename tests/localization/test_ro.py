from __future__ import annotations

import pendulum


locale = "ro"


def test_diff_for_humans():
    now = pendulum.datetime(2024, 3, 5)
    with pendulum.travel_to(now, freeze=True):
        assert (
            now.subtract(seconds=1).diff_for_humans(locale=locale)
            == "acum câteva secunde"
        )
        assert (
            now.add(seconds=5).diff_for_humans(locale=locale) == "peste câteva secunde"
        )
        assert (
            now.subtract(seconds=30).diff_for_humans(locale=locale)
            == "acum 30 de secunde"
        )
        assert now.add(hours=1).diff_for_humans(locale=locale) == "peste 1 oră"
        assert now.subtract(days=2).diff_for_humans(locale=locale) == "acum 2 zile"
        assert now.add(weeks=2).diff_for_humans(locale=locale) == "peste 2 săptămâni"
        assert now.subtract(months=1).diff_for_humans(locale=locale) == "acum 1 lună"
        assert now.add(minutes=19).diff_for_humans(locale=locale) == "peste 19 minute"
        assert (
            now.add(minutes=20).diff_for_humans(locale=locale) == "peste 20 de minute"
        )


def test_diff_between_dates():
    start = pendulum.datetime(2024, 3, 5)
    end = start.add(minutes=20)
    assert end.diff_for_humans(start, locale=locale) == "cu 20 de minute mai târziu"
    assert start.diff_for_humans(end, locale=locale) == "cu 20 de minute mai devreme"
    assert end.diff_for_humans(start, absolute=True, locale=locale) == "20 de minute"
    assert (
        start.add(years=100).diff_for_humans(start, True, locale=locale) == "100 de ani"
    )
    assert start.add(years=101).diff_for_humans(start, True, locale=locale) == "101 ani"


def test_format():
    dt = pendulum.datetime(2024, 3, 5, 7, 3, 6)
    assert dt.format("dddd, D MMMM YYYY", locale=locale) == "marți, 5 martie 2024"
    assert dt.format("ddd MMM", locale=locale) == "mar. mar."
    assert dt.format("A", locale=locale) == "a.m."
    assert dt.add(hours=6).format("A", locale=locale) == "p.m."
    assert dt.format("LT", locale=locale) == "07:03"
    assert dt.format("LTS", locale=locale) == "07:03:06"
    assert dt.format("L", locale=locale) == "05.03.2024"
    assert dt.format("LL", locale=locale) == "5 martie 2024"
    assert dt.format("LLL", locale=locale) == "5 martie 2024, 07:03"
    assert dt.format("LLLL", locale=locale) == "marți, 5 martie 2024, 07:03"
