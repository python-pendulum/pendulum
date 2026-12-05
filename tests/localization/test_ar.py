from __future__ import annotations

import pendulum

from pendulum.locales.locale import Locale


locale = "ar"


def test_diff_for_humans():
    with pendulum.travel_to(pendulum.datetime(2016, 8, 29), freeze=True):
        diff_for_humans()


def diff_for_humans():
    d = pendulum.now().subtract(seconds=1)
    assert d.diff_for_humans(locale=locale) == "منذ بضع ثوانٍ"

    d = pendulum.now().subtract(seconds=30)
    assert d.diff_for_humans(locale=locale) == "منذ 30 ثانية"

    d = pendulum.now().subtract(minutes=1)
    assert d.diff_for_humans(locale=locale) == "منذ دقيقة"

    d = pendulum.now().subtract(minutes=2)
    assert d.diff_for_humans(locale=locale) == "منذ دقيقتين"

    d = pendulum.now().subtract(minutes=3)
    assert d.diff_for_humans(locale=locale) == "منذ 3 دقائق"

    d = pendulum.now().subtract(hours=1)
    assert d.diff_for_humans(locale=locale) == "منذ ساعة"

    d = pendulum.now().subtract(hours=2)
    assert d.diff_for_humans(locale=locale) == "منذ ساعتين"

    d = pendulum.now().subtract(hours=5)
    assert d.diff_for_humans(locale=locale) == "منذ 5 ساعات"

    d = pendulum.now().subtract(days=1)
    assert d.diff_for_humans(locale=locale) == "منذ يوم"

    d = pendulum.now().subtract(days=2)
    assert d.diff_for_humans(locale=locale) == "منذ يومين"

    d = pendulum.now().subtract(days=3)
    assert d.diff_for_humans(locale=locale) == "منذ 3 أيام"

    d = pendulum.now().subtract(weeks=1)
    assert d.diff_for_humans(locale=locale) == "منذ أسبوع"

    d = pendulum.now().subtract(weeks=2)
    assert d.diff_for_humans(locale=locale) == "منذ أسبوعين"

    d = pendulum.now().subtract(months=1)
    assert d.diff_for_humans(locale=locale) == "منذ شهر"

    d = pendulum.now().subtract(months=2)
    assert d.diff_for_humans(locale=locale) == "منذ شهرين"

    d = pendulum.now().subtract(months=3)
    assert d.diff_for_humans(locale=locale) == "منذ 3 أشهر"

    d = pendulum.now().subtract(years=1)
    assert d.diff_for_humans(locale=locale) == "منذ سنة"

    d = pendulum.now().subtract(years=2)
    assert d.diff_for_humans(locale=locale) == "منذ سنتين"

    d = pendulum.now().subtract(years=3)
    assert d.diff_for_humans(locale=locale) == "منذ 3 سنوات"

    d = pendulum.now().subtract(years=11)
    assert d.diff_for_humans(locale=locale) == "منذ 11 سنة"

    d = pendulum.now().add(seconds=1)
    assert d.diff_for_humans(locale=locale) == "خلال بضع ثوانٍ"

    d = pendulum.now().add(hours=3)
    assert d.diff_for_humans(locale=locale) == "خلال 3 ساعات"

    d = pendulum.now().add(seconds=1)
    d2 = pendulum.now()
    assert d.diff_for_humans(d2, locale=locale) == "بعد بضع ثوانٍ"
    assert d2.diff_for_humans(d, locale=locale) == "قبل بضع ثوانٍ"

    assert d.diff_for_humans(d2, True, locale=locale) == "بضع ثوانٍ"
    assert d2.diff_for_humans(d.add(seconds=1), True, locale=locale) == "بضع ثوانٍ"


def test_plural_forms():
    # zero, one, two, few (3-10), many (11-99), other (100+ and the rest)
    expected = {
        0: "zero",
        1: "one",
        2: "two",
        3: "few",
        10: "few",
        11: "many",
        99: "many",
        100: "other",
        101: "other",
        102: "other",
        103: "few",
        111: "many",
    }
    ar_locale = Locale.load(locale)
    for count, form in expected.items():
        assert ar_locale.plural(count) == form, count


def test_in_words():
    assert pendulum.duration(years=1).in_words(locale=locale) == "سنة"
    assert pendulum.duration(years=2).in_words(locale=locale) == "سنتان"
    assert pendulum.duration(years=3).in_words(locale=locale) == "3 سنوات"
    assert pendulum.duration(years=11).in_words(locale=locale) == "11 سنة"
    assert pendulum.duration(years=100).in_words(locale=locale) == "100 سنة"
    assert pendulum.duration(days=2).in_words(locale=locale) == "يومان"
    assert pendulum.duration(days=3).in_words(locale=locale) == "3 أيام"
    assert pendulum.duration(hours=11).in_words(locale=locale) == "11 ساعة"
    assert pendulum.duration(minutes=3).in_words(locale=locale) == "3 دقائق"
    assert pendulum.duration(seconds=10).in_words(locale=locale) == "10 ثوانٍ"


def test_format():
    d = pendulum.datetime(2016, 8, 29, 15, 3, 6, 123456)
    assert d.format("dddd", locale=locale) == "الاثنين"
    assert d.format("ddd", locale=locale) == "الاثنين"
    assert d.format("dd", locale=locale) == "إثنين"
    assert d.format("MMMM", locale=locale) == "أغسطس"
    assert d.format("MMM", locale=locale) == "أغسطس"
    assert d.format("L", locale=locale) == "29/08/2016"
    assert d.format("LL", locale=locale) == "29 أغسطس 2016"
    assert d.format("LLL", locale=locale) == "29 أغسطس 2016، 3:03 م"
    assert d.format("LLLL", locale=locale) == "الاثنين، 29 أغسطس 2016، 3:03 م"
    assert d.format("LT", locale=locale) == "3:03 م"
    assert d.format("LTS", locale=locale) == "3:03:06 م"
    assert d.format("A", locale=locale) == "م"

    d = pendulum.datetime(2016, 8, 29, 9, 3, 6)
    assert d.format("LT", locale=locale) == "9:03 ص"
